"""Integer tests of the two cone comparisons in SPARSE.md."""
from random import Random
from itertools import product

def local():
    count = 0
    for l,u,m in product(range(35),range(35),range(1,25)):
        if l > u:
            continue
        a,b = max(l-m,0),max(u-m,0)
        d = u-l
        overlap = min(m,u)-min(m,l)
        assert (b-a)**2 >= d*d-2*d*overlap
        # four independent coin outcomes, integer numerator
        total = sum((x-y)**2 for x,y in product((l,a),(u,b)))
        assert total >= 4*d*d-8*d*overlap+(a-l)**2+(b-u)**2
        if u < m:
            for x,y in product((l,),(u,b)):
                assert (x-y)**2 >= d*d-2*d*overlap
        count += 1
    return count

def cone():
    rng = Random(412337)
    cases = 0
    for t in range(5,53):
        M = t*t
        for k in range(15):
            rows = [{i:0 for i in range(-10*t,10*t+1)}]
            prices = [(0,0)]
            for j in range(1,t+1):
                s,c = rng.choice((1,-1)),rng.randrange(t+1)
                prices.append((s,c))
                prev = rows[-1]
                curr = {i:max(prev[i],prev[i-s]-c,rng.randrange(1+t))
                        for i in range(-10*t+j,10*t-j+1)}
                if j == t//2:
                    curr[0] = 2*M
                rows.append(curr)
            assert sum(v>=M for i,v in rows[-1].items() if abs(i)<=t) >= t/2
            assert all(v<M for i,v in rows[-1].items() if 5*t<=abs(i))
            new = [rows[0]]
            for j in range(1,t+1):
                s,c = prices[j]
                cur = {i:max(v-M,0) if abs(i)<=7*t-j and (j<t or rng.randrange(2)) else v
                       for i,v in rows[j].items()}
                assert all(v>=max(new[-1][i],new[-1][i-s]-c) for i,v in cur.items())
                new.append(cur)
            cases += 1
    return cases

def cap():
    # Check the dichotomy using sorted prices for the given displacement.
    rng = Random(4543)
    count = 0
    for m in (600,800,1300):
        for case in range(105):
            j = m//50
            left,right = -rng.randint(j,2*j), rng.randint(j,2*j)
            sign = rng.choice((-1,1))
            steps = [(sign,rng.randrange(3)) for t in range(m//4)]
            steps += [(rng.choice((-1,1)),rng.randrange(100)) for t in range(m-j-len(steps))]
            rng.shuffle(steps)
            prices = {0:0}
            for s in (-1,1):
                total = 0
                for i,c in enumerate(sorted(v for a,v in steps if a==s)):
                    total += c
                    prices[s*(i+1)] = total
            inf = 10**10
            for a,b in list(prices.items())[::20]:
                for gap in range(-j,j+1):
                    h = min(prices.get(a+gap-left,inf), prices.get(a+gap-right,inf))
                    assert h <= b+2*(right-left)
                    count += 1
    return count

if __name__ == '__main__':
    print('steps',local(),'cones',cone(),'cap changes',cap())
