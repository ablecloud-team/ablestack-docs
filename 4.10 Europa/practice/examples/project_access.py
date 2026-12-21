"""04.4: check project membership with three known UUIDs. Read only."""
import argparse
from getpass import getpass
from urllib.parse import urlsplit
from uuid import UUID

import requests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("api")
    parser.add_argument("project", type=UUID)
    parser.add_argument("shared", type=UUID)
    parser.add_argument("private", type=UUID)
    parser.add_argument("--domain", default="training")
    parser.add_argument("--user", default="ops-user")
    args = parser.parse_args()
    url = urlsplit(args.api)
    if not (url.scheme == "https" and url.hostname and not url.username and
            url.path == "/client/api" and not url.query and not url.fragment):
        parser.error("Use a trusted HTTPS Mold API endpoint.")
    if len({args.project, args.shared, args.private}) != 3:
        parser.error("Check all three IDs.")
    key = ""
    with requests.Session() as session:
        def call(command, **params):
            r = session.post(args.api, data=dict(command=command, sessionkey=key,
                             response="json", **params), allow_redirects=False, timeout=60)
            if not r.headers.get("Content-Type", "").lower().startswith("application/json"):
                raise SystemExit(f"{command}: unexpected response, HTTP {r.status_code}")
            return r.status_code, next(iter(r.json().values()))

        def check(label, uid, **params):
            kind = "project" if label == "project" else "virtualmachine"
            command = "listProjects" if label == "project" else "listVirtualMachines"
            http, data = call(command, id=str(uid), listall="true", **params)
            if http != 200 or "errorcode" in data:
                print(label, "HTTP", http, "error", data.get("errorcode"))
                if label == "shared" and http == 432 and str(data.get("errorcode")) == "432":
                    return "blocked"
                raise SystemExit("Check the session, permissions and IDs.")
            rows = data.get(kind, [])
            if any(row["id"] != str(uid) for row in rows) or len(rows) > 1:
                raise SystemExit("Unexpected response. Check the IDs.")
            print(label, "HTTP", http, "rows", len(rows))
            return len(rows)

        code, data = call("login", username=args.user, domain=args.domain,
                          password=getpass("Mold password: "))
        if code != 200 or not data.get("sessionkey"):
            raise SystemExit("Check login and domain.")
        key = data["sessionkey"]
        try:
            project = check("project", args.project)
            shared = check("shared", args.shared, projectid=str(args.project))
            private = check("private", args.private)
            if (project, shared, private) == (1, 1, 0):
                print("Project visible. Private VM hidden.")
            elif (project, shared, private) == (0, "blocked", 0):
                print("Project hidden. Project request rejected. Private VM hidden.")
            else:
                raise SystemExit("Unexpected scope. Verify the three IDs and memberships.")
        finally:
            call("logout")


if __name__ == "__main__":
    main()
