"""转换已脱敏的事件。先全量校验，再以独占创建方式生成 TSV。"""
import csv
from datetime import datetime
import json
from pathlib import Path
import sys

KEYS = ("time","task","phase","decision","why","evidence","result","next")

def strict(pairs):
    event = dict(pairs)
    if len(event)!=len(pairs) or set(event)!=set(KEYS):
        raise ValueError
    return event

def cell(v):
    if not isinstance(v,str):
        raise ValueError
    v=" ".join(v.replace("\ufeff","").split())
    if not v or not v.isprintable():
        raise ValueError
    return "'"+v if v.startswith(("=","+","-","@")) else v

def main(src,dest):
    rows=[]
    line=0
    try:
        if Path(dest).suffix.lower()!=".tsv":
            raise ValueError
        with open(src,encoding="utf-8-sig") as f:
            for line,raw in enumerate(f,1):
                event=json.loads(raw,object_pairs_hook=strict)
                if not isinstance(event,dict):
                    raise ValueError
                row=[cell(event[k]) for k in KEYS]
                if datetime.fromisoformat(row[0]).utcoffset() is None:
                    raise ValueError
                rows.append(row)
        if not rows:
            raise ValueError
    except (OSError,ValueError,RecursionError):
        print("Invalid input or suffix. Line:",line,file=sys.stderr)
        return 2
    try:
        with open(dest,"x",encoding="utf-8-sig",newline="") as f:
            w=csv.writer(f,delimiter="\t")
            w.writerow(("时间","任务","阶段","决定","依据","证据定位","结果","下一步"))
            w.writerows(rows)
    except OSError:
        print("Output unavailable or incomplete; check destination.",file=sys.stderr)
        return 3
    print("rows:",len(rows))
    return 0

if __name__=="__main__":
    sys.exit(main(*sys.argv[1:]) if len(sys.argv)==3 else 2)
