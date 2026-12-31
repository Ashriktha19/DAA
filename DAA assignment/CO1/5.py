# Module M5 - split in halves and sort by revenue at every level
import math
import random

def analyse(records, stats):
    if len(records) <= 1:
        stats["ops"] += 1               # T(1) = 1
        return
    mid = len(records) // 2
    analyse(records[:mid], stats)
    analyse(records[mid:], stats)
    sorted(records)                     # sort by revenue at this level
    stats["ops"] += len(records) * int(math.log2(len(records)))  # n log n model

for n in [256, 1024, 4096]:
    stats = {"ops": 0}
    analyse([random.randint(1, 10000) for _ in range(n)], stats)
    L = int(math.log2(n))
    print(f"n={n}: ops={stats['ops']}, formula nL(L+1)/2+n={n * L * (L + 1) // 2 + n}")
