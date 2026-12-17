"""이름이 docs-로 시작하는 전용 실습 VM에서만 실행합니다."""
import os
from uuid import UUID
from mold import query, _request, wait_job

vm_id = str(UUID(os.environ["MOLD_VM_ID"]))
name = os.environ["MOLD_TAG_VM_NAME"]
items = query("listVirtualMachines", id=vm_id).get("virtualmachine", [])
if (not name.startswith("docs-") or len(items) != 1
        or (items[0]["id"], items[0]["name"]) != (vm_id, name)):
    raise SystemExit("실습 VM의 UUID와 이름을 확인하세요.")

key = "docs-europa-check"
value = "trial-" + vm_id


def tags():
    result = query("listTags", resourceid=vm_id, resourcetype="UserVm", key=key)
    return [t["value"] for t in result.get("tag", []) if t.get("key") == key]


def execute(command):
    data = {"resourceids": vm_id, "resourcetype": "UserVm",
            "tags[0].key": key, "tags[0].value": value}
    job_id = _request(command, data)["jobid"]
    print(command, job_id, flush=True)
    wait_job(job_id)


if tags():
    raise SystemExit("같은 키가 있습니다. 작업 이력을 먼저 확인하세요.")
execute("createTags")
if tags() != [value]:
    raise SystemExit("태그 확인에 실패했습니다. VM 상태를 확인하세요.")
execute("deleteTags")
if tags():
    raise SystemExit("태그가 남았습니다. 삭제 결과를 확인하세요.")
print("태그 생성과 회수 완료")
