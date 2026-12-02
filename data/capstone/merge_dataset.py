from pathlib import Path
import csv

HERE = Path(__file__).resolve().parent
OUT = HERE / "us_county_overdose_mortality_1999_2024.csv"
PARTS = [
    HERE / "us_county_overdose_mortality_1999_2003.csv",
    HERE / "us_county_overdose_mortality_2004_2008.csv",
    HERE / "us_county_overdose_mortality_2009_2013.csv",
    HERE / "us_county_overdose_mortality_2014_2018.csv",
    HERE / "us_county_overdose_mortality_2019_2023.csv",
    HERE / "us_county_overdose_mortality_2024_2024.csv",
]

expected_header = None
rows_written = 0

with OUT.open("w", newline="", encoding="utf-8") as out_f:
    writer = None
    for part in PARTS:
        with part.open("r", newline="", encoding="utf-8") as in_f:
            reader = csv.reader(in_f)
            header = next(reader)
            if expected_header is None:
                expected_header = header
                writer = csv.writer(out_f)
                writer.writerow(header)
            elif header != expected_header:
                raise ValueError(f"Header mismatch in {part.name}")
            for row in reader:
                writer.writerow(row)
                rows_written += 1

if rows_written != 81692:
    raise ValueError(f"Expected 81,692 data rows, got {rows_written:,}")

print(f"Wrote {OUT}")
print(f"Rows: {rows_written:,}")
