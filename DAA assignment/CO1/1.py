# Module M1 - Duplicate-Listing Detector (brute force, as in the assignment)
def detect_duplicates(products):
    n = len(products)
    comparisons = 0
    duplicates = set()
    for i in range(n - 1):              # i = 0 .. n-2
        for j in range(i + 1, n):       # j = i+1 .. n-1
            comparisons += 1            # basic operation
            if (products[i]["title"] == products[j]["title"]
                    and products[i]["seller"] == products[j]["seller"]):
                duplicates.add(j)       # MarkDuplicate(j)
    return duplicates, comparisons

sample = [
    {"title": "Phone", "seller": "A"},
    {"title": "Laptop", "seller": "B"},
    {"title": "Phone", "seller": "A"},
    {"title": "Phone", "seller": "C"},
]
dups, count = detect_duplicates(sample)
n = len(sample)
print("Duplicate positions:", sorted(dups))
print("Comparisons:", count, "| Formula n(n-1)/2:", n * (n - 1) // 2)