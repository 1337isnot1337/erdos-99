> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/VIRIAL.md) · source SHA-256 `df251506f189a00fb49b18e778409ce3cccacf4c32b455face61539d9487b500`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Exact lattice agreement from strain and forces near a cut

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This gives an alternative to the small-face condition of [TRACKS.md](TRACKS.md). It uses a uniform assumption on edge directions, without an assumption that individual points are uniformly close to a single translated lattice. A second assumption concerns a nonnegative equilibrium. We do not know that either assumption is automatic.

## 1. The criterion

Use the horizontal stationary law in [TAIL.md](TAIL.md) and its Delaunay triangulation. Heights increase away from the wall into the packing. We can condition on invariant events throughout. Suppose the three upward unit directions of the lattice at infinity are
```math
 u,\quad v=u+w,\quad w,\qquad
 \arg u=\theta,\quad\arg w=\theta+2\pi/3,\quad
 \eta\le\theta\le\pi/3-\eta
```
for $`\eta>0`$. They may be random and invariant. Thus $`v_y`$ strictly exceeds both $`u_y`$ and $`w_y`$ and all three vertical components are bounded away from zero. A high edge oriented upwards has a **type** $`d`$ if its vector is within $`\delta`$ of $`d\in\{u,v,w\}`$.

Fix $`H>20`$, $`b>0`$. There is $`\delta_0(\eta,b)>0`$ with the following property. Take $`0<\delta<\delta_0`$ and assume

* Every Delaunay edge meeting $`y\ge H-10`$ has an upward direction and is of one of the three types.
* There are jointly stationary weights $`0\le\lambda_{pq}\le1`$ on the unit contacts with at least one endpoint of height at least $`H`$. At every such high site $`q`$ we have $`\sum_p\lambda_{pq}(p-q)=0`$.
* At every site $`q`$ of height at least $`H`$ having a lower Delaunay neighbour of height $`<H`$, either the incoming edge of type $`v`$ has weight at least $`b`$ or both incoming edges of types $`u,w`$ have weights at least $`b`$. Incoming means ending at $`q`$ and directed upwards, including edges whose two endpoints are above the cut. Noncontacts have weight zero.

**Then the packing agrees exactly with its lattice at infinity above height $`H+5`$, almost surely.** The last condition is needed only at a single cut. Elsewhere in the upper half-plane the forces may vanish. For example it suffices at that cut that every site as above has incident edges of weights at least $`b'`$ in two nonparallel ideal directions, for a fixed $`b'>0`$. Indeed take scalar products of equilibrium with the normal to $`u`$ that is positive on $`v,w`$. If the incoming $`v,w`$ weights both have sum much smaller than $`b'`$, so do the outgoing $`v,w`$ weights, up to $`O(\delta)`$. This contradicts the two directions. Apply also the normal to $`w`$. Since $`\lambda\le1`$, for sufficiently small $`\delta`$ these two tests give the condition with $`b=b'/10`$.

We give a quantitative version below. Constants denoted by $`C`$ may change from line to line and can depend on $`\eta`$, with dependence on $`b`$ indicated separately. Sums per unit horizontal length are expectations with a specified site or midpoint in $`0\le x<1`$, with no further division. We denote them by $`\langle\sum\rangle`$. We can transfer the point used to count a summand from one endpoint to another or along a path by stationarity and partitioning according to the integer shift needed. This works for nonnegative summands by monotone convergence, and by subtraction under absolute integrability.

## 2. A displacement without a prior choice of phase

At every sufficiently high site all six neighbours in the six signed types occur exactly once. Indeed all incident triangles have edges almost unit and angles close to $`\pi/3`$, hence precisely six triangles meet, and consecutive edge directions differ by nearly $`\pi/3`$. All contacts are Delaunay edges by emptiness of the closed diameter disk away from the endpoints. On the triangles meeting $`y>H-5`$ replace each edge vector by its signed ideal unit vector. Their sum around any triangle is zero, by their finite possible sums up to rotation and the small error. On this half-plane they are the increments of a continuous piecewise affine function $`F`$ valued in the plane. For example the linear part on each triangle is determined by two sides, and its tangential derivatives agree on common sides. Integrals around closed polygonal paths vanish by subdivision into polygons inside individual triangles and cancellation. Choose the additive constant provisionally by a fixed basepoint.

