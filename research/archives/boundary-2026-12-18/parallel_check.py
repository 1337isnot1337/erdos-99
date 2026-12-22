"""Signed area, collapsed faces, and cancellation on finite patches."""
from itertools import product

def cross(p,q):
    return p[0]*q[1]-p[1]*q[0]

def complete(steps):
    p = (0,0)
    vertices = [p]
    for x,y in steps:
        p = (p[0]+x,p[1]+y)
        vertices.append(p)
    assert p == (0,0)
    return vertices

def line_integral(path):
    return sum((x+u)*(v-y) for (x,y),(u,v) in zip(path,path[1:]))

def area2(path):
    assert path[0] == path[-1]
    result = sum(cross(p,q) for p,q in zip(path,path[1:]))
    assert result == line_integral(path)
    return result

dirs = [(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]
def faces(lo,hi):
    for a,b,c,d,e,f in product(range(lo,hi+1),repeat=6):
        # solve for the two axis steps
        coeffs = [a,b,c,d,a+b-d-e+f,e,b+c+d-e-f,f]
        if all(lo <= t <= hi for t in coeffs):
            yield [(x*t,y*t) for (x,y),t in zip(dirs,coeffs) if t]

if __name__ == "__main__":
    counts = [0,0,0]
    for steps in faces(0,5):
        area = area2(complete(steps))
        assert area >= 0
        assert (area == 0) == (len(steps) <= 2)
        if len(steps) == 2:
            assert steps[0] == tuple(-x for x in steps[1])
        counts[min(len(steps)//2,2) if len(steps)<=2 else 2] += 1
    print("zero, segment, positive", counts)
    assert all(counts)

    # Arbitrary integer images inside an m by n patch, constant on the
    # lower and upper lines. On the two outer paths heights increase,
    # with fixed slope bound L=3, tested with both extreme signs.
    total = 0
    for m,n,L,r in product(range(2,8),range(2,11),(1,2,3),range(17)):
        def pos(i,j):
            if j in (0,n):
                return (0,j)
            if i in (0,m):
                return (L*min(j,n-j)*(1 if i else -1),j)
            return ((i**3-j**2+r) % 37-18,(2*i-r*j)%53-26)
        s = sum(area2([pos(i,j),pos(i+1,j),pos(i+1,j+1),pos(i,j+1),pos(i,j)])
                for i in range(m) for j in range(n))
        right = [pos(m,j) for j in range(n+1)]
        left = [pos(0,j) for j in range(n+1)]
        assert s == line_integral(right)-line_integral(left)
        assert 0 <= s <= 4*L*n*n
        total += 1
    print("strip telescoping checks", total)
