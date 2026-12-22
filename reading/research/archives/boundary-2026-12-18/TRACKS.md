> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/TRACKS.md) · source SHA-256 `bcfdd558743c4079b84ecfdb8b560956d2934d6cda7642b60d175ab0014f2346`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Propagation of a contact direction and exact agreement at large heights

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

The lattice approximation in [RAYS.md](RAYS.md) concerns most sites in a high box. Here a local condition on contact edges strengthens that result to eventual **exact** agreement. We do not know the condition for general optimizers.

## 1. Statement

Use the typical flat limit $`S`$ in the upper half-plane of [SATURATION.md](SATURATION.md). The wall is at height zero. Let $`\mathcal L`$ be the lattice at infinity with orientation $`\theta\in[0,\pi/3)`$ modulo $`\pi/3`$. A contact is a segment of length one between sites. Pick a subgraph $`G`$ of the contact graph having edges at arbitrarily large heights. For example the graph on the pinned sites of [FIELD.md](FIELD.md) has this property.

A side of an edge is **covered** if on that side the edge belongs to a unit triangle or a unit rhombus in $`G`$, with both diagonals of a rhombus strictly larger than one. Only the perimeter edges of the tile are required. All four rhombus angles are strictly between $`\pi/3`$ and $`2\pi/3`$. These tiles have no additional sites inside them. Indeed the triangle is too small and the perpendicular width of the rhombus is at most one, so any interior point is within vertical distance $`1/2`$ of a nearer horizontal side in a frame with one pair of sides horizontal. Its projection along that side can be outside the segment by at most $`1/2`$, and the nearer endpoint is at distance less than one. Contacts cannot cross by separation. At either endpoint the two incident sides of a covering tile have angle strictly less than $`2\pi/3`$, so there can be no other contact between them.

**Theorem.** Almost surely, for every such $`G`$, if both sides of every edge with midpoint height above some finite $`H`$ are covered, then
```math
 S\cap\{y>H'\}=\mathcal L\cap\{y>H'\}
```
for some finite $`H'`$. If $`\theta\ne0`$, one can take $`H'=H+6`$ for $`H\ge0`$. In the case $`\theta=0`$ the high part already consists of full horizontal rows, with spacing $`a=\sqrt3/2`$ between sufficiently high consecutive rows.

No bound on stress, rate of convergence to $`\mathcal L`$, or uniformity of the law of the limiting orientation is assumed. The hypothesis allows arbitrary sites and contact faces at bounded heights. For the induced contact graph on a set, a bounded simple face of three or four sides is always a covering tile. Indeed an equilateral simple quadrilateral is a rhombus, and a diagonal of length one would split it.

## 2. Direction at an extreme of an ascending triple

We use two simultaneous almost sure facts.

* There is no infinite sequence of consecutive strictly ascending contacts with bounded height. The proof in §4 of the field note uses only recurrence. In such a path, horizontal increments would eventually have one sign, with magnitudes differing summably from one. The right or left tail would approach a full horizontal row on translating back by large integers. Recurrence gives that row in the sample, impossible by separation from the original path.
* For each fixed angular tolerance $`\epsilon>0`$, columns $`[i,i+1]`$ in which all contacts with midpoints in the column above height $`N`$ have orientations within $`\epsilon`$ of $`\theta`$ occur arbitrarily far both left and right, for some finite $`N`$. Indeed every contact is a Delaunay edge by the empty diameter disk. In each fixed column the result at large height follows from (1) of the rays note with zero slope and enlarged fixed width, since on a triangle with $`e_U+|\theta_U|`$ small its edge directions approach the limiting class. The column events are stationary, and as $`N\to\infty`$ their conditional probabilities given invariant events tend to one. Apply the two-sided ergodic theorem. We can use all positive rational tolerances and integer $`N`$ at once.

