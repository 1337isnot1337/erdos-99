> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/TRIPLES.md) · source SHA-256 `3506ea9f2341219cb888633fd551d5a4a0a997389a3cf194ee8cb8f905ceb1b8`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Two depths for a gap of length three

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

We use the typical limit and notation of [WEDGES.md](WEDGES.md). In this note the vertical coordinate $`t`$ is height above the first tip line, so the wall is at $`t=-a`$, $`a=\sqrt3/2`$. Write $`Y`$ for the remaining sites in $`t\ge0`$, and $`F(h)`$ for their mean count per unit horizontal length in $`0\le t<h`$. The shallow count of §1 of [TAIL.md](TAIL.md) gives $`F(h)\ge h/a`$ for the whole limiting law, by counting to height $`a+h`$ and subtracting the wall.

**Exclusion.** It is impossible that almost surely every gap between consecutive occupied tips has length three with the intervening nontip tangent at horizontal offset of magnitude at most $`1/10000`$ from its wall vertex. This also holds for any invariant subpopulation of positive probability on which the two mean lower bounds hold conditionally at $`h=0.9,1.3`$. In particular it holds on the part with dense projected heights of the lattice at infinity, and the part with irrational primitive horizontal period. The justification for those conditional bounds is given in §4.

## 1. The central tangent forces both candidates into contact

In one such gap the endpoints are $`(0,0),(3,0)`$ and the tangent to the middle wall vertex is
```math
 X=(1.5+u,b),\qquad |u|\le0.0001,\qquad
 b=\sqrt{1-u^2}-a\in(0.1339,0.134).
```
By the endpoint assertion of the wedge note there are two distinct nontangent sites
```math
 U=(x,y),\qquad U'=(3-x',y')
```
in the closed disks about the two missing tips. For either site, writing its coordinates from the nearer end, $`0.5\le x\le1.0001`$, $`0\le y\le1`$. This uses the angular intervals in (1) there. In fact $`y>0.72`$. Otherwise separation from the end tip gives $`x\ge\sqrt{1-0.72^2}>0.693`$ and the squared distance to $`X`$ is at most $`(1.5001-0.693)^2+(0.72-0.1339)^2<1`$. Similarly, if the site touches $`X`$ then
```math
 x\ge1.4999-\sqrt{1-(0.72-0.134)^2}>0.689 .
```

Every further site with projection in $`[0,3]`$ has $`t\ge a`$, by the last observation of §3 of the wedge note and uniqueness in the disks. Indeed the nearest tip outside the two missing ones would be occupied. For $`a\le t\le1.134`$, such a site has horizontal distance greater than $`0.910`$ from both $`U,U'`$ since $`\max(1-a,1.134-0.72)=0.414`$. Thus if it touches $`X`$, its projection is between $`U`$ and $`U'`$. Outside them its projection would be below $`0.091`$ or above $`2.909`$, too far. There is room for at most one such further contact, since the horizontal span between $`U`$ and $`U'`$ is at most two and the remaining interval has length at most $`2-2(0.910)`$, with vertical range $`1.134-a`$. If either of $`U,U'`$ touches $`X`$, their span is less than $`3-0.689-0.5<2(0.910)`$ and there is no further contact.

The site $`X`$ must have at least two contacts besides its one wall vertex. Otherwise the at most two contact directions lie in a closed semicircle. Move $`X`$ a small distance in a direction with nonpositive dot product with both. The quadratic term opens the contacts strictly, and this would free the only limiting blocker at the middle wall vertex. The finite transfer is the same as in the wedge note. Since any contact besides the wall must have $`t\le b+1<1.134`$, the preceding paragraph forces both $`U`$ and $`U'`$ to touch $`X`$.

## 2. The two cut levels

