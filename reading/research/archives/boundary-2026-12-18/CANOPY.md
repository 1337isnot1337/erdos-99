> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/CANOPY.md) · source SHA-256 `4463878d6563d5d2706b3e51470000f4428518fdbe10375b218d2ba080f84078`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A variable-height cut by exact lattice rays

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

We combine the stationary quadratic form argument of [PRESSURE.md](PRESSURE.md) with exact rays. A bounded reaction system need not have been chosen as part of the stationary sample.

## 1. Exclusion

Take the typical law of [FAN.md](FAN.md) on the event that the lattice at infinity $`\mathcal L`$ has no positive integer horizontal period. Use the highest full horizontal unit row as wall and take only the packing at or above this wall. Almost surely the following two conditions cannot hold together.

* There is a nonnegative equilibrium off the wall, with positive finite total wall reaction and the uniform bound on flux over straight cuts from §1 of the fan note.
* In two distinct upward unit directions of $`\mathcal L`$ there is a semi-infinite ray of sites of the packing equal, from its start onwards, to sites of $`\mathcal L`$ at successive unit spacings.

This is stronger than requiring an exact lattice above a horizontal level. We do not assume any rate of recurrence of the two types of rays, or a bound on the distance between their starts.

## 2. Choosing forces

Use coordinates relative to the highest row. The law is still stationary under unit horizontal shifts. Neither the row height nor its phase modulo one changes under this action. Suppose the two conditions hold with positive probability. We make a jointly stationary family as follows.

By countability there is a positive-probability event with a positive vertical reaction at the origin, after translating by some integer. Normalize the reaction there to at least one and bound the total and straight-cut constant by some integer $`C`$, increasing $`C`$ until the event has positive probability. For the purpose of this proof it suffices to choose forces with this bottom normalization, total vertical reaction at most $`C`$, individual weights at most $`C`$, and
```math
 \sum_{e:\ 0\le y_p,y_q\le N}\lambda_e (y_p-y_q)^2\le C N\quad(N=1,2,\ldots).
```
These bounds follow by testing the cuts and integrating as in the pressure note. They are closed constraints on a product of compact intervals for the weights. The vector equilibrium equations at free vertices are finite sums, and the displayed inequality and the total bound are countable systems on finite sublists. Enumerate the edges measurably in bounded windows. Feasibility is measurable by compactness and checking the finite systems. In particular for every finite number of coordinates the projected feasible set is compact. One may fix successively the smallest possible value at each coordinate, measurably by feasibility with an additional rational upper bound. Thus select a system for the origin whenever possible and otherwise zero. Require the event of the two ray types, which is measurable by finite tests and countable unions over starts. Reroot this rule at every integer and translate the resulting forces back.

The family $`\lambda^{(j)}`$ is stationary and almost surely its sum is finite on each edge. For nonhorizontal edges assign the squared-projection sum above to cells by midpoint abscissa, take expectations and exchange the cell and root sums. For any fixed $`N`$ the mean sum at a cell over all roots is at most $`CN`$. At a free horizontal edge an infinite sum would force the opposite horizontal edge with infinite sum at both ends, by horizontal equilibrium of finite partial sums and the finiteness at all other directions. This would give a higher full row. This justifies the finiteness assertion simultaneously on the entire graph. We can condition on the invariant positive-probability event that some selected system is nonzero and both types of rays occur.

## 3. The graph below the rays

Choose two occurring directions of slopes $`s_-<s_+`$. On invariant parts exhausting the event we may use a common integer level $`H>3`$ such that both types of rays start below $`H`$. Take all such rays starting above height two if needed, increasing $`H`$ to pass the initial portions. The union of their sites is a stationary upper anchor set. Each ray of either family goes along a line $`x=A+s_\pm y`$. The two sets of possible intercepts are locally finite and have positive density in each direction of the abscissa, almost surely on these events. Indeed count their distinct values at a common height, using separation and the fixed slopes, and integer translation. The conditional mean count per unit can vanish only on an invariant event with no such rays anywhere. The two-sided ergodic theorem applies. In particular in any interval $`[uR,vR]`$ for fixed real $`u<v`$ there are intercepts of each type for every sufficiently large $`R`$.

