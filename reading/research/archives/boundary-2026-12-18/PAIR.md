> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/PAIR.md) · source SHA-256 `164bd6b24825cd20a2118530f7425008982075e9a48d0a5808e98a8d5a804d21`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A paired force estimate from inward and outward movements

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Here we treat the regular odd polygon and allow all interior sites to move. The basic expansion of sides in diameter order is used in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/radial-move.md and the individual linear force test in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/interior-stress.md. Here two prescribed inward movements permit an entire convex set of smaller movements, so a single force system must resist all the latter choices. The strip estimate in [CURRENTS.md](CURRENTS.md) then applies.

## 1. A force system for each two consecutive targets

Take a globally diameter-minimizing packing with regular odd $`k`$-gon of unit sides and strict interior $`Y`$. Set $`\delta=2\pi/k`$, $`a=\sqrt3/2`$. Order the vertices by adding $`(k-1)/2`$ in positive cyclic order at each step. Thus $`p_j,p_{j+1}`$ are diameter partners and $`p_j,p_{j+2}`$ are neighbouring vertices in clockwise order. Write $`n_j,\tau_j`$ for the radial inward unit vector and clockwise unit tangent at $`p_j`$.

Use nonnegative weights on all pairs involving at least one interior site with
```math
 g_{xy}=(|x-y|^2-1)/2,\quad G=\sum_{xy}\lambda_{xy}g_{xy},\qquad
 F_x=\sum_y\lambda_{xy}(y-x),\quad F_x=0\quad(x\in Y).
```
Let $`h_j=n_j\cdot F_{p_j}\ge0`$. Fix $`N\ge100`$, the interval $`I=\{0,\ldots,N-1\}`$ in diameter order starting at any prescribed vertex, and two prescribed targets $`r,r+1\in I`$. For a list of loads on this interval put
```math
 H_I=\sum_{j\in I}h_j,\qquad
 \mathcal D_I(h)=\max_A\{ h(A)-h(N(A))\}.
```
Here $`A`$ is any independent subset of $`\{1,\ldots,N-2\}`$ in the path of successive diameter pairs, including the empty set. Its neighbours $`N(A)`$ in this path include endpoints if adjacent, and $`h(A)=\sum_{j\in A}h_j`$.

**Proposition.** For each such choice and all sufficiently large $`k`$ at fixed $`N`$ there are weights with $`H_I=1`$ such that
```math
 (1-N\delta^2)G/\delta+\tfrac1{10}\mathcal D_I(h)
 \ \le\ 4\sqrt N(h_r+h_{r+1})+1/N+N\delta/a. \tag{1}
```
The positive term $`1/N`$ may be replaced by any prescribed $`s\in(0,1/100]`$ with the threshold on $`k`$ depending on $`s`$. Neither the weights nor the terms on the left are assumed to have any symmetry.

## 2. The normal and tangential displacements

Take $`s=1/N`$ or the more general positive $`s`$ above. Let $`z`$ range over the polytope
```math
 |z_j|\le1,\qquad z_j+z_{j+1}\ge0,\qquad z_0,z_{N-1}\ge0 .
```
The middle inequalities are on consecutive indices inside $`I`$. Put
```math
 y_j=4\sqrt N\,\mathbf1_{\{r,r+1\}}(j)+s+z_j/10,\qquad
 u_{p_j}=\delta y_j n_j+\delta^2 v_j\tau_j\qquad (j\in I)
```
and zero outside. Each parity class makes one path in side order, including its two end steps to fixed neighbours of that parity. In each path exactly one site is a target. There are $`l`$ steps including the ends. Assign $`\Delta v=1/5`$ in clockwise order on every step except the two incident to the target, and $`\Delta v=-(l-2)/10`$ on each of those. Start and finish with zero. Thus $`|v_j|\le N`$ and the tangential choice is independent of $`z`$.

On any affected side $`j,j+2`$, with missing coefficients set to zero, the squared length minus one is
```math
 \delta^2\big(2(v_{j+2}-v_j)-(y_j+y_{j+2})+(y_{j+2}-y_j)^2\big)+O_N(\delta^4).
```
Indeed the two projections of the radial normals on the oriented original side are $`\sin(\delta/2)`$ at its start and $`-\sin(\delta/2)`$ at its end. The tangents project by $`\cos(\delta/2)`$. The two projected displacements and the perpendicular difference give the formula by squaring. Away from targets the bracket is at least $`2/5-0.22`$. At a target it is at least
```math
 (4\sqrt N-0.22)^2-4\sqrt N-0.22-N/5>0.
```
All other vertex lower bounds except unaffected sides are strict by the old separations.

For each diameter involving a moved endpoint the decrease of length is $`\delta(y_j+y_{j+1})+O_N(\delta^3)`$, positive by the polytope and $`s`$. The radial projections here are $`\cos(\delta/4)`$ and tangent projections are $`O(\delta)`$. At distance three in diameter order the original deficit from $`D`$ is $`2\sin(\delta/4)`$ and the same expansion of the change holds with $`y_j+y_{j+3}\ge-0.2`$. For each larger fixed odd distance $`d`$ the original deficit is $`(d^2-1)\delta/16+O_d(\delta^3)`$ by the chord formula, and the same check applies. To see that no other pairs matter, represent each pair by an odd index difference $`1\le d\le k-2`$; its length is $`2R\cos(d\delta/4)`$ with $`R=(2\sin(\delta/2))^{-1}`$. The deficits are increasing in $`d`$. Choose one large fixed odd $`d`$ depending on $`N`$ with deficit larger than twice the maximum norm of a movement for all small $`\delta`$. This proves the upper checks uniformly for all $`z`$.

