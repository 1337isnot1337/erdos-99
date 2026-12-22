> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/RAYCUT.md) · source SHA-256 `089b759fb939cbd67c72796a06ee7d90c443474014d133db50d524f61527924b`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# One exact lattice ray and the resultant of an equilibrium

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This combines cancellation of forces at two distant cuts with a quantitative length estimate for polynomial systems. The latter is useful with **signed** edge weights. The comparison of two realizations by positive energy in §4 of [THIN.md](THIN.md) does not directly apply to these signed weights.

## 1. Result

Use the stationary tilted limit and the highest complete unit row of [FAN.md](FAN.md), choosing coordinates with this row as the wall. Assume the triangular lattice $`\mathcal L`$ at infinity has no positive integer horizontal period. A loading is a nonnegative equilibrium off the wall on unit edges other than wall edges, with positive finite total wall reaction and the uniform straight-cut bound (1) of the fan note. Write $`R=\sum_p F_p`$ for its resultant at the wall.

Let $`M`$ be a lattice basis in an invariant convention, $`z\in\mathbb R^2/\mathbb Z^2`$ the phase with $`\mathcal L=M(z+\mathbb Z^2)`$ and $`\alpha=M^{-1}(1,0)^{\mathsf T}`$. Let $`V\subseteq\mathbb R^2`$ consist of physical translations $`Mu`$ with
```math
 k\cdot u=0\quad\text{for every } k\in\mathbb Z^2
   \text{ such that } k\cdot\alpha\in\mathbb Z .
```
There is at most one independent such character. Thus $`V`$ is the plane or a line.

**Theorem.** Almost surely, if the packing contains even one semi-infinite ray of sites exactly at consecutive sites of $`\mathcal L`$ in a unit lattice direction, every loading satisfies
```math
 R\perp V. \tag{1}
```
In particular a loading and one exact ray are incompatible whenever there is no nontrivial character as above. This strengthens the two-ray restriction of [CANOPY.md](CANOPY.md) on that event.

More precisely, by [SIDE.md](SIDE.md) and the exit theorem at [EXIT.md](EXIT.md), in the simultaneous presence of a loading and a ray the only positive outgoing force direction must be that of the ray. Indeed any other positive direction gives an asymptotically aligned path as in §1 of the side note, which precludes the exact ray. Therefore the ray direction $`d`$ is the middle of the three upward unit directions, since its slope belongs to $`[-1/\sqrt3,1/\sqrt3]`$ by the angle of the wall forces, and $`R`$ is a positive multiple of $`d`$. By (1) it is necessary that
```math
 \boxed{\quad d_x\in\mathbb Q .\quad} \tag{2}
```
In fact some nonzero dual vector parallel to $`d`$ must have integer horizontal projection. Its scalar product with the lattice vector $`d`$ is an integer, so it is a nonzero integer multiple of $`d`$. We do not remove this rational possibility here.

## 2. A polynomial length estimate

We will use the following elementary consequence of regular values and the affine Bézout bound. Let $`t\in[0,1]`$ be a scalar parameter and $`x\in[-B,B]^N`$ auxiliary unknowns, $`B\ge1`$. Consider a list of real polynomial equations
```math
 f_j(t,x)=0
```
of degrees at most $`D\ge2`$. Require the box conditions too. Suppose there is a bound on first variations at exact solutions which remains valid for approximate equations as follows. In a slightly larger bounded box, whenever $`|f_j|\le\delta`$ for sufficiently small $`\delta`$, every differential along a smooth curve of points in that box satisfies
```math
 |dt|\le L\left(\sum_j |df_j|+\epsilon\sum_i |dx_i|\right) . \tag{3}
```
It suffices to have (3) near the original box. Here $`\epsilon>0`$ is fixed in each application of the estimate. Then the Lebesgue measure of feasible $`t`$ is at most
```math
 2 L\epsilon N(B+1)(2D)^{N+1} . \tag{4}
```

Here is a proof with the dependence on dimension. Include additional nonnegative penalties for the box by introducing extra variables if needed. We give the details in the version where the list already contains equations bounding all the variables, including $`t`$, so that for the sum of squares $`P=\sum_j f_j^2`$, the sublevels near zero are compact and in the enlarged box. This version suffices below. For ordinary box inequalities add one square slack variable per interval, for example $`x_i^2+s_i^2=B^2`$, and take $`N,B`$ in (4) **after** introducing these variables.

