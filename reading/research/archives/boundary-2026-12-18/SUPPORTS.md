> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/SUPPORTS.md) · source SHA-256 `ea99910a62101732a30bbbbeda827178c43bb2a9feecbdc70a2a675455d5a83e`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Counting supports with no row hypothesis

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Let $`a=\sqrt3/2`$. Consider a sequence of globally optimal strictly filled convex unit polygons as in [PROOF.md](PROOF.md), with diameters $`D\to\infty`$, vertex counts $`k`$, vertex set $`P`$, interior sets $`Y`$ and maximum turn tending to zero. Write $`d(y)`$ for the distance to the polygon boundary, $`b(y)`$ for distance to $`P`$ and $`X`$ for the union of reflection blockers. Each vertex has a blocker. I use the additional conclusion that each member of $`X`$ is the only blocker at some vertex, as in §8 of https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/essential-blockers.md. Only the hypotheses just listed enter the proof. The comparison with the count in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/second-layer.md involves different tolerances.

**Proposition.** For $`\epsilon,\eta>0`$, count distinct $`z\in Y\setminus X`$ for which
```math
 a+\eta\le d(z)\le2+\epsilon,\qquad b(z)\ge1+\eta,
 \qquad \exists y\in Y:\ b(y)\le1+\epsilon,\quad |z-y|\le1+\epsilon .
```
Writing the count as $`N_D(\epsilon,\eta)`$ along the sequence,
```math
 \lim_{\epsilon\downarrow0}\lim_{\eta\downarrow0}\liminf_{D\to\infty}
 \frac{N_D(\epsilon,\eta)}{k}\ \ge\ \frac25.
```
In particular at least $`(2/5-o(1))k`$ distinct points of depth at most $`2+o(1)`$ are nearly at unit distance from points nearly tangent to the wall. There is no claimed rate for this last assertion. The intermediary may be a point outside $`X`$.

## Geometry of the limit

Centre at any chosen vertex and use the outgoing side and its inward normal for axes. Pass to a local subsequential limit, keeping the marks of points in $`X`$. The vertices become $`\mathbb Z\times\{0\}`$, the wall. The remaining set $`S`$ is separated by at least one, lies at height at least $`a`$ and has distance at least one from the wall vertices. Each wall vertex touches some marked point. In bounded neighbourhoods the nearest wall distances and depths converge to their flat versions, by the local straight-chain property and the fact that all vertices at bounded distance are at bounded cyclic distance. Uniform packing bounds in each bounded window give the required compactness by a diagonal argument.

Call every point of $`S`$ touching a wall vertex tangent. Every marked point is tangent. Tangent points are of the form
```math
 x=(i+u,g(u)),\quad |u|\le1/2,\quad g(u)=\sqrt{1-u^2}.
```
Those at height $`a`$ are called tips. A point $`z\in S`$ at distance one from a tangent point $`x`$, with $`z`$ strictly higher, is called an upper support of $`x`$. A tangent point with at least one upper support is active.

The following geometric details will be useful.

* Distinct tangent points in order have horizontal gap $`d\ge1`$ and height difference at most $`(d-1)/\sqrt3`$. For the same wall vertex separation requires opposite tips. For consecutive wall vertices the offsets must be nondecreasing, since a decrease by $`s\in(0,1]`$ would give squared distance at most $`(1-s)^2+s^2/3<1`$ by the slope bound for $`g`$. This also proves the height estimate in this case. For vertices two steps apart, with offsets $`u,v`$, both excess heights above $`a`$ are bounded by $`(1/2-u+1/2+v)/\sqrt3=(d-1)/\sqrt3`$. Larger separations are immediate.
* No member of $`S`$ touches a tangent point from strictly below. Indeed let $`x=(u,h)`$ be tangent at the origin and let $`x+(c,-s)`$ be such a neighbour, with $`s>0`$, $`c\ge0`$ after reflection. Then $`h\ge a+s`$, $`1-c\le s^2`$, and separation from $`(1,0)`$ implies
```math
 0\le |x|^2-1+2(1-u)(1-c)-2hs\le s^2-2as<0 .
```
Here $`|x|=1`$. This is also the first step observation in §4 of https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/rising-paths.md. In particular an upper support is not tangent. A horizontal neighbour of a tangent point is tangent by unit periodicity.
* Each upper support belongs to at most two tangent points. Their abscissas must be in an open interval of length two. If it belongs to two, both horizontal projections from the two points toward the support have magnitude at least $`1/2`$, and the support projects strictly between them. To see this let $`w,w'`$ be the two inward horizontal lengths, so $`w+w'=d`$ and both are positive since $`d\ge1`$ and $`w,w'<1`$. If $`w<1/2`$, then
```math
 g(w)-g(w')\ge(w'-w)/\sqrt3>(d-1)/\sqrt3,
```
where $`g`$ is extended to $`[0,1]`$. Indeed the average of $`t/\sqrt{1-t^2}`$ on $`[w,w']`$ is at least its value at the midpoint by convexity. This contradicts the height estimate. The other side is identical.

