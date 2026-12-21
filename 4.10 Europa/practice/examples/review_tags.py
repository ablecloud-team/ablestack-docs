"""04.3: compare three exact tag searches in a dedicated training account."""
import argparse
from datetime import date
from getpass import getpass
from urllib.parse import urlsplit

import requests


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("api")
    p.add_argument("day", type=date.fromisoformat)
    p.add_argument("--domain", default="training/dev-lab")
    p.add_argument("--user", default="dev-user")
    p.add_argument("--owner", default="training")
    p.add_argument("--purpose", default="practice")
    args = p.parse_args()
    url = urlsplit(args.api)
    if not (url.scheme == "https" and url.hostname and not url.username and
            url.path == "/client/api" and not url.query and not url.fragment):
        p.error("Use the trusted HTTPS Mold API endpoint.")
    key = ""
    with requests.Session() as session:
        def call(command, **params):
            response = session.post(args.api, data=dict(command=command, response="json",
                                    sessionkey=key, **params), timeout=60, allow_redirects=False)
            if response.status_code != 200:
                raise SystemExit(f"{command}: HTTP {response.status_code}")
            result = next(iter(response.json().values()))
            if "errorcode" in result:
                raise SystemExit(f"{command}: error {result['errorcode']}")
            return result

        def machines(**filters):
            found = {}
            page = 1
            while True:
                result = call("listVirtualMachines", page=page, pagesize=50, **filters)
                rows = result.get("virtualmachine", [])
                if not rows:
                    break
                for row in rows:
                    if row["id"] in found:
                        raise SystemExit("Results changed. Repeat the search.")
                    found[row["id"]] = row
                page += 1
            return found

        key = call("login", domain=args.domain, username=args.user,
                   password=getpass("Mold password: "))["sessionkey"]
        try:
            inventory = machines()
            candidates = set(inventory)
            for label, value in [("owner", args.owner), ("purpose", args.purpose),
                                 ("review-date", args.day.isoformat())]:
                matches = machines(**{"tags[0].key": label, "tags[0].value": value})
                expected = set()
                for uid, vm in inventory.items():
                    values = [t["value"] for t in vm.get("tags", []) if t["key"] == label]
                    if len(values) > 1:
                        raise SystemExit(f"Check duplicate {label} values on {uid}")
                    if values == [value]:
                        expected.add(uid)
                if expected != set(matches):
                    raise SystemExit(f"Check {label} results and retry.")
                print(label, value, len(matches), sorted(v["name"] for v in matches.values()))
                candidates.intersection_update(matches)
            print("Review candidates:", len(candidates))
            for uid in sorted(candidates):
                print(inventory[uid]["name"], uid, inventory[uid]["state"])
        finally:
            call("logout")


if __name__ == "__main__":
    main()
