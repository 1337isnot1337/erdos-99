> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/BEAM.md) · source SHA-256 `b32d4fb662639e5e423d97137d5f28f75ecf683d4a8b8dfdc7eb947a10e2b1e8`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A compressive equilibrium in a strip of bounded width

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Here and in [THIN.md](THIN.md) a strip runs from the wall towards infinity. It is unrelated to the horizontal region between two cuts in the currents note.

## 1. Setting and conclusion

Use a typical flat limit $`S`$ as in [TAIL.md](TAIL.md), with wall $`W=\mathbb Z\times\{0\}`$. Let $`d`$ be **any** of the upward unit directions of the triangular lattice $`\mathcal L`$ at infinity. Use orthonormal coordinates $`(X,t)`$ with $`t=d\cdot p`$ and $`X=b\cdot p`$ for a fixed perpendicular unit vector $`b`$. Write $`a=\sqrt3/2`$. Call the lines $`X=\alpha+ja`$, $`j\in\mathbb Z`$, through the lattice sites columns of $`\mathcal L`$. In each column the ideal times have spacing one, and modulo one they alternate by half a unit from one column to the next.

Give nonnegative finite weights $`\lambda_{pq}`$ to unit contacts, with no wall edges. Assume
```math
 F_p=\sum_q\lambda_{pq}(q-p)=0\quad(p\notin W),\qquad
 \sum_{p\in W}|F_p|>0 .
```
Assume every endpoint of every positive edge satisfies $`|X|\le B`$ for some finite $`B`$. Thus only finitely many wall sites are loaded. No stationarity, measurable choice or size estimate on the weights is required.

**Result.** At large $`t`$ there are outermost left and right columns carrying persistent sequences of consecutive unit contacts of direction tending to $`d`$. They can be the same column. If $`X_\ell,X_r`$ denote their ideal abscissas, their displacements in the transverse coordinate satisfy
```math
 X_{\rm left}-X_\ell\le0,\quad X_{\rm left}\ \text{nondecreasing},\qquad
 X_{\rm right}-X_r\ge0,\quad X_{\rm right}\ \text{nonincreasing}. \tag{1}
```
All four limits are the indicated lattice positions or differences. The full two-coordinate errors of the sites on these sequences tend to zero relative to their own ideal labels. In fact **every** site of $`S`$ in any fixed enlargement of the strip approaches $`\mathcal L`$ uniformly at large $`t`$, with the converse matching as well. Every sufficiently high positive edge has both endpoints in the range of columns from $`X_\ell`$ through $`X_r`$.

The total reaction at the wall is $`m d`$ for some $`m>0`$. By scaling we can take $`m=1`$. The sum of the normalized weights up to time $`T`$ is $`O(T)`$, with a constant allowed to depend on the particular loading.

## 2. Force and moments on transverse lines

Use the following almost sure properties for this direction and all fixed strip widths.

* At large $`t`$ the Delaunay edges in the strip approach the six signed ideal vectors uniformly, by [RAYS.md](RAYS.md). Slopes measurable in the invariant orientation are allowed there, and the finitely many choices here can be taken together. Every contact is Delaunay.
* Along arbitrarily high slabs with $`t`$ comparable to the slab height parameter the sites of the strip and the lattice agree up to $`o(1)`$ in both directions, by [PHASESTRIP.md](PHASESTRIP.md). To use that result, in the original coordinates $`y=t d_y+O_B(1)`$ and $`|x-(d_x/d_y)y|=O_{B,d_y}(1)`$. Only a subsequence of slabs is needed. Alternatively, use the longitudinal phase from the rays note for that component.

The set of positive edges reaches arbitrarily high times. A positive force from a wall vertex can be continued along strictly ascending positive contacts in the original height by equilibrium. Bounded height would give a bounded region in the strip and only finitely many sites. Above a fixed time all edges in the strip can be directed by increasing $`t`$ with increment at least $`0.4`$. Call an oriented step **axial** when close to $`d`$, and **diagonal** otherwise. The transverse slopes $`s=\Delta X/\Delta t`$ are uniformly $`o(1)`$ on high axial steps and approach $`\pm\sqrt3`$ on diagonal ones.

At a time not containing a vertex, write $`w_e=\lambda_e\Delta t`$ for each upward crossing of the time level, and let $`X_e(t)`$ be the interpolated transverse coordinate there. The sum $`\sum w_e=m`$ is constant and positive for all sufficiently high times. The sum $`\sum w_e s_e`$ is constant as well. Both follow from equilibrium at a vertex by comparing the sums before and after. These are finite sums by bounded width. The first moment $`\sum w_e X_e(t)`$ is continuous across vertices and has derivative $`\sum w_e s_e`$. It is bounded, so this derivative is zero. The vector sum across a high cut is thus $`m d`$. Summing the force equations below the cut gives the claimed wall reaction. The total weight bound follows by integration of the constant flux in time, since each high edge contributes $`\lambda_e(\Delta t)^2\ge0.16\lambda_e`$ over its time interval.

