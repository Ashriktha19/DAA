# Parts (f) and (g) - bound check and time estimates at 10^8 operations/second
import math

def f(n):
    return 3 * n * n + 10 * n * math.log2(n) + 50

print("Check 3n^2 <= f(n) <= 63n^2:",
      all(3 * n * n <= f(n) <= 63 * n * n for n in range(1, 100001)))

n = 1_000_000
L = math.log2(n)
modules = {
    "M1": n * (n - 1) / 2,
    "M2": 2 ** math.ceil(L) - 1,
    "S2": math.floor(L) + 1,
    "M4 current": 2 * n * n - n,
    "M4 redesign": n * L + n,
    "M5 engine": n * L * (L + 1) / 2 + n,
    "M5 report": f(n),
}
for name, ops in modules.items():
    seconds = ops / 1e8
    status = "FAIL" if seconds > 600 else "PASS"
    print(f"{name:12} ops={ops:.4g}  time={seconds:.4g} s  {status}")
