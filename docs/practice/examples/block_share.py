"""06.3: create a new SharedFS with an unformatted 8 GiB block DATA volume."""
import argparse
from getpass import getpass
import time
from urllib.parse import urlsplit
from uuid import UUID, uuid4

import requests


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("api")
    parser.add_argument("--admin", required=True)
    parser.add_argument("--domain", default="/", help="Administrator login domain")
    parser.add_argument("--owner", required=True)
    parser.add_argument("--network", type=UUID, required=True)
    parser.add_argument("--offering", type=UUID, required=True)
    parser.add_argument("--disk", type=UUID, required=True)
    parser.add_argument("--pool", type=UUID, required=True)
    parser.add_argument("--name", default="block-share")
    parser.add_argument("--create", action="store_true")
    args = parser.parse_args()
    url = urlsplit(args.api)
    require(url.scheme == "https" and url.hostname and url.username is None and
            url.path == "/client/api" and not url.query and not url.fragment, "Check the HTTPS API URL.")
    key = ""
    with requests.Session() as session:
        def call(cmd, **params):
            r = session.post(args.api, data=dict(command=cmd, response="json",
                             sessionkey=key, **params), timeout=120, allow_redirects=False)
            if r.status_code != 200:
                raise SystemExit(f"{cmd}: HTTP {r.status_code}. Inspect Mold before retrying.")
            obj = next(iter(r.json().values()))
            require("errorcode" not in obj, f"{cmd}: error {obj.get('errorcode')}")
            return obj

        def rows(cmd, **params):
            obj = call("list" + cmd, listall="true", **params)
            return next((v for v in obj.values() if isinstance(v, list)), [])

        def one(cmd, uid):
            items = rows(cmd, id=str(uid))
            require(len(items) == 1 and items[0]["id"] == str(uid), f"Check {cmd} ID")
            return items[0]

        login = call("login", username=args.admin, domain=args.domain,
                     password=getpass("Mold administrator password: "))
        key = login["sessionkey"]
        try:
            net = one("Networks", args.network)
            require(net.get("account") == args.owner and net.get("type") == "Isolated" and
                    not net.get("projectid"), "Use the owner's dedicated isolated network.")
            disk = one("DiskOfferings", args.disk)
            pool = one("StoragePools", args.pool)
            require(pool["zoneid"] == net["zoneid"] and pool["state"] == "Up" and
                    pool["type"] == "RBD" and disk.get("iscustomized") and
                    disk.get("tags") and disk["tags"] == pool.get("tags"),
                    "Check the Zone, RBD pool and custom disk offering tags.")
            choices = rows("SharedFileSystemServiceOfferings", zoneid=net["zoneid"],
                           state="Active", issystem="false")
            selected = [x for x in choices if x["offering"]["id"] == str(args.offering)]
            require(len(selected) == 1 and selected[0]["eligibility"]["selectable"],
                    "Check SharedFS offering eligibility.")
            choice = selected[0]["eligibility"]
            require(choice["mode"] == "free" and choice["root"]["diskofferingid"] == disk["id"],
                    "Select a free-form offering linked to this disk offering.")
            size = dict(cpunumber=2, cpuspeed=2000, memory=4096, rootdisksize=40)
            for name, value in size.items():
                bounds = choice["constraints"][name]
                require(bounds["min"] <= value <= bounds["max"], f"Check {name} bounds.")
            require(not rows("SharedFileSystems", name=args.name),
                    "Name already exists. Review the existing resource and its request ID.")
            print("Owner", args.owner, "Domain", net["domainid"])
            print("Network", net["name"], args.network)
            print("Compute", args.offering, "Disk", args.disk, "Pool", args.pool)
            print(args.name, "2 CPU x 2000 MHz, 4096 MiB, ROOT 40 GiB, new raw DATA 8 GiB")
            if not args.create:
                print("Review only. Nothing created.")
                return
            require(input("Confirm IDs and type the new name: ") == args.name, "Cancelled")
            request = str(uuid4())
            print("Request ID", request, flush=True)
            # The API requires a format field even when no file backing is requested.
            response = call("createSharedFileSystem", name=args.name, description="Dedicated iSCSI",
                            account=args.owner, domainid=net["domainid"], networkid=net["id"],
                            zoneid=net["zoneid"], serviceofferingid=str(args.offering),
                            diskofferingid=disk["id"], storageid=pool["id"], size=8,
                            provider="SHAREDFSVM", filesystem="XFS", initialfilebacking="false",
                            requestid=request, **size)
            if "jobid" in response:
                print("Job ID", response["jobid"], flush=True)
                for _ in range(240):
                    result = call("queryAsyncJobResult", jobid=response["jobid"])
                    if result["jobstatus"] != 0:
                        require(result["jobstatus"] == 1,
                                "Job failed. Check the original request in Mold. Do not resubmit.")
                        break
                    time.sleep(4)
                else:
                    raise SystemExit("Job pending. Check Mold before taking further action.")
            items = rows("SharedFileSystems", name=args.name)
            require(len(items) == 1, "Check the result in Mold.")
            obj = items[0]
            require(obj["account"] == args.owner and obj["domainid"] == net["domainid"] and
                    obj.get("creationrequestid") == request and obj["state"] == "Ready" and
                    obj["storageid"] == pool["id"] and obj["size"] == 8 * 1024**3 and
                    obj["backingmode"] == "NEW" and not obj.get("observedfilesystem"), "Verify identity, state and storage in Mold.")
            print(obj["name"], obj["id"], obj["state"], obj["sizegb"], "initialfilebacking=false")
        finally:
            call("logout")


if __name__ == "__main__":
    main()
