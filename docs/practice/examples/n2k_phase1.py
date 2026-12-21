"""09.2: submit one N2K Phase1 to a dedicated, empty Mold isolated network."""
import argparse
import getpass
import ipaddress
import json
from pathlib import Path
from urllib.parse import urlsplit
from uuid import UUID

import requests


def submit(api, cfg, confirm):
    def one(rows, key, value):
        found = [r for r in rows if r.get(key) == value]
        if len(found) != 1:
            raise SystemExit(f"Expected one match: {key}={value}")
        return found[0]

    host = one(api("listHosts", type="Routing", zoneid=cfg["zone_id"])["host"],
               "name", cfg["host"])
    if host["state"] != "Up" or host["resourcestate"] != "Enabled":
        raise SystemExit("Check the conversion host")
    storage = one(api("listStoragePools", id=cfg["pool_id"])["storagepool"],
                  "id", cfg["pool_id"])
    if (storage["type"] != "RBD" or storage["state"] != "Up"
            or storage.get("clusterid") != host["clusterid"]):
        raise SystemExit("Expected an available cluster-scoped RBD pool")
    net = one(api("listNetworks", id=cfg["network_id"], listall="true")["network"],
              "id", cfg["network_id"])
    if (net["type"] != "Isolated" or net["zoneid"] != host["zoneid"]
            or net["name"] != cfg["network_name"] or net.get("vpcid")
            or net.get("state") != "Allocated"):
        raise SystemExit("Use a newly allocated, dedicated isolated network")
    ip = ipaddress.ip_address(cfg["ip"])
    subnet = ipaddress.ip_network(net["cidr"])
    if ip not in subnet or ip in (subnet.network_address, subnet.broadcast_address) or str(ip) == net["gateway"]:
        raise SystemExit("Invalid target IP")
    if api("listVirtualMachines", networkid=net["id"], listall="true").get("count", 0):
        raise SystemExit("The network is already in use")
    if api("listVirtualMachines", name=cfg["target"], listall="true").get("count", 0):
        raise SystemExit("Target name is already in use")
    active = api("listImportVmTasks", zoneid=host["zoneid"], keyword=cfg["source"])
    for group in active.values():
        if isinstance(group, list):
            for task in group:
                if task.get("sourcevmname") == cfg["source"] and task.get("state") != "Completed":
                    raise SystemExit("Inspect previous tasks before starting another copy")
    cred = one(api("listMigrationSourceCredentials", provider="nutanix",
                   keyword=cfg["credential"])["migrationsourcecredential"],
               "name", cfg["credential"])
    if not cred["active"] or cred["endpoint"].rstrip("/") != cfg["prism"].rstrip("/"):
        raise SystemExit("Check the Prism endpoint and credential")
    common = dict(zoneid=host["zoneid"], clusterid=host["clusterid"],
                  serviceofferingid=cfg["offering_id"], sourceapi="v3",
                  convertinstancehostid=host["id"], convertinstancepoolid=storage["id"],
                  sourcecredentialid=cred["id"], sourcecredentialrevision=cred["revision"])
    result = api("preflightAblestackVmImport", **common, migrationtool="ablestack_n2k",
                 sourceprovider="nutanix", sourcevmname=cfg["source"])["ablestackvmimportpreflight"]
    if not result["success"] or result["sourcevmname"] != cfg["source"] or result["targetstorage"] != "rbd":
        raise SystemExit("Preflight failed")
    nic = str(UUID(cfg["nic_id"]))
    print("Prism:", cred["endpoint"], cfg["source"], "NIC:", nic)
    print("Mold:", host["name"], storage["name"], cfg["target"], net["name"], net["id"], ip)
    print("Phase1 only; source stays on; target stays stopped")
    if not confirm or input("Type target name to submit: ") != cfg["target"]:
        print("Not submitted")
        return
    mapping = {"nicnetworklist[0].nic": nic, "nicnetworklist[0].network": net["id"],
               "nicipaddresslist[0].nic": nic, "nicipaddresslist[0].ip4Address": str(ip)}
    result = api("importUnmanagedInstanceForAblestackN2K", **common, **mapping,
                 networkid=net["id"], displayname=cfg["target"], hostname=cfg["target"],
                 name=cfg["source"], importsource="nutanix", hypervisor="KVM",
                 guestconfigurationmode="registeronly", keepsourcevmrunning="true",
                 starttargetvm="false", retentionseconds=86400, split="phase1", osid=cfg["os_id"])
    print("Mold job:", result["jobid"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("config")
    parser.add_argument("--submit", action="store_true")
    args = parser.parse_args()
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8-sig"))
    if urlsplit(cfg["api"]).scheme != "https":
        raise SystemExit("Use HTTPS")
    with requests.Session() as session:
        def api(command, **params):
            if command != "login":
                params["sessionkey"] = key
            response = session.post(cfg["api"], data=dict(command=command, response="json", **params),
                                    timeout=90, allow_redirects=False)
            if response.status_code != 200:
                raise SystemExit(f"{command}: HTTP {response.status_code}. Check the job list before retrying.")
            return next(iter(response.json().values()))

        key = api("login", domain=cfg["domain"], username=input("Mold user: "),
                  password=getpass.getpass("Mold password: "))["sessionkey"]
        try:
            submit(api, cfg, args.submit)
        finally:
            api("logout")


if __name__ == "__main__":
    main()
