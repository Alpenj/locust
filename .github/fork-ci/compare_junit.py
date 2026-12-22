"""Fork-only helper: compare JUnit results before and after the fix."""
import sys
import xml.etree.ElementTree as ET


def failed(path):
    root = ET.parse(path).getroot()
    out, total = set(), 0
    for case in root.iter("testcase"):
        total += 1
        name = f"{case.get('classname')}::{case.get('name')}"
        if case.find("failure") is not None or case.find("error") is not None:
            out.add(name)
    return out, total


before, nb = failed(sys.argv[1])
after, na = failed(sys.argv[2])
new_test = sys.argv[3]
print(f"before: {nb} tests, {len(before)} failed")
for n in sorted(before):
    print("  before FAIL", n)
print(f"after: {na} tests, {len(after)} failed")
for n in sorted(after):
    print("  after FAIL", n)
ok = True
if not any(new_test in n for n in before):
    print(f"ERROR: {new_test} did not fail before the fix")
    ok = False
if any(new_test in n for n in after):
    print(f"ERROR: {new_test} still fails after the fix")
    ok = False
only_after = after - before
if only_after:
    print("ERROR: failing only after the fix:", sorted(only_after))
    ok = False
sys.exit(0 if ok else 1)
