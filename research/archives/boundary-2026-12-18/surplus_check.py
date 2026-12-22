"""Exhaust small conflict matrices for the two matching implications of the trial test."""
from itertools import combinations, product


def unions(masks):
    for k in range(1,len(masks)+1):
        for indices in combinations(range(len(masks)),k):
            value=0
            for j in indices:
                value |= masks[j]
            yield k,value


def matches(masks,excluded,skips=0):
    if not masks:
        return True
    if skips and matches(masks[1:],excluded,skips-1):
        return True
    available = masks[0] & ~excluded
    while available:
        bit=available & -available
        if matches(masks[1:],excluded|bit,skips):
            return True
        available ^= bit
    return False


def main():
    ok=eq=0
    for m,n in [(2,3),(3,4),(4,5)]:
        for masks in product(range(1,1<<n),repeat=m):
            # Degree comparisons for one or two corner blockers.
            terms=list(unions(masks))
            if any(k>seen.bit_count() for k,seen in terms):
                continue
            for B in [1,3]:
                if any(k+1>(seen|B).bit_count() for k,seen in terms):
                    continue
                assert matches(masks,B,B.bit_count()-1)
                ok+=1
                pair=masks[0]|masks[1]
                if pair&B==B and pair.bit_count()==3:
                    assert matches(masks[2:],pair)
                    eq+=1
    print(ok, 'blocker tests and',eq,'extensions verified')


if __name__=='__main__':
    main()