Write $`A=\nabla F`$, $`D=A-I`$. On each triangle $`U`$ write $`e=e_U`$ for the sum of the side excesses over one. We have
```math
 |D|\le C\delta,\qquad \operatorname{dist}(A,SO(2))\le C e,\qquad
 |\operatorname{sym}D|\le C(e+|D|^2). \tag{1}
```
Here $`\operatorname{sym}D=(D+D^t)/2`$. The Gram matrix of two adjacent sides differs from the ideal one by $`O(e)`$ and the side basis is uniformly invertible, so $`|A^t A-I|\le C e`$. This and the vector error give (1).

We will use
```math
 \mathbb E\int_{[0,1]\times[H,\infty)}|D|^2
 \ \le\ C\,\mathbb E\int_{[0,1]\times[H,\infty)} e^2 <\infty .\tag{2}
```
For clarity, the small-gradient argument for this rigidity estimate is included. On a square $`Q`$ the linear Korn inequality says that
```math
 \int_Q|\nabla f|^2\le C\int_Q|\operatorname{sym}\nabla f|^2
 \quad\text{when the mean skew part vanishes}.
```
The constant is scale independent. On the unit square first allow an extra $`C\int |f|^2`$ on the right. Extend across the sides by a short distance, in one coordinate at a time. At reflected distance $`t>0`$ take the tangential component to be $`3f_\parallel(t)-2f_\parallel(2t)`$ and the normal component $`-3f_\perp(t)+4f_\perp(2t)`$ using distances on the inside. Both traces agree at zero. In the mixed symmetric derivative the same coefficients $`-3,4`$ multiply both terms, so the squared norms of the extension and its symmetric gradient are bounded by a constant times the corresponding original norms. Multiply by a smooth cutoff equal to one on the square. The compact-support inequality follows from integration by parts, $`2\int|\operatorname{sym}\nabla f|^2=\int|\nabla f|^2+\int(\operatorname{div}f)^2`$, using smoothing if necessary. To remove the extra term subtract the mean of $`f`$ and argue by contradiction with gradient norms one and symmetric gradients tending to zero. Poincaré gives bounded norms and an $`L^2`$ convergent subsequence, for example by replacing functions by means on ever finer square subdivisions with error bounded by the mesh times the gradient norm. The inequality with the extra term gives convergence also of gradients. The limit has zero symmetric gradient so is affine with skew linear part, by differentiating $`\partial_i f_j+\partial_j f_i=0`$ in distributions and permuting the three indices to get zero second derivatives. Its mean skew part is zero, contradicting the normalization.

On $`Q`$ take $`R_Q`$ the rotation in the polar decomposition of the mean of $`A`$. It is $`O(\delta)`$ from the identity. Apply the linear inequality to $`R_Q^t F-x`$, whose mean gradient is symmetric. With $`B=R_Q^t A-I`$, we have $`|\operatorname{sym}B|\le C e+C|B|^2`$, by the same Gram matrix test. Absorb the term bounded by $`C\delta^2\int_Q |B|^2`$ to get
```math
 \int_Q |A-R_Q|^2 \le C\int_Q e^2 .
```
Use $`Q=[0,L]\times[H,H+L]`$ for integer $`L`$. In expectation $`R_Q\to I`$ in squared norm. Indeed $`A\to I`$ in probability in fixed high windows by the angular and shape convergence of [RAYS.md](RAYS.md) applied to vertical columns. The uniform bound and stationarity therefore give convergence of the mean on these squares. On the first fixed height $`T`$ of each square use $`|D|^2\le 2|A-R_Q|^2+2|R_Q-I|^2`$, divide the integral by $`L`$ and take expectations. The rotation error vanishes as $`L\to\infty`$. Now let $`T\to\infty`$. This proves (2), since the first power of $`e`$ is already integrable in mean per unit length by the tail note.

We can now fix the additive constant so that $`V=F-x`$ is stationary and
```math
 \mathbb E\int_{[0,1]\times[h,h+1]} |V|\longrightarrow0,\qquad
 \left\langle\sum_{h\le p_y<h+1}|V_p|\right\rangle\longrightarrow0
 \quad(h\to\infty). \tag{3}
```
In fact $`|\operatorname{sym}D|`$ is integrable in mean per unit length by (1) and (2). With the provisional normalization, the vertical component of the displacement has a finite limit along almost every upward vertical ray, since its derivative there is bounded by this integrable function. The same holds for the component along $`(1,1)/\sqrt2`$ on rays in that direction. For either direction integrate the derivative along the ray from a typical basepoint of a horizontal unit strip and use Fubini. A nonintegral horizontal translation of the unit interval costs at most two unit intervals in expectation. For almost every pair of starting points the two limits for the same direction agree. Indeed the displacement difference at equal large ray parameters tends to zero in probability by the convergence of $`D`$ to zero on bounded windows at deterministic high locations. For translated windows this uses integer stationarity. The difference has an almost sure limit in projection, so that limit is zero. Apply Fubini again, using a countable exhaustion.

