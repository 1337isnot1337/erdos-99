> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/THIN.md) · source SHA-256 `ffb43a09b3dcd9ea2cde6107c2deffc16649735b6a8357bc46462f4e4f33f30a`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Exclusion of forces supported in a strip of bounded width

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This note uses [BEAM.md](BEAM.md). This result uses only approximation to the tilted lattice at infinity as in the tail and phase strip notes. No power-law rate, confinement of the packing to a crystal above a fixed height, summability of a family of loadings or bound on force ratios is assumed.

## 1. Theorem

In a typical flat limit of the strictly filled minimizing polygons let $`\mathcal L`$ be the unit triangular lattice at infinity. Suppose it has **no positive integer horizontal period**. Almost surely, for none of the three upward unit lattice directions $`d`$ is there a nonzero nonnegative compressive equilibrium with positive reaction at the wall as in §1 of the beam note, supported in a strip of bounded width parallel to $`d`$.

In particular, take an equilibrium as in [FAN.md](FAN.md) which loads only finitely many wall sites. Its limiting distribution (2) there must have **at least two** distinct directions with positive weights. For this consequence use the highest full horizontal unit row as the wall if necessary, with the finite-support hypothesis at that row.

## 2. From one to three disjoint strips

The event of a loading supported in a specified strip is measurable. Here and below one can take its transverse interval with rational endpoints and enlarge it by a fixed amount as needed. To check existence, enumerate the sites by bounded windows with a fixed order in each window. Normalize the total upward wall reaction to one. There are finitely many bottom sites in the strip. For each positive integer $`C`$ impose also a weight bound $`C`$ on every edge. All equations and inequalities are closed in these edge variables for the given sample, and finite feasibility tests are measurable, for instance by rational approximation with arbitrarily small tolerance in the compact box. Finite feasibility implies simultaneous feasibility by compactness of the product. Take a countable union over $`C`$ since the beam note gives bounded weights for every such sample.

Fix an invariant choice of the unit direction $`d`$ by ordering the three directions by angle. On the event in the theorem none is horizontal. If existence in some strip has positive probability, one specified rational strip works with positive probability. By two-sided recurrence almost every sample in that event has infinitely many returns by both positive and negative integer translations. Each return supplies a loading in the original packing on a translated strip. The horizontal shift changes transverse abscissa by a nonzero constant times the integer shift. Thus there are three disjoint ordered strips with positive wall reactions, the original in the middle. They can be chosen with arbitrary fixed gaps. The assertions on typical tilted lattices and the beam note may be required on the initial event and all its integer translates.

We now work on such a sample. In the $`(X,t)`$ coordinates of the beam note take the **rightmost persistent column of the left strip** and the **leftmost persistent column of the right strip**. They have respective abscissas $`x_L<x_R`$. They bracket the middle strip with room to spare. The preceding note gives full lattice labels for every sufficiently high site between these two columns, inclusive, and conversely all those labelled positions have actual sites. Use the statement with fixed enlargements so that the limits on labels refer to any necessary boundary neighbours.

## 3. Convergence faster than exponential

For a site of the intermediate region write $`(\xi,\tau)`$ for its actual position minus its matched lattice position in the $`(X,t)`$ coordinates. Use $`t`$ as the **ideal** time when comparing labels in this section. At the two bounding columns there is a full sequence of axial contacts and
```math
 \xi_L\ge0,\qquad \xi_R\le0,\qquad
 0\le \tau_L\le o(1)|\xi_L|,\qquad
 0\le \tau_R\le o(1)|\xi_R|.
```
Indeed on either column $`\tau`$ is the sum of future time losses $`1-\sqrt{1-(\Delta\xi)^2}`$ because its limit is zero. The transverse increments on that column all have the same sign, so the sum of their absolute values equals the current absolute deviation. The largest future increment tends to zero.

Set
```math
 A=a\xi+\tfrac12\tau,\qquad B=-a\xi+\tfrac12\tau,\qquad
 E(s)=\sup_{t\ge s,\ x_L\le X_{\rm ideal}\le x_R}|(\xi,\tau)|.
```
At the bounding columns $`A_L\ge0`$, $`B_L\le0`$, $`A_R\le0`$, $`B_R\ge0`$ at all sufficiently high levels. On a step of lattice displacement $`(a,1/2)`$, separation gives
```math
 A_{\rm next}\ge A_{\rm prev}-\tfrac12|(\Delta\xi,\Delta\tau)|^2 .
```
For a step of lattice displacement $`(-a,1/2)`$ the identical assertion holds for $`B`$. Put $`k=(x_R-x_L)/a`$. For each intermediate site at ideal time at least $`s+k`$, a line of the first kind takes at most $`k`$ steps in all from the left column to the right one through that site. The second kind does the reverse. All its levels are at least $`s`$. The endpoint signs give
```math
 |A|,|B|\le 2k E(s)^2,\qquad E(s+k)\le 6k E(s)^2 . \tag{1}
```
This includes both bounding columns. Since $`E(s)\to0`$, iteration gives for some $`c>0`$ and all large $`s`$,
```math
 E(s)\le \exp(-\exp(cs)). \tag{2}
```
The estimate is only on this fixed finite number of columns. A nonzero error is still permitted at every height.

## 4. Comparing two realizations with the same list of contacts

