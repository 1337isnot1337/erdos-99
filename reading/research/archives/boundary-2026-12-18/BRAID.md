> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/BRAID.md) · source SHA-256 `925180067f55775387a792ec525587dfafeeb5738fbc09dcfe08a5ab0c63e003`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Directed paths from the wall in two directions

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

We use unscaled distances and $`a=\sqrt3/2`$. The results concern complete saturation with weak gains prohibited, as in [SATURATION.md](SATURATION.md). There is no hypothesis that upper rows are complete or have any fixed orientation. The steps below need not be contacts.

## 1. A planar graph for each unit translation

For a packing $`A`$ in the plane and a unit vector $`v`$ draw all the arrows
```math
 p\longrightarrow q\quad(p,q\in A),\qquad |q-p-v|<1. \tag{1}
```
Write $`d=q-p`$. Thus $`1\le |d|<2`$ and $`2d\cdot v>|d|^2`$. In particular, there are no loops or reversed pairs of arrows. The same rule for two different packings puts edges at distance strictly below one between sites of one packing and sites of the other.

If $`A`$ is completely saturated in the plane, (1) admits a permutation $`T_v`$ of $`A`$ with $`p\to T_vp`$ for every $`p`$. Indeed for each finite $`F\subset A`$ the trial set $`F+v`$ requires at least $`|F|`$ old sites at distance strictly less than one from it, or one could gain. Apply also the test with $`-v`$. These are the two Hall conditions between the source and target copies. All neighbour lists are finite by separation. Finite Hall and diagonal extraction first give injections in each direction, then the injection proof of Cantor–Bernstein selects a bijection using just their edges. Namely, use the forward injection on the forward alternating orbits starting at sources missed by the backward injection, and the inverse of the backward injection elsewhere. The argument applies as well in a half-plane for translations parallel to its boundary.

For any two completely saturated packings in the same domain there is also a bijection at distances strictly below one, by the two trial tests. In particular this applies to a completely saturated plane packing and any unit triangular lattice. The lattice is completely saturated by Oler's inequality on a large lattice parallelogram containing a proposed gain, since the lattice attains the bound there. Any shared point must be fixed by the bijection.

**Planarity.** In the straight drawing of (1), even before selecting a permutation, no two arrows cross. The following criterion also deals with arrows belonging to distinct lists. Suppose $`p\to p+d`$ and $`r\to r+b`$ have four different endpoints. If $`0,d,b`$ are contained in a closed unit disk with $`d,b`$ strictly inside, they cannot cross.

Indeed write an interior intersection as $`p+td=r+ub`$ with $`0<t,u<1`$. If $`t\ge u`$, the vector
```math
 C=p+d-r=(1-t)d+u b
```
is a convex combination of $`0,d,b`$ with positive coefficients at $`d,b`$. Its distances to $`0,d,b`$ are all at least one by separation of the four sites. But if the centre of the disk is $`z`$, the mean squared distance of those three vectors to $`C`$, with the stated weights, is their mean squared distance to $`z`$ minus $`|C-z|^2`$, strictly less than one. For $`u\ge t`$ interchange the arrows. This proves the criterion. Take $`z=v`$ for (1). Endpoints in the interiors of edges are excluded by edge lengths less than two. Overlapping edges cannot have different endpoints along the same ray, for the same reason.

## 2. Two ordered families

Let $`v_+=(1/2,a)`$ and $`v_-=(-1/2,a)`$. Every arrow of either list rises strictly, by (1) and its open angle of less than $`\pi/3`$ from the corresponding direction. Write $`d,b`$ for a plus and a minus step respectively. The following facts hold without choosing permutations.

* If the steps have a common start and are different, $`d_x>b_x`$, and the plus arrow is strictly to the right of the minus arrow just above the start. At a common end the plus arrow is strictly to the left just below the end.
* At a crossing of two arrows, the plus arrow can only pass from left to right as height increases.

For the angular assertions consider the case $`\arg d\ge\arg b`$ with angles in $`(0,\pi)`$. Both vectors belong to a single one of the two open disks centred at $`v_\pm`$. Indeed if $`\arg b\le\pi/2`$ it is at least as close in direction to $`v_+`$ as to $`v_-`$. If $`\arg b>\pi/2`$ then $`d`$ is closer in direction to $`v_-`$. This rules out a crossing by the criterion. In the common endpoint cases we use an additional observation.

If $`d_x\le b_x`$ then $`-1/2<d_x\le b_x<1/2`$. Both heights are at least $`a`$ by the unit lower bound. With $`g(s)=\sqrt{1-s^2}`$ they are strictly below $`a+g(1/2-d_x)`$ and $`a+g(1/2+b_x)`$, respectively. As $`b_x-d_x`$ is at most each of the two arguments of $`g`$, this gives $`|b-d|<1`$. This proves the horizontal assertion for distinct endpoints.

