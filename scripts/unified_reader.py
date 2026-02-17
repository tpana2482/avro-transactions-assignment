import csv
import json
import sys
from fastavro import reader, parse_schema

avro_path = sys.argv[1]
reader_schema_path = sys.argv[2]

def fmt_2dp(x):
    if x is None:
        return ""
    return f"{float(x):.2f}"

with open(reader_schema_path) as f:
    reader_schema = parse_schema(json.load(f))

cols = ["id", "event_time", "total_amount", "user_email", "currency"]

with open(avro_path, "rb") as f:
    r = reader(f, reader_schema=reader_schema)

    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(cols)

    for rec in r:
        w.writerow([
            "" if rec.get("id") is None else str(rec.get("id")),
            "" if rec.get("event_time") is None else str(rec.get("event_time")),
            fmt_2dp(rec.get("total_amount")),
            "" if rec.get("user_email") is None else str(rec.get("user_email")),
            "" if rec.get("currency") is None else str(rec.get("currency")),
        ])