For small $`\delta>0`$ use a new variable $`r`$ and the hypersurface
```math
 P(t,x)+r^2=\delta^2,\qquad r>0.
```
For each feasible $`t`$ the closed fibre allowing $`r=0`$ is compact and contains a point at $`r=\delta`$. Maximize $`r+\beta\cdot x`$ on the fibre, with $`\beta`$ small enough that every maximum has $`r>\delta/2`$, for example $`|\beta|<\delta/(8\sqrt N(B+1))`$. At such maxima
```math
 \partial_{x_i}P=2r\beta_i,\qquad 1\le i\le N.
```
Take a regular value $`\beta`$ in this ball of the smooth map $`\partial_xP/(2r)`$ on the hypersurface, by Sard's theorem. Thus the critical equations together with the hypersurface cut out a smooth one-dimensional submanifold in $`r>0`$, with independent gradients. Its projection to $`t`$ covers the feasible values.

The total variation along this submanifold of each $`x_i`$ is at most $`2(B+1)(2D)^{N+1}`$. Indeed use the one-dimensional area formula, counting intersections with a generic level of that coordinate. A transverse real intersection is an isolated nonsingular complex solution of the $`N+2`$ polynomial equations after adjoining the linear level equation. There are at most $`(2D)^{N+1}`$ such solutions by the degree product bound, which applies to isolated points also when other components have positive dimension. Likewise each $`f_j`$ has variation at most $`2\delta D(2D)^{N+1}`$ using its degree and range. This reasoning needs no bound on derivatives of a selected branch and counts all arcs. The projected length is at most the total variation of $`t`$. Integrate (3) and let $`\delta\downarrow0`$, proving (4).

## 3. An application to signed stresses

Take a finite edge list with positions $`p`$ and real signed weights $`w_{pq}`$ on unit edges. There are wall anchors fixed at specified positions, upper anchors with positions prescribed by
```math
 p=b_p+t v+\epsilon u_p,\qquad |u_{p,i}|\le1, \tag{5}
```
and free vertices with $`\sum_q w_{pq}(q-p)=0`$. Here $`v\ne0`$ is common to the upper anchors. Some or all $`u_p`$ may be set to zero. Require that the resultant on the wall dotted with $`v`$ equal one. Fix any bound $`B\ge1`$ on the coordinates and weights, increasing it also for the constants in (5) and $`v`$. Then the feasible $`t`$ have measure at most
```math
 \epsilon\,(1+B+N)^{C}\,4^{N+1}, \tag{6}
```
where $`N`$ includes all positions, weights, errors and their box slacks as in §2, and $`C`$ is absolute. We use simple graphs, so there are at most a quadratic number of pairs. All equations have degree at most two.

To check (3) put $`F_p=\sum_q w_{pq}(q-p)`$ at every vertex and $`g_{pq}=(|p-q|^2-1)/2`$. The exact differential identity, valid also away from the solution set, is
```math
 \sum_{pq}w_{pq}\,dg_{pq}=-\sum_p F_p\cdot dp.
```
On the free vertices $`F_p`$ is bounded by $`2\delta`$ at approximate solutions, and on the anchors substitute the differentials of their prescribed positions plus the differential of the corresponding error equations. Since the sum of all $`F_p`$ is identically zero, the coefficient of $`dt`$ on the right has absolute value at least $`1/2`$ for small $`\delta`$, by the wall normalization. Every other term there is bounded by a polynomial in $`N,B`$ times the differentials of the equations, $`\epsilon\sum |du_{p,i}|`$ or $`\delta\sum |dp_{i}|`$. Choose $`\delta<\epsilon`$ and apply (4). This proves (6). The calculation is unaffected by allowing either sign of $`w`$ or by unused zero weights.


## 4. Stationary choices and two transverse cuts

Suppose (1) fails with positive probability. Select a direction $`v`$ from an invariant basis of $`V`$ with $`R\cdot v\ne0`$. In rank zero of the resonance group we can take either column of $`M`$. In rank one take a unimodular change of phase coordinates with the first new coordinate along the primitive resonance, and take the second physical column as $`v`$. In either case the phase of the upper lattice can be expressed using one parameter $`t\in[0,1)`$ of uniform law conditional on the orientation and the **other** phase coordinate. This follows by Fourier coefficients in rank zero and by taking a power of the shift fixing the first coordinate in rank one, as in §7 of [PRESSURE.md](PRESSURE.md). The coordinates of the lattice sites have form $`b_p+t v`$ with $`b_p`$ determined by the two integer labels, orientation and other coordinate. This uniformity also holds after choosing the highest wall as origin, since its phase modulo one and height are invariant. We use countably many fixed choices of direction index and basis change and work on the original almost sure event for these choices.