Take an edge with midpoint height above $`H`$ and undirected angle in
```math
 [0,\pi/3]\ \cup\ [2\pi/3,\pi]
```
to the positive horizontal, interpreting $`\pi`$ as zero. Write it with directed vector either $`A`$ of angle $`t`$ or $`C`$ of angle $`t+2\pi/3`$, for $`0\le t\le\pi/3`$. Put $`B=A+C`$, of angle $`t+\pi/3`$. At an $`A`$ edge use the tile on its left. At a $`C`$ edge use the tile on its right.

For a rhombus go to the parallel opposite edge, keeping the direction. Its midpoint step has angle in $`(t+\pi/3,t+2\pi/3)`$ from $`A`$ edges and $`(t,t+\pi/3)`$ from $`C`$ edges, in absolute coordinates. This is strictly ascending. For a triangle go from $`p,p+A`$ to $`p+A,p+B`$ or from $`p,p+C`$ to $`p+C,p+B`$. This switches $`A,C`$ and the midpoint step is $`B/2`$, of height at least $`a/2`$. Thus the continuation never stops. The midpoints reach unbounded height. Otherwise only finitely many triangle steps could occur, after which the tails of the directed edges themselves would follow an infinite path of strictly ascending unit steps of bounded height.

Consequently $`t=\theta`$ modulo $`\pi/3`$. For if the common class were different, choose a smaller rational tolerance than this angular distance. Above the associated $`N`$ no midpoint can visit any of the good columns. Consecutive horizontal displacements have magnitude at most one so the tail is confined between two such columns. The fixed-column convergence there is impossible. This reasoning works simultaneously for every starting edge and path. In particular an edge in one of the two extreme ranges with the wrong class must lead in finitely many rising steps to an uncovered side, even without the global coverage assumption.

## 3. The middle direction for a tilted lattice

Assume $`0<\theta<\pi/3`$. Consider a remaining wrong edge of angle $`\beta\in(\pi/3,2\pi/3)`$ at midpoint height above $`H+1`$. Either adjacent triangle would have an edge with extreme direction and the same wrong class above $`H`$, impossible. Both sides therefore have rhombi. In the right rhombus, the step to the parallel edge has angle
```math
 \gamma\in(\beta-2\pi/3,\beta-\pi/3)\subset(-\pi/3,\pi/3).
```
By §2 it is $`\theta`$ or $`\theta-\pi/3`$. The left rhombus has the same choices after negation of its step. For $`\beta>\theta+\pi/3`$ only $`\theta`$ is possible, and for $`\beta<\theta+\pi/3`$ only $`\theta-\pi/3`$ is possible. Thus one of the two sides ascends by a fixed positive step in height, the first case to the right and the second to the left. Repeat. The same good-column argument rules out this sequence. So every contact of $`G`$ above midpoint height $`H+1`$ has the prescribed orientation class.

For an edge above $`H+2`$ both its tiles are triangles, since a rhombus with all directions in the same class would have a unit diagonal. Start with one such triangle high above $`H+6`$. The triangular tiling extending it propagates across every edge above $`H+2`$. In fact one can join interior points of any two faces of the ideal tiling meeting $`y>H+5`$ by a polygonal path in that open half-plane avoiding vertices and crossing edges transversely. Every crossed edge has midpoint above $`H+2`$. Induction gives all these triangles in $`G`$. They exclude additional sites. This yields an exact triangular lattice at large heights, necessarily $`\mathcal L`$ by §4 of [TAIL.md](TAIL.md).


## 4. A consequence of all the artificial extensions

Here is a deterministic fact on the event of complete saturation after **every** finite extension by horizontal rows underneath, from the saturation note. There are no two full horizontal rows of step one with spacing greater than $`a`$ and no intervening sites. The rows may be far from the wall and need have no relation to the other sites on either side.

We use a slightly more general observation. Suppose arbitrarily long horizontal intervals allow all sites up to a fixed bounded height to be replaced at a loss of $`o(L)`$ on intervals of length $`L`$, with the part in those intervals lifted clear of the wall line by a fixed $`\eta>0`$. The replacement stays in the half-plane above that line, agrees with the rest of the packing outside the intervals and above the bounded height and has unit separation. It is enough that the original wall itself occurs as a row of step one on this new bottom line $`y=\eta`$ over the interval except for bounded end margins, with all other sites higher by at least $`a`$. The horizontal phase of that row can be arbitrary.

