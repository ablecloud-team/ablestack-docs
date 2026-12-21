"""04.2: check a peer offering from a dedicated, empty training account."""
import argparse
import getpass
from urllib.parse import urlsplit
from uuid import UUID

import requests


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("api")
    p.add_argument("team", choices=("dev", "ops"))
    p.add_argument("peer_id", type=UUID)
    p.add_argument("--parent", default="training")
    p.add_argument("--image", default="nginx-lb-test.qcow2")
    args = p.parse_args()
    url = urlsplit(args.api)
    require(url.scheme == "https" and url.hostname and not url.username and
            url.path == "/client/api" and not url.query and not url.fragment,
            "Use your trusted HTTPS Mold API endpoint.")
    team = args.team
    user = team + "-user"
    peer = "lab-ops" if team == "dev" else "lab-dev"
    domain = args.parent.strip("/") + "/" + team + "-lab"
    key = ""

    with requests.Session() as s:
        def send(command, **params):
            r = s.post(args.api, data=dict(command=command, response="json",
                       sessionkey=key, **params), timeout=90, allow_redirects=False)
            return r.status_code, next(iter(r.json().values()))

        def call(command, **params):
            code, data = send(command, **params)
            require(code == 200 and "errorcode" not in data, f"{command} HTTP {code}")
            return data

        def empty():
            require(not call("listVirtualMachines", listall="true").get("virtualmachine"),
                    "Stop. Inspect VMs in Mold.")

        login = call("login", domain=domain, username=user,
                     password=getpass.getpass(domain + "/" + user + " password: "))
        key = login["sessionkey"]
        try:
            require(str(login["type"]) == "0" and login["account"] == user, "Check the account.")
            empty()
            nets = call("listNetworks", listall="true").get("network", [])
            require(len(nets) == 1 and nets[0]["name"] == team + "-private" and
                    nets[0]["account"] == user and nets[0]["type"] == "Isolated",
                    "Expected one dedicated isolated network.")
            net = nets[0]
            offers = call("listServiceOfferings", zoneid=net["zoneid"]).get("serviceoffering", [])
            require(any(x["name"] == "lab-" + team for x in offers) and
                    not any(x["name"] == peer or x["id"] == str(args.peer_id) for x in offers),
                    "Check offering scope.")
            images = call("listTemplates", templatefilter="executable",
                          zoneid=net["zoneid"]).get("template", [])
            images = [x for x in images if x["name"] == args.image and x["isready"]]
            require(len(images) == 1, "Select one ready image.")
            print(user, net["name"], args.image, peer, args.peer_id)
            require(input("Verify the peer ID in Mold. Type the peer offering name: ") == peer,
                    "Cancelled")
            name = team + "-first"
            http, data = send("deployVirtualMachine", name=name, displayname=name,
                              serviceofferingid=str(args.peer_id), zoneid=net["zoneid"],
                              templateid=images[0]["id"], networkids=net["id"], startvm="true")
            print("HTTP", http, "error", data.get("errorcode"), "job", data.get("jobid"))
            message = data.get("errortext", "")
            require(http == 531 and str(data.get("errorcode")) == "531" and
                    peer in message and "access" in message.lower() and not data.get("jobid"),
                    "Unexpected response. Stop and check the job, VM and volumes in Mold.")
            empty()
            print("DENIED", peer, "VM count 0")
        finally:
            call("logout")


if __name__ == "__main__":
    main()