Retain all wall sites, and all other non-anchor sites reachable from the wall along contact paths without meeting an upper anchor. Retain all contact edges incident to these free sites, treating any external endpoint as an anchor. Each vertical strip of bounded horizontal extent contains just finitely many retained free sites. To see this, a path from below reaching a site at $`(x,y)`$ above $`H`$ takes a last crossing of height $`H`$ at an abscissa $`z`$. It cannot cross any of the selected rays between there and $`(x,y)`$. Every ray consists of unit contacts, which cannot cross any other contact, and the path avoids the sites of the rays. Thus $`z-s_\pm H`$ and $`x-s_\pm y`$ lie in the same gap of the corresponding intercept set. For bounded $`x`$ and $`y\to\infty`$ that gap has length $`o(y)`$, by positive density and the two-sided counting asymptotic, including when a slope is zero. It follows that
```math
 z=x-s_\pm(y-H)+o(y)
```
for both distinct slopes, which is impossible. Every retained edge is within one of a retained free site.

There is a positive path in the summed system from the wall to an upper anchor. An ascending path of positive edges starts at a loaded site and continues to arbitrarily large heights by vertical equilibrium and absence of a bounded-height ascending ray. If it avoids upper anchors, the two gap relations just used hold for the whole part of the path above its first crossing of height $`H`$, with the **same** bounded intervals for $`x-s_\pm y`$ throughout. This also is impossible. Drop all zero edges and restrict to connected components with anchors. The resulting graph has positive summed weights, with equilibrium at every free site.

## 4. The strip argument with variable height

The proof in §§3–5 of the pressure note remains valid on this graph. We spell out the changes needed since the number of edges crossing a vertical line need not have finite expectation.

At each integer cut the crossing set is finite. There is a stationary subcollection of cuts of positive density with sizes bounded by a common finite number, on invariant parts exhausting the event. This follows by increasing the bound on the count on a unit strip with a two-unit buffer. Hence there are arbitrarily distant pairs of cuts with a bounded number of crossing endpoints on either side of the origin.

In §3 of the pressure note the spaces $`Z_i\subset\ell^2(\mathbb Z)`$ are nested as $`i`$ increases, because the part between two cuts is finite. Their dimensions are finite and stationary, hence equal almost surely, using any bounded strictly increasing function of the dimensions. So the spaces are equal and shift invariant in law. On invariant events with a bound on their common dimension, the diagonal of the orthogonal projection has equal expectations and finite total, hence vanishes. This proves existence of the finite signed extensions at all cuts exactly as there.

The field $`F`$, vector $`v`$ and phase coordinate $`t`$ with $`t`$ transcendental over $`F`$ are supplied by the proof in §7 of the pressure note. Bottom coordinates are in $`F^2`$ and every upper anchor lies in $`tv+F^2`$. The field of all vertex coordinates over $`F(t)`$ has finite transcendence degree. Indeed exhaust the graph by the finite intervals between pairs of bounded cuts just obtained. All free coordinates inside each interval are algebraic over $`F(t)`$ and the outside neighbours by the twice-differentiated equilibrium proof there. The number of those neighbours is bounded independently of the interval. Thus the transcendence degree of the increasing union is bounded.

The monotone quadratic forms on the space of derivatives and their inverses in §5 of that note now apply with no change. At every cut the sum is finite. The signed extensions make the forms independent of the choices of second derivatives. The difference between any two is the sum of the positive-weight squares of the relative velocities on the edges assigned between the cuts. Some difference is positive definite, by the anchor path and the restriction to components touching anchors. The inertia is stationary and monotone, so constant and nonsingular. Evaluating the inverse at the nonzero covector $`Dt`$ gives a stationary nonincreasing sequence with a strict decrease somewhere, impossible. This proves the exclusion.
