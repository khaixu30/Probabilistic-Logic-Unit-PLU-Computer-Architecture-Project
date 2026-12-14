def lfsr(seed, taps):
    s = seed
    while True:
        yield s
        fb = 0
        for t in taps:
            fb ^= (s >> t) & 1
        s = ((s << 1) & 0xFF) | fb

TAPS1 = (7, 5, 4, 3)   # polynomial x^8+x^6+x^5+x^4+1
TAPS2 = (7, 6, 5, 0)   # polynomial x^8+x^7+x^6+x^1+1

def period(seed, taps):
    g = lfsr(seed, taps)
    first = next(g)
    n = 1
    while next(g) != first:
        n += 1
    return n

def run(A, B, N, same=False):
    g1 = lfsr(0x01, TAPS1)
    g2 = lfsr(0x01 if same else 0xA5, TAPS1 if same else TAPS2)
    ones = 0
    for _ in range(N):
        r1, r2 = next(g1), next(g2)
        ones += 1 if (r1 <= A and r2 <= B) else 0
    return ones

print(period(0x01, TAPS1), period(0xA5, TAPS2))   # must print 255 255
for name, a, b in [('T1',128,128),('T2',255,255),('T3',0,77),
                   ('T4',64,192),('T5',26,26)]:
    for n in (64, 255, 1020):
        print(name, a, b, n, run(a, b, n), round(a*b/255*n/255))
print('T6', run(128, 128, 255, same=True))