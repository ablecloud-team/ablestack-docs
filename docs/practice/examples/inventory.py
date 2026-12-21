"""Write one lab VM's NIC and disk inventory from the three CMK JSON exports."""
import csv
import json
from pathlib import Path


def load_rows(path, kind):
    payload = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if isinstance(payload, dict):
        wrapper = next((key for key in payload if key.lower().endswith("response")), None)
        if wrapper:
            payload = payload[wrapper]
        payload = payload[kind]
    if not isinstance(payload, list) or not payload:
        raise ValueError(f"Check {path} and the access scope")
    return payload


def text_cell(value):
    value = str(value)
    return "'" + value if value.lstrip().startswith(("=", "@", "-", "+")) else value


vm, = load_rows("vm.json", "virtualmachine")
nics = load_rows("nics.json", "nic")
disks = load_rows("volumes.json", "volume")
if any(v.get("virtualmachineid") != vm["id"] for v in disks):
    raise ValueError("Volume owner differs from the selected VM")
known = {n["id"] for n in vm.get("nic", [])}
if not known or known != {n["id"] for n in nics}:
    raise ValueError("Compare the NIC list in vm.json with nics.json")

with open("inventory.csv", "x", newline="", encoding="utf-8-sig") as output:
    writer = csv.writer(output)
    writer.writerow(["VM ID", "이름", "상태", "유형", "장치 ID", "주소 또는 용량"])
    head = [vm["id"], text_cell(vm.get("displayname") or vm["name"]), vm["state"]]
    for nic in nics:
        writer.writerow(head + ["NIC", nic["id"], text_cell(nic.get("ipaddress", ""))])
    for disk in disks:
        writer.writerow(head + [disk["type"], disk["id"], f'{disk["size"] / 2**30:g} GiB'])