Indeed choose $`m`$ fixed and large depending on $`\eta`$. In the extension by $`m`$ rows to the domain $`y\ge-ma`$, replace those artificial rows on the interval by the $`m`$ triangular rows under the new wall, the lowest at $`-ma+\eta`$. At either end delete a bounded margin from the artificial rows so the new ones are more than two horizontally from the old sites of the end region, including unreplaced artificial sites. The loss on these rows is $`O(m)`$ per interval. Unchanged sites on the sides still clear the unchanged artificial sites. If needed remove one more bounded-width end region of old artificial sites to avoid the changed original sites. The new artificial rows have upper clearance by the copied wall phase and the $`2a`$ separation from other higher sites.

On the lowest row there is now a uniform downward allowance. Use the five-triangle construction of [TRANSFER.md](TRANSFER.md), following §2.1 of https://arxiv.org/abs/math/0303366. We recall precisely what is needed. In a triangular half-plane with a horizontal base, for any sufficiently small $`d>0`$ it makes one additional point by a change in a bounded box, leaving all points at least $`-d`$ above the old base level. The construction uses successive nested finite sets with parameters $`t=d^2/10`$, $`f=t^2/10`$ and $`\lceil 2/f\rceil`$ steps. Only the insertions on the triangular side of the construction are used, without the compensating loss on the other side in the transfer note. Choose $`d<\eta`$, then $`m`$ large enough to contain the box with at least ten units to spare vertically. This provides at least $`c(\eta)L-O(1)`$ extra points in disjoint separated boxes, contradicting complete saturation for this fixed $`m`$. The lengths required could be very large.

In the two-row situation with spacing $`s>a`$, choose $`0<\eta<s-a`$ and translate **all** sites up to and including the lower of the two rows up by $`\eta`$ and horizontally by a common shift of magnitude at most $`1/2`$ so the two rows interlace. Make this change in a long interval, deleting fixed-width strips at the ends in the translated layers. Distances across the seam between the two rows are at least one from the gap $`s-\eta>a`$ and the interlacing. Any other pair across that seam is vertically separated by at least $`s-\eta+a`$. This uses the fact that any site off a full row is at least $`a`$ above or below it. All losses are bounded independently of interval length. This proves the assertion.

## 5. The horizontal case

For $`\theta=0`$, at any vertex of $`G`$ of height above $`H+1`$ having an incident edge, the incident contact directions are among
```math
 \{0,\pi\}\ \cup\ [\pi/3,2\pi/3]\ \cup\ [4\pi/3,5\pi/3]
```
by §2. Every consecutive angular gap is strictly below $`2\pi/3`$ by coverage on both sides. Hence **both** horizontal neighbours belong to $`G`$. Otherwise the arc of length $`2\pi/3`$ centred on the missing horizontal direction would have empty interior. Repeating proves a full row through that vertex.

There are such rows at arbitrarily large heights. Also each such row has a further row above at distance at most one, by the covering tile above any of its edges and the argument at the higher vertex. Each new row is at least $`a`$ higher. Hence no intervening sites are possible and by §4 the spacing must equal $`a`$ each time. Separation forces the alternating horizontal shifts by $`1/2`$ modulo one. This proves exact agreement, in fact with no exceptional spacing. The statements in §1 apply with $`H'=H+6`$ also in this case if a high edge can be reached from below with no gap exceeding that bound, as happens for the pinned graph by its ascending paths.

## 6. Limit of the argument

An arbitrary contact edge in $`G`$ need not have a covering tile on either side. Unit-sided faces with at least five sides can have area arbitrarily close to that of their limiting lattice patch. The propagation proof does not count these by a fixed positive amount of defect per face. An exact lattice tail would still leave a possible finite-width transition. For example the obstruction of [CROSS.md](CROSS.md) excludes certain such transitions only up to the specified cut level.