Take a stationary family indexed by wall indices $`j\in\mathbb Z`$ of nonnegative loadings $`\lambda^{(j)}`$, allowing zeros, with at least one nonzero member. It suffices to do this on a positive-probability invariant subevent, using uniform bounds on $`|v|`$, total reaction, individual weights and the vertical energy bounds
```math
 \sum_{pq:\ 0\le y_p,y_q\le n}\lambda^{(j)}_{pq}(y_q-y_p)^2\le C n,\qquad n=1,2,\ldots .
```
Require $`|\sum_p F_p^{(j)}\cdot v|\ge 1`$ of the nonzero members, summing on the wall. To see the choice is possible, normalize one original system and take countable bounds, prescribing at a marked index a positive lower bound on the vertical reaction. For measurability use the selection by compact feasibility in §2 of the canopy note. The additional resultant test can be imposed by taking the partial sum on a fixed finite interval about the marked index with magnitude at least two and bounding the sum of absolute projections outside it by one. Such choices suffice by scaling and absolute convergence. The tests are closed by using finite sublists. Reroot the choice at every index, using zero where unavailable. The total weight over $`j`$ is finite on every edge almost surely, by transferring the vertical energy to a unit cell and using horizontal equilibrium and absence of other full horizontal rows as in §6 of the pressure note.

Now choose one upward direction of an exact ray, with its slope denoted by $`s`$ and intercept coordinate $`X=x-sy`$. Take an integer $`H>5`$ such that some such ray starts below $`H-2`$. We can restrict to invariant events with such a common $`H`$. Select all intercepts of such rays, keeping a single copy at each intercept. They are a subset of the discrete lattice intercepts and have positive density in either direction by stationarity, as in §3 of the canopy note. Use as upper anchors the sites on each of these rays above height $`H-2`$. The wall vertices are **not** included in these upper anchors.

For a selected intercept $`b`$ use the cut $`X=b`$ below the corresponding ray. Make a list of all edges **with neither endpoint an upper anchor** whose endpoints are on opposite sides, using $`X<b`$ and $`X\ge b`$. This is a finite list. Above height $`H`$ the line consists of consecutive unit edges of the ray, and a unit edge cannot cross it without ending on a ray site. The rest of the crossing edges have bounded height and are in a bounded horizontal interval. For each edge in the list form the sequence $`(\lambda_e^{(j)})_{j\in\mathbb Z}\in\ell^1`$. Their span $`U_b`$ is finite-dimensional.

Choose a uniform constant $`C_1`$ so each wall resultant on any subset of the wall, projected on $`v`$, is at most $`C_1`$ in absolute value for an individual member of our family. Fix $`0<\eta<1/(100(C_1+1))`$. For each cut there is an integer $`N_b`$ such that
```math
 \|u\,\mathbf1_{\{|j-b|>N_b\}}\|_1\le\eta\|u\|_\infty
 \quad(u\in U_b). \tag{7}
```
Indeed all norms on a finite-dimensional space are equivalent and truncation tails tend to zero uniformly on its unit sphere. Choose the first such integer, measurably by testing rational linear combinations. By stationarity some finite bound $`N_b\le N_*`$ holds at cuts arbitrarily far on both sides almost surely. This follows by applying recurrence to unit cells containing such a cut, then taking the union over positions of the cells and over integer bounds. The spans in (7) are measured in the index of the **source**, not in the abscissa of the edge.

Fix $`j_0`$ indexing one nonzero loading. Take two such distant cuts $`b_-<b_+`$ with the two windows of radius $`N_*`$ disjoint and avoiding $`j_0`$, and with the projected reaction of $`\lambda^{(j_0)}`$ on the intervening wall sites of magnitude at least $`1/2`$. Let $`h_j`$ be the projected reaction of the $`j`$th loading on just these wall sites. It is an $`\ell^1`$ sequence by the finiteness of the summed loads on each incident edge. We have
```math
 h\notin U_{b_-}+U_{b_+}. \tag{8}
```
Indeed if $`h=u_-+u_+`$, let $`m`$ be the larger of the two supremum norms. If $`m>0`$, a coordinate of absolute value $`m`$ for a maximizing summand is attained in its own window. The other summand then has absolute value at most $`\eta m`$ there, so $`m\le C_1/(1-\eta)`$. At $`j_0`$ both are at most $`\eta m`$, which rules out $`|h_{j_0}|\ge1/2`$.

