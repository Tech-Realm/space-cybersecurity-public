# Match a project's pinned Python dependencies against an offline OSV advisory export and list the vulnerable ones

## Goal

A list of our pinned packages that fall in an advisory's affected range, with the advisory id and the first fixed version, computed offline.

Verified by: Fixture: 3 pinned packages, 2 advisories; exactly the one package inside an affected range is reported with its fixed version.

## Steps

1. Pin dependencies (`pip freeze > requirements.txt`).
2. Download advisories once (e.g. `curl -O https://osv-vulnerabilities.storage.googleapis.com/PyPI/all.zip` and unzip to advisories/).
3. Run `python3 code/osv_match.py requirements.txt advisories/`.
4. Upgrade to the fixed version, re-run tests. For an online check use `pip-audit` if installed.

## Edge cases

- Unpinned (>=) requirements are skipped with a note: pin first.
- Version comparison is numeric dotted; pre-release tags are compared as strings (approximation).

## Don'ts

- Don't upgrade everything blindly; read the advisory and run tests.
- The check itself is offline; downloading the advisory feed is a separate, optional step.
