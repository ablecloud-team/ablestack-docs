"""04.1: verify two dedicated, single-VM training accounts. Requires requests."""
import argparse
import getpass
import time
from urllib.parse import urlsplit

import requests

API = {"VM": ("listVirtualMachines", "virtualmachine"),
       "Network": ("listNetworks", "network"), "Volume": ("listVolumes", "volume")}
TAG = "department-check"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


class User:
    def __init__(self, api, parent, team):
        self.api = api
        self.team = team
        self.name = team + "-user"
        self.domain = parent.strip("/") + "/" + team + "-lab"
        self.marker = team + "-approved"
        self.session = requests.Session()
        self.key = ""
        login = self.ok("login", username=self.name, domain=self.domain,
                        password=getpass.getpass(self.domain + "/" + self.name + " password: "))
        self.key = login["sessionkey"]
        self.domain_id = login["domainid"]
        require(str(login["type"]) == "0" and login["account"] == self.name,
                "Use only the two ordinary training accounts")
        self.ids = {}

    def call(self, command, **params):
        data = dict(command=command, response="json", **params)
        if self.key:
            data["sessionkey"] = self.key
        response = self.session.post(self.api, data=data, timeout=60, allow_redirects=False)
        return response.status_code, next(iter(response.json().values()))

    def ok(self, command, **params):
        code, result = self.call(command, **params)
        require(code == 200 and "errorcode" not in result, f"{command}: HTTP {code}")
        return result

    def read(self, kind, **params):
        method, key = API[kind]
        return self.ok(method, listall="true", **params).get(key, [])

    def inventory(self):
        resources = {}
        for kind in API:
            rows = self.read(kind)
            require(len(rows) == 1, f"{self.name}: expected exactly one {kind}")
            item = rows[0]
            require(item["account"] == self.name and item["domainid"] == self.domain_id,
                    "Unexpected owner")
            resources[kind] = item
        vm, net, disk = (resources[k] for k in API)
        require(vm["name"] == self.team + "-app" and vm["state"] == "Running" and
                net["name"] == self.team + "-private" and net["type"] == "Isolated" and
                [n["networkid"] for n in vm["nic"]] == [net["id"]] and
                disk["type"] == "ROOT" and disk["virtualmachineid"] == vm["id"],
                "Unexpected training resources")
        ids = {kind: obj["id"] for kind, obj in resources.items()}
        require(not self.ids or self.ids == ids, "Resource IDs changed")
        self.ids = ids
        tag = [t["value"] for t in disk.get("tags", []) if t["key"] == TAG]
        return vm["displayname"], net["displaytext"], tag

    def change(self, owner, kind, reset=False):
        rid = owner.ids[kind]
        if kind == "VM":
            method = "updateVirtualMachine"
            params = dict(id=rid, displayname=self.team + "-app" if reset else self.marker)
        elif kind == "Network":
            method = "updateNetwork"
            params = dict(id=rid, displaytext=self.team + "-private-base" if reset else self.marker)
        else:
            method = "deleteTags" if reset else "createTags"
            params = dict(resourceids=rid, resourcetype="Volume",
                          **{"tags[0].key": TAG, "tags[0].value": self.marker})
        code, response = self.call(method, **params)
        job = None
        if response.get("jobid"):
            for _ in range(120):
                status = self.ok("queryAsyncJobResult", jobid=response["jobid"])
                job = status["jobstatus"]
                if job:
                    response = status.get("jobresult", {})
                    break
                time.sleep(1)
            require(job in (1, 2), "Job pending. Inspect in Mold before retrying.")
        error = response.get("errorcode")
        passed = code == 200 and job in (None, 1) and not error and response.get("success") is not False
        denied = str(error) in ("530", "531") and "permission" in str(response.get("errortext", "")).lower()
        verdict = "OK" if passed else "DENIED" if denied else "CHECK"
        print(f"{self.name:10} {owner.name:10} {kind:8} {method:21} {code}    {job or '-'}    {error or '-':3}   {verdict}")
        require(passed if owner is self else denied and (job == 2 or code != 200),
                "Unexpected result. Stop and check ownership, job and values.")

    def check(self, marked):
        actual = self.inventory()
        expected = ((self.marker, self.marker, [self.marker]) if marked else
                    (self.team + "-app", self.team + "-private-base", []))
        require(actual == expected, f"{self.name}: unexpected values")
        print(self.name, actual[0], actual[1], actual[2] or "-", "MATCH")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("api", help="HTTPS Mold client API URL")
    p.add_argument("--parent", default="training")
    p.add_argument("--mode", choices=("read", "verify", "reset"), default="read")
    args = p.parse_args()
    url = urlsplit(args.api)
    require(url.scheme == "https" and url.hostname and not url.username and
            url.path == "/client/api" and not url.query and not url.fragment,
            "Use the trusted HTTPS Mold API endpoint")
    users = []
    try:
        for team in ("dev", "ops"):
            u = User(args.api, args.parent, team)
            users.append(u)
            u.inventory()
            print(u.name, u.domain)
            for kind in API:
                print(kind, u.ids[kind])
        dev, ops = users
        require(dev.domain_id != ops.domain_id and not set(dev.ids.values()) & set(ops.ids.values()),
                "The two domains and resources must be disjoint")
        pairs = [(dev, ops), (ops, dev)]
        print("Caller     Resource  Own  Peer")
        for user, peer in pairs:
            for kind in API:
                own = user.read(kind, id=user.ids[kind])
                other = user.read(kind, id=peer.ids[kind])
                print(f"{user.name:10} {kind:9} {len(own):3} {len(other):4}")
                require([r["id"] for r in own] == [user.ids[kind]] and not other,
                        "Unexpected read access. No changes submitted.")
        if args.mode == "read":
            return
        reset = args.mode == "reset"
        for u in users:
            u.check(reset)
        require(input("Compare all six IDs with the administrator. Type " + args.mode + ": ") == args.mode,
                "Cancelled")
        print("Caller     Owner      Resource Method                HTTP   Job  Error   Result")
        for u in users:
            for kind in API:
                u.change(u, kind, reset)
            u.check(not reset)
        if not reset:
            for user, peer in pairs:
                for kind in API:
                    user.change(peer, kind)
                    peer.check(True)
            print("Both owners verified. Confirm in Mold, then run --mode reset.")
    finally:
        for u in users:
            try:
                u.call("logout")
            finally:
                u.session.close()


if __name__ == "__main__":
    main()
