"""
benchmark.py

Benchmark the custom CSV reader and writer against Python's built-in csv module.
"""

import csv
import random
import string
import timeit
from typing import List

from custom_csv import CustomCsvReader, CustomCsvWriter

ROWS = 10_000
COLS = 5
SOURCE_FILE = "benchmark_input.csv"
CUSTOM_OUT = "benchmark_custom_out.csv"
STD_OUT = "benchmark_std_out.csv"


def random_field() -> str:
    base = "".join(random.choices(string.ascii_letters, k=8))
    extra = random.choice(["", ",X", '"Y"', "\nZ"])
    return base + extra


def generate_data() -> List[List[str]]:
    data = []
    for _ in range(ROWS):
        row = [random_field() for _ in range(COLS)]
        data.append(row)
    return data


def create_source_file() -> None:
    random.seed(42)
    data = generate_data()
    with open(SOURCE_FILE, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(data)


def benchmark_custom_writer() -> float:
    random.seed(42)
    data = generate_data()

    def run() -> None:
        with open(CUSTOM_OUT, "w", encoding="utf-8", newline="") as f:
            writer = CustomCsvWriter(f)
            writer.write_rows(data)

    return timeit.timeit(run, number=3)


def benchmark_std_writer() -> float:
    random.seed(42)
    data = generate_data()

    def run() -> None:
        with open(STD_OUT, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(data)

    return timeit.timeit(run, number=3)


def benchmark_custom_reader() -> float:
    def run() -> None:
        with open(SOURCE_FILE, "r", encoding="utf-8", newline="") as f:
            reader = CustomCsvReader(f)
            for _ in reader:
                pass

    return timeit.timeit(run, number=3)


def benchmark_std_reader() -> float:
    def run() -> None:
        with open(SOURCE_FILE, "r", encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            for _ in reader:
                pass

    return timeit.timeit(run, number=3)


if __name__ == "__main__":
    print("Creating benchmark input file...")
    create_source_file()

    print("Running writer benchmarks...")
    custom_w = benchmark_custom_writer()
    std_w = benchmark_std_writer()

    print("Running reader benchmarks...")
    custom_r = benchmark_custom_reader()
    std_r = benchmark_std_reader()

    print("\n=== Benchmark Results (3 runs each) ===")
    print("Writer:")
    print(f"  CustomCsvWriter: {custom_w:.4f} seconds")
    print(f"  csv.writer     : {std_w:.4f} seconds")

    print("\nReader:")
    print(f"  CustomCsvReader: {custom_r:.4f} seconds")
    print(f"  csv.reader     : {std_r:.4f} seconds")