For the angular comparison at a shared endpoint suppose
$`\pi/3<\beta=\arg b\le\alpha=\arg d<2\pi/3`$. The lengths range in $`[1,D)`$ and $`[1,B)`$ where
$`D=2\cos(\alpha-\pi/3)`$, $`B=2\cos(2\pi/3-\beta)`$. At lengths $`(1,1)`$ the distance of the vectors is strictly below one. At $`(D,1)`$ and $`(1,B)`$ it is at most one since both $`D,B`$ are at most $`2\cos(\alpha-\beta)`$. At $`(D,B)`$, identifying the plane with the complex numbers, the difference is
```math
 1+e^{i(2\alpha-\pi/3)}-e^{i(2\beta-2\pi/3)}
 =1+2i e^{i(\alpha+\beta-\pi/2)}\sin(\alpha-\beta+\pi/6).
```
The argument $`t=\alpha-\beta+\pi/6`$ satisfies $`t\le \alpha+\beta-\pi/2\le\pi-t`$. Hence this last difference has modulus at most one. By convexity with positive weight at $`(1,1)`$ the actual distance is strictly below one, impossible. This proves the common endpoint assertions, by applying the same test to the vectors of two incoming edges as to two outgoing ones.

## 3. Paths from an exact wall

Use the completely saturated full-plane extension of a typical boundary limit $`S`$ with $`W_i=(i,0)`$, complete triangular lattice below and non-wall sites of $`S`$ at height at least $`a`$. Choose **any** two permutations as in §1 for $`v_+,v_-`$. All arrows from sites strictly below the wall are forced, since the targets $`p+v_\pm`$ are present. Thus the restrictions are bijections from $`S`$ onto $`S\setminus W`$.

Almost surely every plus or minus path in either permutation runs through the full range of heights. This assertion is simultaneous for all choices of the permutations. To see it for arbitrary directed rays of a single sign, a ray converging in height has summable vertical changes. For a plus step,
```math
 1-2a d_y\le d_x\le 1+2a d_y
```
by $`d_x+2ad_y>|d|^2\ge1`$ and $`(d_x-1/2)^2<1/4+2ad_y-d_y^2`$. Use reflection for a minus step. Thus a ray of bounded total vertical change approaches $`(c\pm n,h)`$ with integer steps and a fixed limiting height. Almost surely integer translates of the entire sample recur arbitrarily close to itself in each horizontal direction, by stationarity and recurrence on a countable base of neighbourhoods. Translate the purported ray back along such a returning sequence. This forces every point of the full row $`(c+\mathbb Z,h)`$ to be present in the original sample. The distinct sites of the ray then violate separation. The same proof applies to backward rays.

Consequently the sites above and on the wall are covered **exactly once** by the ascending plus paths starting at $`W_i`$, and likewise by the minus paths. They are graphs of continuous piecewise linear functions of height. Within a family the paths are disjoint and in the order of their starting indices. For a plus path of index $`i`$ and a minus path of index $`j`$ the set of heights where they agree is an interval, possibly a single point, unbounded or empty. The assertions in §2 on departures, arrivals and crossings show that the plus path can pass the minus path only to the right, and there are only finitely many steps of either path below any finite positive height.

In particular a site $`p=(x,y)`$ of $`S\setminus W`$ acquires two integer indices $`i\le j`$. If $`i=j`$ both paths have coincided from the start. Along a plus path the minus index is nondecreasing and along a minus path the plus index is nonincreasing. Equality between successive vertices means that step is used by both permutations. If the two step counts to $`p`$ are $`m,n`$, then
```math
 x-y/\sqrt3<j,\quad i<x+y/\sqrt3,\qquad
 |x-i-m|\le2ay,\quad |x-j+n|\le2ay .
```
Here the first pair follows from the open angular bounds on every step and the second pair from summation.

For any cut meeting only finitely many paths from a finite family of wall vertices, counting its crossings now gives a deterministic path constraint. For example, at a positive height $`h`$ the plus paths from $`i\in[I,J]`$ each use a different arrow crossing the cut (assign a vertex at the cut to the lower side). Its lower endpoint $`(x,y)`$ satisfies $`h-2<y\le h`$, $`x>I-h/\sqrt3`$, and its upper endpoint is above $`h`$. The reflected statement holds for the minus family. The permutation on sites $`T_+T_-^{-1}`$ moves each point weakly to the right and fixes precisely the ends of shared arrows, by §2. Likewise $`T_-^{-1}T_+`$ moves each point weakly to the right and fixes the starts of shared arrows. These facts hold also away from the wall on the extended plane.

They allow both crossings away from sites and whole common edges. In particular the indices have not been proved to identify a triangular lattice.
