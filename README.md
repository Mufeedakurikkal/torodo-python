
# KL-3 Data File Parser

## Project Overview
This project is part of the Torodo Python Development Internship – Task 2.

The project uses Python to read and validate KL-3 data export files. It identifies valid and invalid records and saves the results into separate CSV files.

## Features
- Reads multiple KL-3 export files.
- Checks whether each record contains exactly 9 fields.
- Validates record checksums.
- Checks quantity values against the permitted range (0.50–120.00).
- Separates valid and invalid records.
- Exports results into CSV files with rejection reasons.

## Technologies Used
- Python
- CSV module
- Decimal module
- pathlib module
- Regular Expressions

## Project Files

| File | Description |
|---|---|
| `check_broken.py` | Main validation program |
| `explore.py` | Explores KL-3 files and counts records |
| `good_lines.csv` | Contains valid records |
| `broken_lines.csv` | Contains invalid records and reasons |

## How to Run

1. Open the project folder in a terminal.
2. Navigate to the folder containing the `.kl3` files and Python scripts.
3. Run:

```bash
python check_broken.py
```

## Output Summary

The program checked 32 KL-3 files.

- Total valid records: 1,778
- Total invalid records: 21

The results are based on the three validation rules implemented in this project.

## Learning Outcomes
- Reading and processing files using Python.
- Working with CSV files.
- Validating structured data.
- Identifying malformed records.
- Handling data validation errors.
