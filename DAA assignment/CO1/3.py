# Module M3 - Product Search (S1: sequential, S2: binary)
def sequential_search(catalogue, key):
    comparisons = 0
    for index, item in enumerate(catalogue):
        comparisons += 1
        if item == key:
            return index, comparisons
    return -1, comparisons

def binary_search(index_list, key):
    low, high, comparisons = 0, len(index_list) - 1, 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1                # one three-way comparison
        if index_list[mid] == key:
            return mid, comparisons
        elif key < index_list[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1, comparisons

n = 1_000_000
data = range(1, n + 1)
for label, key in [("first", 1), ("middle of index", (n + 1) // 2), ("last", n), ("absent", n + 1)]:
    print(f"{label:16} S1={sequential_search(data, key)[1]:>8}  S2={binary_search(data, key)[1]}")

p = 0.5
print("S1 average for p=0.5:", p * (n + 1) / 2 + (1 - p) * n)
