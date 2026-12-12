"""离线证据分流。不连接外部系统，不产生任何业务操作。"""
import json
import sys
from pathlib import Path
from collections import defaultdict

def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError
    return obj

def check(path):
    groups = defaultdict(list)
    line = 0
    try:
        with Path(path).open(encoding="utf-8-sig") as src:
            for line, raw in enumerate(src, 1):
                row = json.loads(raw, object_pairs_hook=unique)
                if not isinstance(row, dict) or set(row) != {"key","digest","attempt","target"}:
                    raise ValueError
                if any(not isinstance(v,str) or not v or v != v.strip() or not v.isprintable() for v in row.values()):
                    raise ValueError
                if row["attempt"] not in ("new","unknown","confirmed","failed") or row["target"] not in ("matched","unknown","conflict","absent_verified"):
                    raise ValueError
                groups[row["key"]].append((line,row))
        if not groups:
            raise ValueError
    except (OSError, ValueError, RecursionError):
        print("Invalid file or record; no plan. Line:",line,file=sys.stderr)
        return 2
    parts = {k:[] for k in ("verified","candidate","duplicate","unknown","conflict")}
    for block in groups.values():
        first, row = block[0]
        if any(other != row for _,other in block) or row["target"] == "conflict":
            parts["conflict"].extend(i for i,_ in block)
            continue
        parts["duplicate"].extend(i for i,_ in block[1:])
        target = row["target"]
        if target == "matched":
            label = "verified"
        elif target == "absent_verified":
            label = "conflict" if row["attempt"] == "confirmed" else "candidate"
        else:
            label = "unknown"
        parts[label].append(first)
    print(json.dumps({"rows":line,"by_line":parts,"counts":{k:len(v) for k,v in parts.items()}}))
    return 1 if parts["conflict"] or parts["unknown"] else 0

if __name__ == "__main__":
    sys.exit(check(sys.argv[1]) if len(sys.argv)==2 else 2)
