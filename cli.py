import argparse, hashlib, json, re
from pathlib import Path

PATTERN = re.compile(r"V(\d+(?:[._]\d+)*)__([a-zA-Z0-9_-]+)\.sql$")

def scan(root):
    root = Path(root)
    if not root.is_dir():
        raise ValueError("migration directory does not exist")
    entries, errors, versions = {}, [], {}
    for f in sorted(root.rglob("*.sql")):
        path = f.relative_to(root).as_posix()
        m = PATTERN.fullmatch(f.name)
        if f.name.startswith("V"):
            if not m:
                errors.append("invalid versioned filename: " + path)
            else:
                version = tuple(map(int, re.split(r"[._]", m[1])))
                while len(version) > 1 and version[-1] == 0:
                    version = version[:-1]
                if version in versions:
                    errors.append("duplicate version: " + versions[version] + ", " + path)
                versions[version] = path
        entries[path] = hashlib.sha256(f.read_bytes()).hexdigest()
    return entries, errors

def compare(old, new):
    return ["missing: " + p for p in sorted(old.keys()-new.keys())] + [
        "changed: " + p for p in sorted(old.keys() & new.keys()) if old[p] != new[p]]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory")
    p.add_argument("--baseline", type=Path)
    a = p.parse_args()
    try:
        files, errors = scan(a.directory)
        if a.baseline:
            errors += compare(json.loads(a.baseline.read_text()), files)
        print(json.dumps({"files": files, "errors": errors}, indent=2))
        return bool(errors)
    except (OSError, ValueError, TypeError) as e:
        p.exit(2, str(e) + "\n")

if __name__ == "__main__":
    raise SystemExit(main())
