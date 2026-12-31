S = [12,5,6,11,9,0,10,13,3,14,15,8,4,7,1,2]

def anf(i):
    a = [S[x] >> i & 1 for x in range(16)]
    for k in (1, 2, 4, 8):
        for x in range(16):
            if x & k:
                a[x] ^= a[x ^ k]
    return ["".join(f"x{j}" for j in range(4) if m >> j & 1) or "1"
            for m in range(16) if a[m]]

def nl(i):
    return min(sum((S[x] >> i & 1) != (bin(w & x).count("1") + c) % 2
                   for x in range(16))
               for w in range(16) for c in (0, 1))

for i in range(4):
    print(f"S{i} =", " XOR ".join(anf(i)), "| NL =", nl(i))

for a in range(16):
    row = [0] * 16
    for x in range(16):
        row[S[x] ^ S[x ^ a]] += 1
    print(a, row)
