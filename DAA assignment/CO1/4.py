# Module M4 - operation-count simulation of the recurrences (T(1) = 1)
def T(n, a):
    if n == 1:
        return 1
    total = n                           # linear-time merge
    for _ in range(a):                  # a subproblems of size n/2
        total += T(n // 2, a)
    return total

print(f"{'n':>6} {'current 4T(n/2)+n':>20} {'redesign 2T(n/2)+n':>20}")
for n in [64, 128, 256, 512, 1024]:
    print(f"{n:>6} {T(n, 4):>20} {T(n, 2):>20}")