Subtract the vector determined by the two common limits. This normalization is invariant under changing the basepoint and commutes with integer horizontal translations. Integrating the resulting projections from infinity gives the first estimate in (3), bounded by a constant times the tail mean of $`|\operatorname{sym}D|`$. For the second average on fixed small disks around the sites, whose overlap is bounded. The error of evaluating at the centre tends to zero in expectation by smallness of $`D`$ on high bounded windows and uniform boundedness. All bounded-height strip means of $`|V_p|`$ are finite by the same argument and the gradient bound. This construction also shows measurability, taking the limits by averaging over basepoints in a bounded square.


## 3. Telescoping along the three families

Let $`I_H`$ be the directed Delaunay edges with both endpoints at height at least $`H`$, and $`C_H`$ the directed edges $`p\to q`$ with $`p_y<H\le q_y`$. Each has a unique type $`d=d_{pq}`$. Define
```math
 \begin{aligned}
 G&=\left\langle\sum_{I_H} |V_q-V_p|^2\right\rangle,\qquad
 X=\left\langle\sum_{I_H} (|q-p|^2-1)\right\rangle,\\
 P&=\left\langle\sum_{C_H}(d\cdot V_q)_+\right\rangle,\qquad
 N=\left\langle\sum_{C_H}(-d\cdot V_q)_+\right\rangle .
 \end{aligned}
```
All are finite by (2), (3), the tail estimate and shape regularity. Indeed the squared increment of $`V`$ on a high edge is bounded by a constant times the integral of $`|D|^2`$ on either adjacent triangle. Near the bottom use boundedness of $`D`$.

On every edge
```math
 |q-p|^2-1=2d\cdot(V_p-V_q)+|V_q-V_p|^2. \tag{4}
```
For each type $`d`$ there is a unique successor and a unique predecessor at every high site. Successive heights change by at least $`c_\eta>0`$. For the part of each path above the cut the first site $`q`$ is therefore the endpoint of an edge of $`C_H`$ and the paths of each type partition all high sites. Summing (4), first cutting off at height $`h`$ and then using (3) on the upper ends, gives
```math
 X=2(P-N)+G,\qquad N\le G/2. \tag{5}
```
For the inequality take only paths starting with negative $`d\cdot V_q`$, using nonnegativity of their excesses. More generally at any high site $`p`$,
```math
 \begin{aligned}
 (d\cdot V_p)_+ &\le (d\cdot V_{q_0})_+ +\tfrac12\sum_{q_0\to p}|\Delta V|^2,\\
 (-d\cdot V_p)_+ &\le (-d\cdot V_{q_h})_+ +\tfrac12\sum_{p\to q_h}|\Delta V|^2 ,
 \end{aligned} \tag{6}
```
where the sums follow the path of type $`d`$ from its first high site $`q_0`$ or to its first site $`q_h`$ of height at least $`h>p_y`$. These follow by telescoping (4) and dropping nonnegative excesses. In the fixed band $`J=\{H\le y\le H+6\}`$ any one path has at most $`C_\eta`$ sites. Thus (3) and (6), summing the negative parts over all three directions and the positive parts over the basis $`u,w`$, give
```math
 \left\langle\sum_{p\in J}|V_p|\right\rangle\le C(P+G),\qquad
 \left\langle\sum_{p\in J}\sum_{d=u,v,w}(-d\cdot V_p)_+\right\rangle\le C G . \tag{7}
```
The path sums require no bounds on horizontal wandering. For a fixed upper cutoff the path lengths are bounded and the points to which each term is assigned can be changed by stationarity, as noted in §1.

The following relative estimate is useful even without the force hypotheses:
```math
 \boxed{\quad G\le C\delta P.\quad} \tag{8}
```
Indeed for internal edges with lower endpoint above $`H+4`$ use (2) with its starting height replaced by $`H+2`$ (exactly the same proof). Both adjacent triangles are wholly above $`H+2`$ for small $`\delta`$. Every triangle meeting $`y>H+2`$ has all vertices above $`H`$. Its squared side excess sum in the sense $`e_U^2`$ is at most $`C\delta`$ times the sum of its three squared-length excesses, by the edge hypothesis. Counting the adjacent triangles proves that these upper edges contribute at most $`C\delta X`$ to $`G`$. The remaining edges contribute at most $`C\delta(P+G)`$ by $`|\Delta V|^2\le\delta(|V_p|+|V_q|)`$ and (7). By (5), $`X\le 2P+G`$. Absorb $`C\delta G`$ to get (8).