Fix the orientation and a basis matrix $`M`$ of the ideal lattice depending only on it, and write the translate as $`w=M z`$, $`z\in[0,1)^2`$. Use the loading from the middle strip and normalize its total wall force to $`d`$. Truncate at a large actual time $`T`$, allowing a change of less than one in the cut time to miss the vertices. Keep all positive edges with at least one endpoint below the cut. The finitely many endpoints above it are called top sites. They are leaves in the sense that no edge between two of them is retained. No restriction on their degrees is needed.

The interior vertices have zero resultant. The sum of the resultants at the top sites is $`-d`$. Each incident edge there has time projection of magnitude at least $`0.4`$ toward the lower endpoint. Thus the sum of the norms of the top resultants is at most $`2.5`$. The total sum of edge weights is at most $`C T`$ for a fixed sample constant by §2 of the beam note. The number of labelled vertices is $`O(T)`$ by the fixed width and unit separation. The lower anchors are actual wall vertices with integer positions. The top anchors admit labels $`b_i\in\mathbb Z^2`$ of norm $`O(T)`$ such that
```math
 p_i=w+M b_i+e_i,\qquad |e_i|\le\epsilon_T=\exp(-\exp(c' T))
```
for a fixed $`c'>0`$, by (2) with a slight decrease in exponent.

Compare two realizations of the **same finite graph**, including the same lower positions and top labels, for this fixed orientation. Require the estimates just given of both with the same constants, but allow different positive weights, positions and lattice translates. Put $`v_p=p'-p`$. For every edge
```math
 (p-q)\cdot(v_p-v_q)=-|v_p-v_q|^2/2
```
by both unit distances. Summing with the first weights gives
```math
 \tfrac12\sum_{pq}\lambda_{pq}|v_p-v_q|^2
   =\sum_{\text{top}}F_p\cdot v_p
   \le -d\cdot(w'-w)+5\epsilon_T . \tag{3}
```
Reversing roles bounds $`d\cdot(w'-w)`$ in magnitude by $`5\epsilon_T`$. It follows that the sum of squares on the left before the factor $`1/2`$ is at most $`20\epsilon_T`$.

To recover the **whole** translation vector, sum $`(d\cdot F_p)v_p`$ over all sites with the first weights. By the resultant bounds the sum differs from $`-(w'-w)`$ by at most $`5\epsilon_T`$. By interior cancellation and Cauchy–Schwarz,
```math
 |w'-w|\le5\epsilon_T+
 \left(\sum_{pq}\lambda_{pq}|d\cdot(q-p)|^2\right)^{1/2}
 \left(\sum_{pq}\lambda_{pq}|v_p-v_q|^2\right)^{1/2}
 \le 5\epsilon_T+\sqrt{20 C T\epsilon_T}. \tag{4}
```
There is no differentiability, generic rigidity or lower bound on individual weights in this argument.

## 5. Counting the possible graphs

Fix integral upper bounds in the preceding estimates and a positive rational lower bound on $`c'`$. The number of choices of a labelled graph on at most $`C T`$ vertices, the division into bottom, free and top vertices and the indicated bottom positions and top integer labels is at most $`\exp(C_1 T^2)`$, even counting all simple graphs. The same choice of $`d`$ is used throughout. For each graph (4) bounds the diameter of the possible translations by $`O(\sqrt{T\epsilon_T})`$. All these tests can be taken Borel in the orientation and translate. For example allow arbitrary realizations in a closed ball of radius $`C T`$, weights in $`[0,C T]`$ including zero, impose the finite equilibrium, total-force and contact equations and closed error bounds, and project the resulting compact feasibility lists. The two resultant bounds and the total-weight bound are imposed as well. These relaxed lists retain (3)–(4). Bounded lattice bases in a fixed angular convention suffice.

Given the orientation, the law of $`z`$ is invariant under the rotation $`z\mapsto z+M^{-1}(1,0)^{\mathsf T}`$ on the two-dimensional torus. The lack of an integer horizontal period means at least one coordinate of this vector is irrational. The corresponding marginal of $`z`$ is uniform on the circle, by its Fourier coefficients. In particular the conditional probability of a set of translations of diameter $`r`$ is at most $`C_2 r`$, by the bounded inverse matrix. We condition here only on the orientation, never on the occurrence of a particular strip, graph, or pressure.

The total probability of the listed possibilities at integer $`T`$ is therefore at most
```math
 C_3\exp(C_1 T^2)\sqrt{T\epsilon_T},
```
tending to zero. Yet the three strips would furnish such a list for every sufficiently large $`T`$, at some fixed choices of the countably many bounds. This is impossible almost surely. It proves the theorem.

## 6. A consequence of the line identity

Suppose only one coefficient in (2) of the fan note were positive, with direction $`d`$. Take $`n=b`$ perpendicular to $`d`$. To the right of all loaded wall sites in the transverse coordinate, both terms on the right of (3) of that note vanish. No positive edge can cross any such line with nonzero projection, by testing levels avoiding the countable set of sites. Likewise on the left. A positive edge parallel to $`d`$ outside the resulting interval would have to continue downward in the same line by equilibrium, since no nonparallel incident edge is possible there. This must reach the wall in finitely many steps and would give a loaded site outside the interval. Hence the loading lies in a strip of bounded width, contrary to the theorem.

For a highest horizontal unit row replacing the original wall, use coordinates relative to its height and phase. Both are invariant for integer translations, so the conditional uniform marginal in §5 is unchanged upon making this choice. The hypotheses about the packing at large heights are unaltered by this fixed translation. This proves the stated variant.

This leaves loadings with several outgoing directions, more general support at the wall, and orientations having an integer horizontal period. It also leaves open the existence of bounded individual forces at a positive density of vertices.
