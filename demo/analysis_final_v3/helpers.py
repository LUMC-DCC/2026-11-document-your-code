import csv
import statistics


def read_column(path, column):
    """Return the numeric values of one column of a CSV file."""
    with open(path, newline="") as f:
        return [float(row[column]) for row in csv.DictReader(f) if row[column] != ""]


def summarise(values):
    """Return n, mean and standard deviation of a list of numbers."""
    # stdev needs at least two values; report None rather than crash
    sd = statistics.stdev(values) if len(values) > 1 else None
    return {"n": len(values), "mean": statistics.mean(values), "sd": sd}
