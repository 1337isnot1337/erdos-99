"""Integer tests of the obstruction to a high passage between two sets of rays."""
from bisect import bisect_left
from random import Random

rng=Random(543)
cnt=0
for n in (60,100,160,240):
    # The intercepts are intentionally not equally spaced.
    positions=[sorted([-5*n,5*n]+[i for i in range(-5*n+1,5*n) if not rng.randrange(7)]) for _ in range(2)]
    def span(pos,b):
        j=bisect_left(pos,b)
        if not j or j==len(pos) or pos[j]==b: return
        return pos[j-1],pos[j]
    for pair in [(-2,1),(-1,0),(1,2)]:
        for y in range(1,n+1):
            for x in range(-10,11):
                intervals=[span(P,x-y*m) for P,m in zip(positions,pair)]
                if None in intervals:continue
                a,b=intervals
                if max(a[0],b[0])<min(a[1],b[1]):
                    assert (pair[1]-pair[0])*y < a[1]-a[0]+b[1]-b[0]
                else:
                    assert not set(range(a[0]+1,a[1])).intersection(range(b[0]+1,b[1]))
                cnt+=1
print(cnt,"open-gap intersection tests")