Take
```math
 A=0.9,\qquad H=1.3,\qquad g(v)=\sqrt{1-v^2}.
```
A further site with $`a\le t\le H`$ must have horizontal distances at least $`g(H-y)`$ and $`g(H-y')`$ from the two candidates. Indeed $`H-y\ge y-a`$ even at $`y=1`$. Both are greater than $`0.814`$. Their span is less than $`3-2(0.689)<2(0.814)`$, so the further site can only occur within $`0.187`$ horizontally of one of the end tips. It has $`t\ge g(0.187)>0.9`$ by separation from the tip. At most one site can occur there even counting both sides of such a tip, since $`(2\cdot0.187)^2+(1.3-0.9)^2<1`$.

In two adjacent gaps of the specified form, any such extra site near their common tip needs **both** neighbouring candidates to have $`y>A`$. To see this, the clearance beyond one side of the tip, as allowed by its candidate in that gap, is
```math
 x-g(H-y)=l-g(y-b)-g(H-y),\qquad |l-1.5|\le0.0001 ,
```
where $`l`$ is the distance in projection to that gap's $`X`$. This follows from the contact proved above. The expression increases with $`y`$ on $`[0.72,1]`$ since $`y-b>H-y`$ and $`v/g(v)`$ is increasing. It is less than $`0.047`$ at $`1`$ and less than $`-0.059`$ at $`0.9`$, using $`l\le1.5001`$ and $`b\ge0.1339`$. The two signed clearances must sum to a nonnegative number, hence neither candidate may have $`y\le0.9`$.

## 3. Counting

Take a run of $`n`$ such intervals. Count each left end, its middle tangent and its two candidates, for a base of $`4n`$. If $`r`$ of the candidates have height greater than $`A`$, the early cut counts at most $`4n-r+O(1)`$. The late cut counts at most $`4n+r/2+O(1)`$, because each extra site requires two different high candidates and each of these can serve at only one end. The absolute end errors allow the two exterior tips and their neighbours. Consequently in a law consisting entirely of such intervals
```math
 F(A)+2F(H)\le 4,\qquad
 (A+2H)/a=3.5/a>4 .
```
This contradicts the two required lower bounds. The argument does not rule out every positive frequency of these intervals mixed with other types.

## 4. Conditional cut bounds

Here is a more general fact. Let $`G(t)`$ be the conditional mean count per unit length of the original $`S`$ below height $`t>0`$, including the wall, given the horizontal shift invariant sets. For each fixed $`t`$ almost surely
```math
 G(t)\ge t/a
```
on the events that the lattice at infinity has dense projected heights or irrational primitive horizontal period. For integer primitive horizontal period $`\ell`$, one obtains $`G(t)\ge\lfloor t\ell/a\rfloor/\ell`$ by this argument.

Indeed delete all sites of $`S`$ below $`t`$ and translate the rest down by $`t`$. This gives a packing with surface count $`\sigma+t/a-G(t)`$ in the notation of [SURFACE.md](SURFACE.md). For the count, the erased part has mean $`G(t)`$ by the ergodic theorem. On the full packing translate the top weight in §1 of that note by $`t`$ upwards before the erasure, gaining a strip of area $`t`$ per unit length, with unchanged limiting excess. The new lattice at infinity is translated down by $`t`$. For dense projected heights (2) of the surface note now gives the first bound. For primitive horizontal period $`\ell`$ put $`b_*=a/\ell`$. Translate the new packing upwards by the representative $`\Delta\in[0,b_*)`$ of $`t+ma`$ modulo $`b_*`$. Its lattice matches the vertical phase of the extension by $`m`$ rows, and this last lift costs only $`\Delta/a`$ in surface count. Hence $`G(t)\ge(t-\Delta)/a`$ for all integers $`m\ge0`$. For irrational $`\ell`$ the infimum of $`\Delta`$ is zero. For integer $`\ell`$ take $`m=0`$. This proves the claims. One may use a common probability-one set by taking rational $`t`$ and approximating from below at continuity levels, or just apply the argument for the fixed finitely many levels required here.

For the stated conditional exclusion take $`t=a+A,a+H`$, then subtract the wall contribution one and average over any invariant subpopulation satisfying the full estimates. The assertion about the integral periods provides a weaker estimate in general.
