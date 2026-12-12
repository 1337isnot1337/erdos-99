> Generated reading edition · [exact source](../../../docs/reports/absolute_radial_steps.md) · source SHA-256 `679b992a4b78c6facdcea042db2ccc5ddd60e1a97c5b1df7e9ea66f1f0bdd8dc`.
> [Current theorem state](../STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

<!-- theorem-state: {"artifact_id":"ART-862B9B87A6A1","canonical":false,"claim_ids":[],"claim_statuses":{},"index":"docs/state/artifact-index.jsonl","status":"unreviewed","target":"shared"} -->
# Longer ordered paths from opposite diameter endpoints

The [radial replacement argument, Section 2](../../../research-packages/radial-diameter-competitor/README.md)
uses the length $`L=\lfloor\sqrt{D\epsilon}/64\rfloor`$. Its depth assignment
also works if we prescribe how far a label moves inwards. This makes the
difference of two steps independent of both radii. It also lets us charge a
nearby pair for just the larger displacement when checking the lower bound.

## Claim

Let $`A`$ be a finite unit-separated planar set of at least two points, with
diameter $`D`$. Choose a centre $`o`$ and $`0<\rho\le1/2`$ such that every radius
is at most $`(1-\rho)D`$. Fix $`0<\epsilon\le1/2`$. Order the labels by decreasing
$`\lfloor 32D|p-o|\rfloor`$, with arbitrary ties, and direct each pair at
distance at most $`1+\epsilon`$ forwards. Write
```math
T_k=k(k+1)/2,\qquad K=13/(10\rho).
```

For **any integer $`L\ge1`$ with $`KT_L\le D\epsilon`$**, call an endpoint short
if it starts no directed path of $`L`$ edges. If the short endpoints meet
every diameter pair, there is a unit-separated replacement of all labels
of diameter strictly less than $`D`$.

Consequently, for **every global minimizer** some diameter pair starts two
such paths, one at each end. Every vertex of the first path is farther
than $`1+\epsilon`$ from every vertex of the second. One can choose the tie
order so each path visits at least $`\lceil(L+1)/3\rceil`$ different bins.

With the original radius cap $`9D/10`$ the budget becomes $`13T_L\le D\epsilon`$.
At $`D\epsilon=4096`$ the guarantee thus rises from one edge to 24.
At a centre of a smallest enclosing disk we can always take $`\rho=2/5`$,
which gives $`(13/4)T_L\le D\epsilon`$ and 49 edges at the same scale.

Indeed, the centre lies in the convex hull of the points on the bounding
circle. Otherwise a small move towards their convex hull decreases all
active radii while the finitely many others have slack. If there is an
antipodal pair, the radius is $`D/2`$. Otherwise a triangle of active points
contains the centre, by triangulating their hull. Its three central angles
are at most $`180`$ degrees and some angle is at least $`120`$ degrees. The
corresponding chord gives a radius at most $`D/\sqrt3<3D/5`$.

## Replacement

Take any nonempty collection of short endpoints. Give each label reachable
from these starts depth one plus the greatest path length to it from any
start. Give every other label depth zero. The order is acyclic and the
depths are at most $`L`$. Every directed edge incident to a positive depth
has strictly increasing depths, since we can append it whenever its tail
is reachable.

At depth $`k`$ move towards $`o`$ by $`t_k=KT_k/D\le\epsilon`$. In particular
a label at depth zero stays fixed. Every starting radius is at least
$`\rho D`$, by the upper bound on its diameter partner's radius. Every
moved radius before the change is therefore at least
```math
\rho D-\tfrac32(L-1)\ \ge\ \frac{21D}{20K}\ \ge\ \frac{21}{10}.
```
Indeed $`D\ge KL(L+1)`$ and $`L(L+1)-6(L-1)=(L-2)(L-3)\ge0`$ for integer
$`L`$. Thus the steps never reach the centre.

**Near pairs.** Take a directed edge incident to a move, with depths
$`i<j`$, radii $`r,s`$, steps $`u=t_i,v=t_j`$ and length $`l`$. Both radii are
positive since even a fixed neighbour has radius at least $`21/10-3/2`$.
Put $`d=T_j-T_i`$ and $`P=(1-u/r)(1-v/s)`$. We have
```math
4(d^2-T_i-T_j)=((j-i)^2-1)((i+j+1)^2-1)\ge0.
```
For unit rays $`e,f`$, the identity $`l^2=(r-s)^2+rs|e-f|^2`$ gives the
exact new square
```math
(l')^2=P l^2+(1-P)(r-s)^2+2(r-s)(v-u)+(v-u)^2.
```
The ordering gives $`r-s\ge-1/(32D)`$, even with reversed radii inside a bin.
Each nonzero step has the moved radius bound. Hence
$`1-P\le u/r+v/s\le20K^2(T_i+T_j)/(21D^2)`$. Using $`l\ge1`$ we obtain
```math
(l')^2-1\ \ge\ \frac K{D^2}\left(\frac{K d^2}{21}-\frac d{16}\right)>0,
```
because $`d\ge1`$ and $`K\ge13/5`$.

**Remaining lower bounds.** A length greater than two loses at most
$`2\epsilon\le1`$. For $`1+\epsilon<l\le2`$, one move costs at most $`\epsilon`$.
When both points move, their unit rays $`e,f`$ satisfy
$`|e-f|^2=(l^2-(r-s)^2)/(rs)\le4/(21/10)^2<1`$.
For steps $`0\le u\le v`$ the relative displacement has length
$`|u(e-f)-(v-u)f|\le v\le\epsilon`$. This covers all originally inactive
lower pairs, including those incident to contact isolates.

**Upper bounds.** Translate the origin to $`o`$. Write a pair after moving
as $`a x,b y`$ with $`0<a\le b\le1`$, assigning factor one to fixed labels.
If either point moves, $`a<1`$ and
```math
|a x-b y|\le aD+(b-a)(1-\rho)D<D.
```
All other pairs are unchanged. So taking all short endpoints when they
cover the diameter pairs proves the claim. Separation preserves cardinality.
If an attained minimum distance of exactly one is required, divide by the
new minimum distance, which is at least one.

For a triangle-free global minimizer selected first to minimize contact
count and then to minimize diameter-pair count among those, **every**
diameter endpoint starts a length-$`L`$ path. A single short start would
remove a diameter pair with no new contact or diameter pair. If diameter
stays $`D`$, the result is still triangle-free and improves the selected
counts lexicographically.

## How far the paths separate and how many bins they visit

Take length-$`L`$ prefixes from opposite ends of the same diameter. Their
mutual distance is at least $`D-2(1+\epsilon)L>1+\epsilon`$, since
$`D\ge(13/5)L(L+1)>(3/2)(2L+1)`$. Every vertex on either prefix has radius
at least $`\rho D-3L/2\ge(13/10)L(L+1)-3L/2\ge11/10`$.

In each bin whose largest radius $`R`$ is at least one, project its points
radially to that circle. Each moves at most $`1/(32D)\le1/32`$. Every
projected chord is at least $`15/16`$ and every edge projects to a chord at
most $`25/16`$. If a vertex has three neighbours in the bin, two lie on
the same semicircle starting at it. Along that semicircle the two successive
chords are at least $`c=15/16`$. Each subtends at least
$`2\arcsin(c/(2R))`$, so the chord to the farther neighbour has length at
least $`2c\sqrt{1-c^2/(4R^2)}\ge c\sqrt3>25/16`$, a contradiction.

Thus the within-bin graph has degree at most two and can be greedily
coloured with three colours. Order ties by colour and then arbitrarily,
leaving lower bins arbitrary. A directed path visits each bin in one
contiguous block and colours strictly increase within that block. This
proves the bin count.

## Scope and exact checks

The directions are prescribed by a single radial order. The separation
argument concerns a pair of opposite starts. Paths from different diameter
pairs can still overlap, and a near edge need not be a unit contact. A
remaining question for C-II is whether simultaneous starts in the selected
triangle-free source force more distinct labels than can fit in the
available annuli. The first obstacle is to bound how many starts can reach
the same vertex. Level I and C-II remain open.

Run `python3 -I -B research/verify_radial_steps.py`. The [checker](../../../research/verify_radial_steps.py)
uses exact integers and rationals. The triangular and radial identities
are checked by interpolation at one more node per variable than their
respective degree bounds $`(4,4)`$ and $`(3,3,2,2,1)`$ after clearing
denominators. The four margin tables use degrees at most two in $`L`$
and at most $`(1,2)`$ in $`(K,d)`$, translated onto nonnegative variables.
It rejects 30 coefficient alterations and checks 112 pair instances in
four orders on an eight-label example with an unchanged central contact
and $`KT_L=D\epsilon`$. The geometric argument supplies the quantifiers.
Run `python3 -I -B research/test_radial_steps.py` to challenge the checker
with 40 changes to its formulas and guards.

Unreviewed, AI-assisted extension of the original radial note on
`e5ca7c87d9d48bb0ccc9a7ff820f5ce2fefc6902`, state
`2026-10-15.publication.2`, priority `public-frontier.3`.
The depth construction and simultaneous choice of starts are due to
that note. [PR 183](https://github.com/1337isnot1337/erdos-99/pull/183)
concerns its earlier budget. This proof and checker make no changes to
its formalization or the canonical state.
