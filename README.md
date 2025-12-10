# Custom CSV Parser in Python

## Overview

This project implements a **custom CSV reader and writer from scratch in Python**, without using Python’s built-in `csv` module for parsing.

The objective is to understand low-level CSV parsing and serialization concepts such as:

- Quoted fields
- Escaped quotes (`""`)
- Newlines inside quoted fields
- Streaming file reading without loading entire files into memory
- Correct CSV writing rules

A benchmarking script compares the custom implementation with Python’s standard `csv` library.

---

## Features

### CustomCsvReader
- Implemented as an iterator
- Parses comma-separated values
- Handles quoted fields
- Correctly interprets escaped quotes (`""`)
- Supports multiline fields
- Streams input data row by row

### CustomCsvWriter
- Writes lists of data to CSV
- Automatically quotes fields when needed
- Escapes internal quotes correctly
- Produces CSV readable by any standard parser

---

## Project Structure

```
.
├── custom_csv.py
├── benchmark.py
├── README.md
└── requirements.txt
```

---

## Setup Instructions

### Prerequisites
- Python 3.8+

### Installation

```bash
git clone <your-repository-url>
cd python-custom-csv-parser
pip install -r requirements.txt
```

---

## Usage Examples

### Writing CSV

```python
from custom_csv import CustomCsvWriter

data = [
    ["simple", "row"],
    ["with,comma", "normal"],
    ['quote " inside', "ok"],
    ["multi\nline", "field"],
]

with open("output.csv", "w", encoding="utf-8", newline="") as f:
    writer = CustomCsvWriter(f)
    writer.write_rows(data)
```

### Reading CSV

```python
from custom_csv import CustomCsvReader

with open("output.csv", "r", encoding="utf-8", newline="") as f:
    reader = CustomCsvReader(f)
    for row in reader:
        print(row)
```

---

## Benchmark

### How to Run

```bash
python3 benchmark.py
```

---

## Benchmark Results

| Operation | Implementation     | Time (3 runs) |
|----------|--------------------|---------------|
| Write    | CustomCsvWriter    | 0.0267 sec |
| Write    | csv.writer         | 0.0170 sec |
| Read     | CustomCsvReader    | 0.2835 sec |
| Read     | csv.reader         | 0.0161 sec |

---

## Benchmark Analysis

Python’s built-in `csv` module is faster because it is implemented in optimized C code.  
The custom implementation is slower (expected) because it is written entirely in Python and processes text character by character.

Despite this, the custom parser correctly handles quoted fields, escaped quotes,
multiline fields, and streaming file processing, producing valid output equivalent
to standard CSV tools.

---

## Notes
- Uses ONLY Python standard library
- Follows PEP 8 guidelines
- All file operations use context managers

---

## License
MIT License