There is therefore a **finitely supported** real list of coefficients $`c_j`$ annihilating both cut spaces with $`\sum c_jh_j=1`$. Indeed a basis for the sum space together with $`h`$ already has independent restrictions to some finite coordinate set by ordinary matrix rank. The signed loading $`\sum_j c_j\lambda^{(j)}`$ has zero weights across both cuts in the indicated lists. Retain all edges incident to a non-upper-anchor vertex in $`b_-\le X<b_+`$, dropping edges between upper anchors. Free equilibrium holds in this region, with any retained endpoint on a selected upper ray treated as an anchor. Ignore zero crossing edges and their outside endpoints. At the wall the projected total of the retained forces is exactly one. The signed weights have a fixed finite bound, which can depend on the two selected cuts.

## 5. Truncation at large heights

We check the rate needed for the upper anchors at a horizontal truncation. In the fixed range of $`X`$ between the two selected rays, all high sites agree in position with $`\mathcal L`$ to errors tending uniformly to zero, with the converse matching too. This follows from the angular and side estimates in fixed-width strips of [RAYS.md](RAYS.md) and the presence of even one exact ray. Recenter a putative failure at a nearby vertex of that ray, using a larger fixed strip if needed. Any local triangulation limit is equilateral with the specified orientation and a lattice site at zero. Propagation across the triangles forces the desired matching as in §3 of the thin strip argument. Use both bounding rays now. Their lattice positions occur exactly. Thus in a sufficiently high part all sites strictly between the rays match **interior** lattice labels, because the labels on the boundaries already have their own sites.

In orthonormal coordinates along the transverse and axial directions the bounding lattice columns are $`k`$ spacings apart with $`k`$ a fixed positive integer. At ideal times $`\ge t_0`$ write $`E(t_0)`$ for the supremum of the norms of the displacements from the labels inside this strip. Along any line of $`k`$ ideal steps $`(a,1/2)`$, $`a=\sqrt3/2`$, from one side to the other, the scalar projection of the displacement on that unit direction decreases by at most $`2E(t_0)^2`$ on a step, provided all times are at least $`t_0`$. This is the unit separation inequality. At both ends the displacement is zero. Use also $`(-a,1/2)`$ from the opposite side. As in §3 of the thin strip note,
```math
 E(t_0+k)\le 6k E(t_0)^2.
```
Since $`E\to0`$, iteration and the linear change from time to height with bounded additive errors on this strip give the following bound for all sufficiently large integers $`T`$. All sites in the strip at heights $`\ge T`$ are within
```math
 \epsilon_T=\exp(-\exp(c T))
```
of their respective upper lattice labels, with some fixed rational $`c>0`$. The exact sides themselves can of course be included.

Truncate the signed system of §4 at height $`T`$, keeping all edges incident to a free vertex below this height or to a wall vertex, and treating any remaining endpoint of height $`\ge T`$ as an upper anchor. Retain all previously designated ray anchors on the kept edges. The free equations and projected wall normalization persist. Upper anchors on the rays obey (5) with $`u_p=0`$. All other upper anchors obey it with $`\epsilon=\epsilon_T`$. The signed stress, the graph and the labels are allowed to depend on the realized packing.

## 6. Ruling out a positive measure of translations

Use countably many choices of fixed integer bounds on strip width and location, heights of ray starts, direction slopes, the coefficients in the chosen basis, the weights and all label growth constants. For each fixed set of bounds there are $`O(T)`$ vertices in a truncated graph by separation and fixed width, integer labels of magnitude $`O(T)`$ on wall and upper anchors, and at most $`O(T^2)`$ edges even by the crude pair count. For fixed orientation and the other fixed phase coordinate, the number of possible graphs with kinds of anchors and integer labels is at most $`\exp(C T^2)`$, by numbering the vertices and listing the pairs and labels. It is immaterial that the choice of which vertices lie between cuts originally used the parameter $`t`$. The finite polynomial test only uses the resulting list.

Apply (6) with $`B=O(1+T)`$ increased to contain the prescribed data and with $`N=O(T^2)`$ including the box slacks. The length of the union of all feasible parameter sets is at most
```math
 \exp(C' T^2)\exp(-\exp(c T))\longrightarrow0 .
```
But §5 would give such a list for every sufficiently large $`T`$. Conditional uniformity of $`t`$ rules this out, followed by the countable union over bounds. The tests are measurable by finite polynomial inequalities and projection from bounded closed boxes. This proves (1).

The theorem alone does not force any ray to be exact. Its hypotheses on the force and the translation space are also substantive. For instance the moment convergence in [MOMENT.md](MOMENT.md) does not by itself furnish the exact lateral anchors used here.