## 4. Equilibrium at the cut

Define
```math
 P_\lambda=\left\langle\sum_{C_H}\lambda_{pq}(d\cdot V_q)_+\right\rangle .
```
Taking the scalar product of each equilibrium equation with $`V_q`$ and summing gives
```math
 \left\langle\sum_{C_H}\lambda_{pq}(q-p)\cdot V_q\right\rangle
 =\tfrac12\left\langle\sum_{I_H}\lambda_{pq}|\Delta V|^2\right\rangle. \tag{9}
```
Indeed each internal contact contributes $`-(q-p)\cdot\Delta V=|\Delta V|^2/2`$ by (4) with zero excess and $`q-p=d-\Delta V`$. Use a finite upper cutoff, whose boundary contribution vanishes by (3), then monotone convergence on the internal sum. Replacing $`q-p`$ by $`d`$ on the left costs at most $`C\delta(P+G)`$ by (7). Equations (5) and (8) therefore imply
```math
 \boxed{\quad P_\lambda\le C\delta P.\quad} \tag{10}
```
This quantitative implication requires the bounded equilibrium but **no** lower bound on the weights.

Now use the condition on weights. At any endpoint $`q`$ of a crossing edge the incoming edge of type $`v`$ also crosses, by the strict height ordering and the common error tolerance. For a fixed vector $`V_q`$, either of $`(u\cdot V_q)_+,(w\cdot V_q)_+`$ is at most $`(v\cdot V_q)_+`$ plus the negative part in the other direction. Also $`(v\cdot V_q)_+\le(u\cdot V_q)_++(w\cdot V_q)_+`$. In using the latter inequality for a $`v`$ crossing, an incoming $`u`$ or $`w`$ edge might have its other endpoint **above** the cut. We handle this case separately below.


First let $`P_{uw}`$ count only the $`u,w`$ crossings in $`P`$. For each of these at least one of its own edge and the $`v`$ edge has weight at least $`b`$. Thus by (7)
```math
 P_{uw}\le (2/b)P_\lambda+C G .
```
For the $`v`$ crossings just use $`v=u+w`$ and the first estimate of (6) on the two paths ending at $`q`$. Each path has at most $`C_\eta`$ sites in $`J`$, so after summation
```math
 P\le C(P_{uw}+G) .
```
In fact we need only that each $`u,w`$ crossing ends at a vertex where either that crossing or the incoming $`v`$ edge has weight at least $`b`$. Applying (8) and (10) gives $`P\le C(1+1/b)\delta P`$, forcing $`P=0`$ if $`\delta`$ is small enough. Hence $`G=X=0`$. These nonnegative sums vanish on every unit horizontal interval almost surely. All internal edges are the exact ideal vectors. Above $`H+2`$ the triangulation is equilateral. The displacement $`V`$ is constant on that half-plane and zero by (3). Equilateral faces agree edge to edge, so above $`H+5`$ the set agrees with an entire unit triangular lattice, necessarily the one of the tail note by uniqueness. This proves the criterion.

## 5. Use and limitation

Suppose there is a jointly stationary bounded nonnegative loading on contacts at large heights, in equilibrium there, with forces set to zero off the chosen graph. If every sufficiently high site has incident weights bounded below on at least two different signed direction classes modulo reversal, and **uniform** convergence of the edge vectors to the six directions holds in the high half-plane, the criterion applies on the event that none of the directions is horizontal. Indeed restrict to invariant events providing fixed positive lower bounds for $`\eta`$ and the weights, and take increasing integer heights for the uniform tolerance. The same conclusion holds if the bound on incoming weights occurs only at arbitrarily high entire cuts. Equations (8) and (10) give an alternative when the weights do degenerate. Unless the tail is already exact, the ratio $`P_\lambda/P`$ must be small on every cut with a uniformly small error above it.

The almost sure convergence on a vertical strip of fixed width in the rays note does not ensure a uniform tolerance over an entire high half-plane. The upper bound on weights is also a condition on a **single** equilibrium, and a uniform positive lower bound on entering forces is additional. With an exact upper lattice and no integer horizontal period, the separate localization hypothesis of [PRESSURE.md](PRESSURE.md) would give a contradiction. The present argument does not supply that hypothesis.