## 3. The linear system and its alternative

Allow completely free variables $`u_x`$ for $`x\in Y`$ and impose
```math
 (y-x)\cdot(u_x-u_y)\le g_{xy}
 \quad\text{for each pair with at least one endpoint in }Y. \tag{2}
```
If (2) is feasible for any $`z`$, all affected lower bounds are strict. Indeed the new squared distance is at least $`1+|u_x-u_y|^2`$, with the original strict distance retained if the displacements are equal.

For clarity, the moved interior sites remain inside the old polygon. If a segment from $`x`$ to $`x+u_x`$ meets its boundary at $`w=x+t u_x`$ with $`0<t\le1`$, choose a vertex $`p`$ of the old side with $`|p-w|\le1/2`$. By (2), writing $`b=\max_j|u_{p_j}|=o(1)`$ and $`d=|w-x|`$,
```math
 |w-p|^2\ge 1+d^2-2b(d+1/2)\ge1-b-b^2>1/4,
```
impossible. At the end the moved interior sites are separated from each old vertex by at least $`1-b`$. On a unit side their squared distances from its points are at least $`(1-b)^2-1/4`$, by interpolation. They are therefore at depth at least $`0.7`$ for small $`\delta`$, giving all upper bounds with slack even against outward movements. Only unchanged paths of vertex contacts remain. Peel these paths inside the old polygon, preserving the new strict inequalities, then contract as in [PROOF.md](PROOF.md). This contradicts minimality.

Consequently (2) and the polytope have no joint solution. Farkas separation gives weights as above with
```math
 G<\min_z \sum_{j\in I} F_{p_j}\cdot u_{p_j}.
```
Indeed the linear image of the polytope plus the linear space from interior movements and the nonnegative orthant is a closed polyhedron. Strictly separate the vector of $`g`$ values from it. Nonnegativity and interior equilibrium follow from the orthant and the space.

For the minimum, $`\min_z\sum h_j z_j=-\mathcal D_I(h)`$. Taking $`-1`$ on $`A`$, $`+1`$ on its neighbours and zero elsewhere gives one direction. Conversely, for $`0<t\le1`$ the indices with $`z_j\le-t`$ are independent and internal. Their neighbours have $`z_j\ge t`$. Integrate the resulting weighted count inequality over $`t`$. Also
```math
 \sum_{j\in I}|F_{p_j}|\le H_I/a+G
```
because every interior site has depth at least $`a`$ and $`|y-p_j|\le 1+g_{p_j y}`$. Substitution gives (1) before normalization, with factors $`H_I`$ on the two final error terms. The strict inequality implies $`H_I>0`$, so normalization is legal.


## 4. A consequence for two exact upper lattices

Use a sequence of these regular polygons, and look in both frames rooted at a diameter pair, with the side coordinate increasing in the clockwise order on both arcs. Assume the limits are a typical pair from a joint law stationary under advancing by one on both arcs. Suppose **each** satisfies the generic strip and absence-of-other-rows assumptions in §§1 and 7 of the currents note. We need no independence of the two limits. With the initial pair numbered $`0,1`$ and $`I`$ as above, for every sufficiently large fixed $`N`$ there are weights for the finite polygons with $`H_I=1`$ satisfying
```math
 \limsup_{D\to\infty}\left( G/\delta+\mathcal D_I(h)\right)\le C_*/\sqrt N. \tag{3}
```
Here $`C_*`$ is finite for this pair of samples. The order of the limits is essential.

To verify this, restrict the supremum in the finite version of the currents bound to weights normalized by $`H_I=1`$ with $`G\le10\sqrt N\,\delta`$. This includes those furnished by (1). For either frame take good cuts inside the middle three quarters of its interval, with collars inside $`I`$. The proof of §7 applies with the enlarged denominator $`H_I`$. Indeed the masses in the cut interval and its collars now sum to at most one, and all convergence and scalar estimates use only that upper bound. In particular they hold also if this sum tends to zero.

Use even targets $`r`$, pairing one site in each frame with the site of the same step number in the other frame. A positive fraction of the middle half of the step numbers are covered by blocks of length at most a sample-dependent fixed $`L`$ on **both** sides, for all sufficiently large fixed $`N`$. To see this, choose the uniform spacing of §1 separately on the two sides, and in each take the next good cut always skipping that spacing. The set of step numbers with no good cut between distances equal to this spacing and $`L/3`$ on either side has arbitrarily small upper density for large $`L`$, by the ergodic theorem as in §5. This gives the claim, ignoring bounded end distances. On the step numbers counted, the sum of the individual suprema of the loads is bounded above by $`L`$ times the constant of (1) of the currents note on each side, up to $`o_N(1)`$ as $`D\to\infty`$, since the loads in a block are nonnegative. Some pair thus has $`h_r+h_{r+1}\le C'/N`$ for **all** the restricted weights. Apply the proposition with this chosen pair to obtain (3).

One interpretation of $`\mathcal D_I`$ uses the two parity classes. Sending mass from the even class to the odd class on the edges of the path, with the vertex loads as capacities, can leave at most $`\mathcal D_I`$ plus the loads at the endpoints unmatched on the sending side. Indeed the maximum unmet demand is the maximum of $`h(A)-h(N(A))`$ over subsets of the sending side, by the finite max-flow min-cut theorem. Removing the two endpoints from such a subset costs at most their loads. Apply the same statement in reverse. In (3) mass may also be concentrated at an endpoint. The estimate alone gives no upper bound on such an endpoint load, and even an exactly matched system has not been excluded.
