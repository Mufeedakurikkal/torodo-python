from pathlib import Path
from decimal import Decimal
import csv
import re


def calculate_checksum(body):
    value = 0
    for byte in body.encode("ascii", errors="replace"):
        value ^= byte
    return f"{value:02X}"


files = sorted(Path(".").glob("*.kl3"))

good_lines = []
broken_lines = []

for file_path in files:
    with open(file_path, "r", encoding="utf-8-sig") as file:

        for line_no, line in enumerate(file, start=1):
            line = line.strip()

            if not line.startswith("R|"):
                continue

            parts = line.split("|")
            reason = None

            # Rule 1: Exactly 9 fields
            if len(parts) != 9:
                reason = "malformed"

            # Rule 2: Check checksum
            else:
                body, _, checksum = line.rpartition("|")
                expected = calculate_checksum(body)

                if checksum.upper() != expected:
                    reason = "bad_checksum"

            # Rule 3: Check quantity
            if reason is None:
                quantity_text = parts[4].replace(",", ".")

                if not re.fullmatch(r"\d+(\.\d+)?", quantity_text):
                    reason = "malformed"
                else:
                    quantity = Decimal(quantity_text)

                    if quantity < Decimal("0.50") or quantity > Decimal("120.00"):
                        reason = "qty_out_of_range"

            if reason:
                broken_lines.append([
                    file_path.name, line_no, reason, line
                ])
            else:
                good_lines.append([
                    file_path.name, line_no, line
                ])


# Save good records
with open("good_lines.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["source_file", "line_no", "raw_line"])
    writer.writerows(good_lines)


# Save broken records
with open("broken_lines.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["source_file", "line_no", "reason", "raw_line"])
    writer.writerows(broken_lines)


print("Total files checked:", len(files))
print("Good lines:", len(good_lines))
print("Broken lines:", len(broken_lines))
print("CSV files created successfully!")
