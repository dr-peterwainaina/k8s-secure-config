"""Fail if a Deployment breaks the hardening rules."""
import sys

import yaml


def problems(doc):
    if doc.get("kind") != "Deployment":
        return []
    pod = doc["spec"]["template"]["spec"]
    found = []
    if not pod.get("securityContext", {}).get("runAsNonRoot"):
        found.append("pod may run as root")
    for box in pod["containers"]:
        ctx = box.get("securityContext", {})
        if ctx.get("allowPrivilegeEscalation") is not False:
            found.append(f"{box['name']}: privilege escalation allowed")
        if not ctx.get("readOnlyRootFilesystem"):
            found.append(f"{box['name']}: root filesystem is writable")
        if "ALL" not in ctx.get("capabilities", {}).get("drop", []):
            found.append(f"{box['name']}: capabilities not dropped")
        if "limits" not in box.get("resources", {}):
            found.append(f"{box['name']}: no resource limits")
    return found


def check(path):
    with open(path, encoding="utf-8") as handle:
        return [p for d in yaml.safe_load_all(handle) if d for p in problems(d)]


if __name__ == "__main__":
    issues = check(sys.argv[1])
    print("\n".join(issues) or "all checks passed")
    sys.exit(bool(issues))
