# Avro Transactions Assignment

## Setup
uv add fastavro

## Part 1
uv run python scripts/csv_to_avro.py data/transactions_v1.csv data/transactions_v1.avro schemas/transactions_v1.avsc
uv run python scripts/read_avro_exact.py data/transactions_v1.avro id,event_time,user_email,amount amount > out_v1.csv
diff -u data/transactions_v1.csv out_v1.csv

## Part 2
uv run python scripts/csv_to_avro.py data/transactions_v2.csv data/transactions_v2.avro schemas/transactions_v2.avsc
uv run python scripts/read_avro_exact.py data/transactions_v2.avro id,event_time,total_amount,currency total_amount > out_v2.csv
diff -u data/transactions_v2.csv out_v2.csv

## Part 3 (Unified Reader)
uv run python scripts/unified_reader.py data/transactions_v1.avro schemas/unified_reader.avsc
uv run python scripts/unified_reader.py data/transactions_v2.avro schemas/unified_reader.avsc

## Notes
- Explicit Avro schemas used for writing
- Unified reader supports schema evolution via alias:
  - total_amount aliases amount
- No branching based on filename/version
- CSV not re-read in Part 3

