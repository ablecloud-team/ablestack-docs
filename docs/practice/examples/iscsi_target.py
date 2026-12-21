"""06.3: map only the new dedicated 8 GiB DATA of a block-only lab SharedFS."""
import argparse
import json
import time
from datetime import datetime, timezone
from getpass import getpass
from urllib.parse import urlsplit
from uuid import UUID, uuid4

import requests


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("api")
    p.add_argument("--user", default="block-user")
    p.add_argument("--domain", default="block-lab")
    p.add_argument("--sharedfs", type=UUID, required=True)
    p.add_argument("--data", type=UUID, required=True)
    p.add_argument("--iqn", required=True)
    p.add_argument("--create", action="store_true")
    args = p.parse_args()
    url = urlsplit(args.api)
    require(url.scheme == "https" and url.hostname and url.username is None and
            url.path == "/client/api" and not url.query and not url.fragment, "Check Mold HTTPS URL.")
    require(args.iqn.startswith("iqn.") and ":" in args.iqn, "Check the target IQN.")
    key = ""
    with requests.Session() as session:
        def call(cmd, **params):
            response = session.post(args.api, data=dict(command=cmd, sessionkey=key,
                                    response="json", **params), timeout=100, allow_redirects=False)
            require(response.status_code == 200, f"{cmd}: HTTP {response.status_code}. Check Mold.")
            result = next(iter(response.json().values()))
            require("errorcode" not in result, f"{cmd}: {result.get('errorcode')}")
            return result

        def rows(cmd, **params):
            data = call("list" + cmd, **params)
            return next((v for v in data.values() if isinstance(v, list)), [])

        def one(cmd, uid):
            items = rows(cmd, id=str(uid))
            require(len(items) == 1 and items[0]["id"] == str(uid), "Check " + cmd)
            return items[0]

        login = call("login", username=args.user, domain=args.domain, password=getpass("Password: "))
        key = login["sessionkey"]
        try:
            fs = one("SharedFileSystems", args.sharedfs)
            volume = one("Volumes", args.data)
            require(fs["account"] == login["account"] and fs["state"] == "Ready" and
                    fs["vmstate"] == "Running" and fs["backingmode"] == "NEW" and
                    fs["volumeid"] == volume["id"] and fs["capacity"]["volumecount"] == 1 and
                    fs["capacity"]["filesystemcount"] == 0 and not fs.get("observedfilesystem"),
                    "Check the owner, VM, volume and filesystem state.")
            require(volume["type"] == "DATADISK" and volume["size"] == 8 * 1024**3 and
                    volume["state"] == "Ready" and volume["virtualmachineid"] == fs["virtualmachineid"],
                    "Use only the new attached 8 GiB DATA device.")
            instances = [x for x in rows("StorageServiceInstances", name=fs["name"])
                         if x["virtualmachineid"] == fs["virtualmachineid"]]
            require(len(instances) == 1, "Check the storage service instance.")
            iid = instances[0]["id"]
            require(any(x["protocol"] == "ISCSI" and x["state"] == "Ready" and
                        int(x["port"]) == 3260 for x in rows("StorageServiceProtocols", instanceid=iid)),
                    "Enable iSCSI on port 3260 first.")
            def verify(target):
                require(target["volumeid"] == volume["id"] and int(target["lunornamespace"]) == 0 and
                        target["targetname"] == args.iqn and target["state"] == "Ready" and
                        int(target["effectivesizebytes"]) == volume["size"] and
                        target.get("runtimemappingstatus") == "EXACT", "Check the mapping in Mold.")
                print("Ready", target["targetname"], "LUN", target["lunornamespace"])
                print("Mapping", target["runtimemappingstatus"], "bytes", target["effectivesizebytes"])

            existing = rows("StorageIscsiTargets", instanceid=iid)
            if existing:
                require(len(existing) == 1 and not args.create, "Target exists. Omit --create to check.")
                verify(existing[0])
                return
            for resource in ("StorageNfsExports", "StorageSmbShares", "StorageNvmeOfNamespaces"):
                require(not rows(resource, instanceid=iid), "Check existing references: " + resource)
            print(fs["name"], fs["id"])
            print(volume["name"], volume["id"], volume["size"], "bytes")
            print(args.iqn, "LUN 0, TCP 3260")
            if args.create:
                require(input("Type the new, unused DATA UUID: ") == str(args.data), "Cancelled")
            intent = dict(api="createStorageIscsiTarget", recursive=False, volumeid=volume["id"])
            check = call("preflightStorageServiceConfiguration", instanceid=iid,
                         intent=json.dumps(intent))["configurationpreflight"]
            impact = check["impact"]
            print("Preflight", check["status"], "revision", check["revision"],
                  "connections", impact["connections"])
            require(check["status"] == "READY" and not any(x["blocking"] for x in check["checks"]) and
                    not impact["connections"] and not impact["ackrequired"] and not impact["drainrequired"] and
                    datetime.strptime(check["expiresat"], "%Y-%m-%dT%H:%M:%S%z") > datetime.now(timezone.utc),
                    "Stop. Review the impact and sessions in Mold.")
            if not args.create:
                print("Review only. No target created.")
                return
            request = str(uuid4())
            print("Request ID", request, flush=True)
            reply = call("createStorageIscsiTarget", instanceid=iid, targetname=args.iqn, lun=0,
                         volumeid=volume["id"], endpointmode="LISTENER_GROUP", listenerports="3260",
                         expectedrevision=check["revision"], requestid=request)
            if "jobid" in reply:
                print("Job ID", reply["jobid"], flush=True)
                for _ in range(120):
                    result = call("queryAsyncJobResult", jobid=reply["jobid"])
                    if result["jobstatus"]:
                        require(result["jobstatus"] == 1, "Check the failed job before retrying.")
                        break
                    time.sleep(3)
                else:
                    raise SystemExit("Pending. Check the original job.")
            for _ in range(30):
                targets = rows("StorageIscsiTargets", instanceid=iid, targetname=args.iqn)
                if len(targets) == 1 and targets[0]["state"] == "Ready":
                    if targets[0].get("runtimemappingstatus") == "EXACT":
                        verify(targets[0])
                        return
                time.sleep(2)
            raise SystemExit("Check the original request. Do not create a duplicate.")
        finally:
            call("logout")


if __name__ == "__main__":
    main()
