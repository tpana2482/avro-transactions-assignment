import csv
import json
import sys
from fastavro import writer, parse_schema

csv_path = sys.argv[1]
avro_path = sys.argv[2]
schema_path = sys.argv[3]

with open(schema_path) as f:
    schema = json.load(f)

parsed_schema = parse_schema(schema)

records = []
with open(csv_path, newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        record = {}
        for field in schema["fields"]:
            name = field["name"]
            value = row.get(name)

            if value is None or value == "":
                if "default" in field:
                    record[name] = field["default"]
                else:
                    raise ValueError(f"Missing field {name}")
            else:
                if field["type"] in ["long", "int"]:
                    record[name] = int(value)
                elif field["type"] in ["double", "float"]:
                    record[name] = float(value)
                else:
                    record[name] = value

        records.append(record)

with open(avro_path, "wb") as out:
    writer(out, parsed_schema, records)

