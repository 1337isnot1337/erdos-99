"""Regular polygon diagnostics for the two-arc displacement, in local frames."""

from math import ceil, cos, pi, sin, sqrt


def test(k, exponent):
    assert k % 2
    delta = 2 * pi / k
    D = 0.5 / sin(delta / 4)
    s = D ** (-exponent)
    w = s / 100
    M = ceil(1e6 / s + 10 * sqrt(D * s))
    assert 16 * M < k // 4
    # The three diameter edges link i to i + (k-1)/2 for i=0,4M,8M.
    # In both traversals the displacement profile has length 7M.
    length = 7 * M
    e = 8 * s * delta
    cx, sx = cos(delta / 2), sin(delta / 2)

    def displacement(i):
        if i <= 0 or i > length:
            return 0.0, 0.0
        t = s * min(1.0, (length + 1 - i) / M) - (length + 1 - i) * e
        v = (3 + i % 2 if i <= 6*M else -1 - i % 2) * w
        return t, v

    samples = set()
    for i in (0, M, 3*M, 6*M, 6*M + M//2, length):
        samples.update(range(max(i-4, 0), min(i+4, length)+1))
    min_gain = min_norm = float('inf')
    for i in sorted(samples):
        t, v = displacement(i)
        u, h = displacement(i+1)
        # Compute the difference analytically to avoid loss of precision.
        dt = u if i == 0 else e - (s/M if i >= 6*M else 0)
        dx = cx*dt - sx*(h+v)
        dy = sx*(u+t) + cx*(h-v)
        min_gain = min(min_gain, (2*dx + dx*dx + dy*dy)/(w*w))
        if i > 0:
            dot = (-0.25 if t >= 0 else -1-4*s)*t
            dot += (1+4*s if v >= 0 else sqrt(3)/2)*v
            assert dot < 0
            min_norm = min(min_norm, -dot/w)
    assert min_gain > 0
    # Chords m steps or more outside the two diameters have this much slack.
    m = M - 1
    gap = 2 * D * sin(m*delta/4) * sin((m+1)*delta/4) / cos(delta/4)
    assert gap > 4*s
    # Maximum angular mismatch of the chord and radial vector at either end.
    angle = (2*m+1)*delta/4
    assert 3*w*cos(angle)-2*w-2*s*sin(angle)-16*s*s/D > 0
    print(f'k=10^{len(str(k))-1}+1 exponent={exponent:.5f} '
          f'min sampled edge gain/w^2={min_gain:.6f} min clearance rate/w={min_norm:.6f}')


if __name__ == '__main__':
    for power in (20, 23, 26, 30):
        for exponent in (1/3, 1/2):
            test(10**power + 1, exponent)
