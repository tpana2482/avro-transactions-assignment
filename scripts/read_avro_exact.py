import csv
import sys
from fastavro import reader

avro_path = sys.argv[1]
columns = sys.argv[2].split(",")
two_dp_fields = set()

if len(sys.argv) >= 4 and sys.argv[3].strip():
    two_dp_fields = set(sys.argv[3].split(","))

def fmt_2dp(x):
    if x is None:
        return ""
    return f"{float(x):.2f}"

with open(avro_path, "rb") as f:
    r = reader(f)

    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(columns)

    for rec in r:
        out_row = []
        for c in columns:
            v = rec.get(c)
            if c in two_dp_fields:
                out_row.append(fmt_2dp(v))
            else:
                out_row.append("" if v is None else str(v))
        w.writerow(out_row)