## Movements

Every marked point is active. Otherwise a small vertical lift strictly opens its wall contacts and its horizontal contacts, while there are no other contacts. Any fixed small displacement opening all contacts involving the moved point carries back to the finite polygons. All other relevant pairs with that point have a positive margin in a bounded window. Its sole-blocker vertex has bounded index and the reflection tends to that wall vertex. The reflection therefore becomes available and the path-opening argument of [PROOF.md](PROOF.md) contradicts optimality. This is a special case of the finite-motion test of §3 of the rising paths note linked above.

Suppose a marked point has just one upper support, which also supports a tangent point to its right. It must have a horizontal **active** neighbour to its left. If there is no horizontal neighbour on that side, displace the marked point a small positive multiple of $`(-1,1/\sqrt3)`$. For every wall contact the first variation of squared distance is nonnegative since $`|u|\le1/2`$ and $`g(u)\ge a`$. For the upper support it is nonnegative by the projection bound. It is positive for a horizontal neighbour on the right. The square of the displacement makes all these inequalities strict. If the left neighbour exists and is inactive, lift it by a small amount first. This strictly opens all contacts involving it, after which the proposed displacement works with a sufficiently smaller multiplier. Both points now strictly clear their wall contacts and all other contacts involving them, so the same finite transfer gives a contradiction. The assertion with left and right exchanged follows by reflecting the picture.

## Counting

Give each active tangent point one unit of weight for each support shared with another tangent point and two for each support exclusive to it. Thus the total weight from each support is two. A non-tip of weight $`m`$ pays for its unique wall vertex and has $`5m/4-1\ge m/4`$ left in the following accounting, in which every weight unit has value $`5/4`$.

Take any maximal run of consecutive active tips spaced horizontally by one. A finite run of length $`L`$ can cover at most $`L+1`$ wall vertices. Its ends are marked. Indeed each outside endpoint of the corresponding wall interval must touch a marked point. Any other tangent point there would have to be the immediately adjacent tip by the separation on the unit arc. It would then be active, contrary to maximality. Write $`W`$ for the run's weight. If $`L\ge4`$ or $`W\ge L+1`$, its value $`5W/4`$ covers the entire cost. Otherwise every point has only one support, shared. At either end this support must be shared outwards, since sharing inwards would require an active horizontal neighbour outside the run by the movement test. A singleton is impossible in this case by the same test. Thus $`L=2`$ or $`3`$. Each of the two outside partners is a non-tip, since another tip outside the run has horizontal distance at least two. Each gives the run $`1/4`$ from its spare value. The transfers are affordable because a shared support has exactly two partners, so each such unit at a non-tip is used at most once. Now $`5L/4+1/2\ge L+1`$ as needed.

These rules give a local estimate with absolute end error. On a wall interval $`[0,H]`$ with integer $`H>10`$, count active tangent points of abscissa in $`[-1,H+1]`$. Their wall contacts cover all $`H+1`$ vertices. A run cut by an end of this interval can be charged $`L+1`$ on its included portion with shortfall at most one. There are at most two cut runs, including any portions of infinite runs. All required outside transfers for uncut runs come from non-tips in $`[-3,H+3]`$. All weight used comes from supports in $`[-4,H+4]`$ at height at most two. Consequently the latter contain at least $`2(H-1)/5`$ distinct upper supports.

## Return to the polygons

Fix $`H`$ and $`\epsilon>0`$. For some sufficiently small $`\eta>0`$ and all sufficiently large polygons every length-$`H`$ window has at least $`2(H-1)/5`$ points counted by $`N_D(\epsilon,\eta)`$ in a slightly enlarged window. Use a nearest vertex index to allocate each point, breaking ties once and allowing indices $`-6`$ through $`H+6`$ relative to the start. Otherwise take a sequence of failing windows with $`\eta\to0`$ and $`D\to\infty`$ and extract a marked limit. Each chosen support in that limit has height strictly above $`a`$ and distance strictly greater than one from all wall vertices. Thus it supplies a point outside $`X`$ meeting the two lower cutoffs in the sequence for large enough indices. The upper cutoffs all allow the fixed error $`\epsilon`$, and the assigned index is in the enlarged window because the limiting abscissa lies in $`[-4,H+4]`$. This contradicts failure in the chosen windows.

Summing over all starts gives $`(H+13)N_D(\epsilon,\eta)\ge 2k(H-1)/5`$. First take the lower limit in $`D`$, then decrease $`\eta`$ to zero and let $`H\to\infty`$. This proves the assertion for every fixed $`\epsilon>0`$ and hence the stated iterated limit.
