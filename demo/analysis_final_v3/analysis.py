import sys

from helpers import read_column, summarise

# usage: python analysis.py <file.csv> <column>
path, column = sys.argv[1], sys.argv[2]
print(summarise(read_column(path, column)))
