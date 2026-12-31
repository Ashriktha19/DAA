# Module M2 - API Rate Limiter
def rate_limiter(requests):
    n = len(requests)
    audits = 0
    i = 1
    while i < n:
        for j in range(i):              # j = 0 .. i-1
            _ = requests[j]             # Audit(Request[j])
            audits += 1
        i = i * 2
    return audits

for n in [8, 1000, 1024, 1_000_000]:
    k = (n - 1).bit_length()            # ceil(log2 n)
    print(f"n={n}: audits={rate_limiter(range(n))}, formula 2^k-1={2**k - 1}")