The second moment
```math
 M(t)=\sum w_e X_e(t)^2
```
is bounded, continuously differentiable and convex. Indeed at a vertex both the total weight $`w`$ and total transverse momentum $`ws`$ balance. Thus $`M''(t)=2\sum w_e s_e^2`$ between vertices without any jump in $`M'`$. As $`M`$ is bounded and convex on a terminal half-line, $`M'`$ increases to zero. Integrating twice gives
```math
 \int_{T}^\infty(t-T)\sum w_e s_e^2\,dt<\infty,\qquad
 \sum_{e\ {\rm diagonal},\ t_e>2T}t_e\lambda_e<\infty \tag{2}
```
for large fixed $`T`$, with $`t_e`$ the time of the lower endpoint. The last inequality follows from the uniform slope and step bounds on the diagonals.

## 3. Persistent sequences and lattice labels

At most one incoming and one outgoing axial step can occur at a high site, since two sites close to the same unit translate would violate separation. The positive axial edges therefore form disjoint sequences. At any vertex the jump of axial flux $`w`$ along its sequence, allowing zero at a missing edge, is bounded by the sum of the incident diagonal weights. The jump of axial momentum $`ws`$ has the same bound. This is just equilibrium in the two coordinates. By (2) the absolute jumps even with a factor of the time have finite sum over all high vertices.

At least one axial sequence goes on forever with positive limiting weight. Indeed the total flux across a late cut contributed by diagonals tends to zero. The axial sequences crossing that cut which end or have zero limiting flux contribute together at most twice the sum of the diagonal weights above the cut, up to allowing the one-unit overlap of incident edges. This tends to zero by (2), since one can sum their future absolute jumps. Sequences with positive limiting weight are called persistent. There are finitely many, since any finite collection of them crosses one common high cut and there is a uniform bound on the number crossing any cut by separation and width. After normalizing by $`m`$ their limiting weights sum to one.

Along each persistent sequence the transverse momentum tends to zero by the axial directions. Its absolute values are summable over the edges of the sequence, since each is bounded by the sum of the future absolute jumps and each jump is counted $`O_B(1+t)`$ times. The weights $`w`$ are bounded below on a sufficiently late part of that sequence. Thus the transverse increments are absolutely summable. The time increments differ summably from one by the unit length and positive axial direction. The sequence therefore approaches a single infinite arithmetic progression with step $`d`$. By the high slabs of agreement this progression is in $`\mathcal L`$.

From just one such sequence we obtain uniform matching to $`\mathcal L`$ at all high times in the strip or any fixed enlargement. To check this, choose a site of the persistent sequence at bounded distance from a proposed failing point. Translate by the corresponding ideal lattice site and take a local limit. The lattice orientation and all edge lengths are ideal there, since the width needed for any fixed neighbourhood is fixed. The full limiting triangulation is unit equilateral and contains the origin, so agrees with the translated reference lattice. For detail, vertices and edges on each bounded window admit convergent subsequences by separation, the bounded mesh size and finite possible adjacency lists for bounded point counts. The closed triangles cover the plane in the limit since every test point belongs to one of bounded diameter, and their interiors stay disjoint by nondegeneracy. Adjacent ideal faces propagate across edges. This contradicts failure for either sites or lattice positions. In particular we can use actual ideal labels throughout any fixed strip, uniquely at high times. Distinct persistent sequences belong to distinct columns by separation.

## 4. Removing columns with vanishing force

It remains possible so far that small positive loads run outside the persistent columns. We show that no such columns are needed at large times. There are only finitely many possible columns. Take the leftmost one with positive edges at arbitrarily high levels, of abscissa $`x_0`$. If it is not persistent, use the fixed vertical line $`X=c=x_0+a/4`$. High axial edges do not meet it. Every high crossing is diagonal, and on every such crossing the absolute slope is at least one.

Let $`m_-(t)`$ and $`P_-(t)`$ be the sums of $`w`$ and $`ws`$ on the part $`X<c`$ of a time level. These are constant between vertices and crossings of $`X=c`$, by the same balances as above. At a crossing the loss of $`P_-`$ is $`w|s|`$ irrespective of whether the edge enters or exits, and the absolute change in $`m_-`$ is $`w`$. Both quantities tend to zero at infinity by §3 if this column is not persistent. Consequently
```math
 P_-(t)=\sum_{\text{later crossings}}w|s|\ \ge\ m_-(t).
```
Take times halfway between consecutive ideal times of the column. On the part $`X<c`$ there is then no diagonal at all for sufficiently large times. Indeed the portion on that side of any diagonal has time length $`1/8+o(1)`$ from its endpoint at the column. Thus $`|P_-|\le o(1)m_-`$, so both sums are zero. The last display forbids any later crossing. Then $`m_-`$ remains zero, contradicting the choice of column. Reflection proves the same assertion on the right.

Finally take the cut $`X=c`$ for the leftmost persistent column itself. The limit of $`P_-`$ is zero, so $`P_-\ge0`$ by the crossing formula. At the halfway times just used there is only its one axial edge on the left, and hence its transverse slope is nonnegative. Every sufficiently high axial step of that column is sampled this way. Since the sequence converges to the prescribed column, its displacements are nonpositive. Reflect for the right column to obtain (1).
