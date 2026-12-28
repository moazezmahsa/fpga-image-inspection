"""Print the range of edge counts for good and defective parts.

Usage: python -m model.show_counts [number of parts per row]
"""

import sys

from model.inspection import edge_count
from model.parts import DEFECTS, make_part

number = int(sys.argv[1]) if len(sys.argv) > 1 else 200
for defect in (None, *DEFECTS):
    counts = [edge_count(make_part(seed, defect)) for seed in range(number)]
    print(f"{defect or 'good':14} {min(counts):4} to {max(counts):4}")
