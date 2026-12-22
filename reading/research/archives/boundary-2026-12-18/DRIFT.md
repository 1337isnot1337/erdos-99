> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/DRIFT.md) · source SHA-256 `449a311dbc3cceb54f4b8b0b62e2b14eb3e1ad05f15f75c35d77a665d9127396`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Joint changes of height with tangential drift

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This treats a wider range of tangential displacements than [ROW.md](ROW.md). It needs bounded errors at the square-root scale in the normal direction, and a longer arc. Neither note proves that an arbitrary putative optimizer contains the requisite array.

## 1. Statement

Take the polygon setting of [PROOF.md](PROOF.md), with all interior distances strict, every vertex diametral, turns tending uniformly to zero and $`D\to\infty`$. Write $`q=D^{-1/2}`$, $`a=\sqrt3/2`$, $`e_i=p_{i+1}-p_i`$, and $`n_i`$ the positive quarter-turn of $`e_i`$.

**Theorem.** In a sequence of global diameter minimizers there cannot be arcs of at least $`c_0/q`$ consecutive sides satisfying the following assumptions with fixed $`c_0,c,C>0`$.

* $`c q^2\le\delta_i\le C q^2`$ along the arcs.
* For each fixed $`j\ge1`$, for all sufficiently large members, there is an array of distinct interior sites on these arcs,
```math
 x_{j,i}=p_i+(j/2+t_{j,i})e_i+(ja+q h_{j,i})n_i,\qquad
 |h_{j,i}|\le B_j,\qquad \sup_i|t_{j,i}|=o(q). \tag{1}
```
The constants $`B_j<\infty`$ may depend arbitrarily on $`j`$. No bound is imposed on how $`t`$ changes between consecutive sites, and no uniform amount of strict clearance is assumed.

For a whole cycle one can drop the tangential error hypothesis on the **first** row and just require $`t_{1,i}=o(1)`$ uniformly. We show below that $`t_{1,i}=O(q^2)`$ follows. More generally on a subarc the same conclusion holds after trimming the two ends by $`O(1/q)`$ steps in this variant, which suffices if the initial length divided by $`1/q`$ tends to infinity.

## 2. The first row and a limit of long blocks

Every vertex must have a blocker of its reflection, as proved in [PROOF.md](PROOF.md). In the interior of the arc such a blocker is one of the two incident row-1 sites by the local straight-chain limit. Assign one to each vertex. A row-1 site not used by either endpoint is called unused here. Drop a fixed number of end sites whenever needed in the following estimates.

Write $`d_i=q h_{1,i}`$, $`t_i=t_{1,i}`$. We have $`0\le d_i=O(q)`$, $`|t_i|=O(q)`$ by the vertex distances. The row spacing formula from the same note gives
```math
 t_i-t_{i-1}=a\delta_i+g_i-\tfrac12(d_i-d_{i-1})^2
 +O(q(\delta_i+(d_i-d_{i-1})^2)),\qquad
 g_i=|x_{1,i}-x_{1,i-1}|-1\ge0 .
 \tag{2}
```
In particular the downward step is bounded by $`O(q^2)`$. At a used site
```math
 d_i=\sqrt{1-(1/2-|t_i|)^2}-a+O(q^2)
```
because at least one endpoint is within $`1+O(q^2)`$. On two consecutive used sites, $`|d_i-d_{i-1}|\le C_1(|t_i-t_{i-1}|+q^2)`$. Substituting in (2) shows $`t_i-t_{i-1}\ge ac q^2/2`$ for all sufficiently small $`q`$. Indeed if the increment were smaller the downward bound would make it $`O(q^2)`$, giving a contradiction.

For unused $`i`$, site $`i-1`$ blocks vertex $`i`$, while site $`i+1`$ blocks vertex $`i+1`$. Squaring distances gives $`t_{i-1}\ge-O(q^2)`$ and $`t_{i+1}\le O(q^2)`$. Thus all three offsets have magnitude $`O(q^2)`$. On a cycle there must be some unused site, and the drift between successive unused sites now bounds **all** offsets by $`O(q^2)`$. On an arc the end runs of used sites have length $`o(1/q)`$ by (1), or $`O(1/q)`$ under the alternative first-row assumption. Trim these. We still have length at least a fixed positive multiple of $`1/q`$.

Put $`b_i=\delta_i/q^2`$. For any fixed row $`j`$ the horizontal spacing test gives, uniformly on the trimmed arc,
```math
 \frac{t_{j,i+1}-t_{j,i}}{q^2}
 +\tfrac12(h_{j,i+1}-h_{j,i})^2-ja b_{i+1}\ge-o(1).
 \tag{3}
```
Indeed in the frame at $`i`$ the tangential step is $`1+t_{j,i+1}-t_{j,i}-ja\delta_{i+1}+O_j(q^3)`$, and the normal step is $`q(h_{j,i+1}-h_{j,i})+O_j(q^2)`$. The squared difference of tangential errors is $`o(q^2)`$. For a diagonal to the previous row, the squared excess over 1 is $`2a q`$ times child height minus parent height, up to $`o(q)`$. Row 0 has height zero.

Since $`t_{1,i}=O(q^2)`$, (3) implies that for some fixed integer $`p`$ and $`d>0`$ every $`p`$ consecutive sites of row 1 have a height at least $`2d`$. Otherwise the sum of the half squared differences on such an interval could be made smaller than $`ac(p-1)/2`$, whereas the endpoint offset term is bounded independently of $`p`$. In fact (3) gives a positive lower bound for the mean squared differences on all sufficiently long fixed intervals. Propagation up the diagonals gives height at least $`d`$ at every site in each fixed row $`j\ge p`$, away from the ends for sufficiently small $`q`$.

Choose central blocks of length $`L\to\infty`$ with
```math
 Lq\to0,\qquad \max_i |t_{j,i}|=o(Lq^2)\ \text{for each fixed }j. \tag{4}
```
Such a diagonal choice follows from (1), by letting $`Lq`$ tend to zero sufficiently slowly. Extend each array arbitrarily within the height bounds outside the arc and on rows not yet present. Take a weak subsequential limit $`\mu`$ of the empirical laws of $`(b,h)`$ seen from a uniform index of the block. The ambient countable product of compact intervals is compact metrizable, and the limit is shift invariant since the block lengths diverge. Almost surely, for all indices,
```math
 h_{0,i}=0,\qquad h_{j,i}\ge\max(h_{j-1,i},h_{j-1,i+1}),
 \qquad h_{j,i}\ge d\quad(j\ge p).
 \tag{5}
```
Let $`\mathcal E_j(h)=\tfrac12\mathbb E_\mu(h_{j,1}-h_{j,0})^2`$ and $`\bar b=\mathbb E_\mu b_0\ge c`$. By (3), (4) and telescoping,
```math
 \mathcal E_j(h)\ge ja\bar b\quad(j\ge1). \tag{6}
```
No ergodicity is required. In particular one cannot assume (6) holds on each subpopulation of arcs.

## 3. Realizing simultaneous gains

Fix $`m\ge p`$. A competing height array is a measurable shift-equivariant function of the limiting data. It replaces rows 1 through $`m`$ by $`H`$ satisfying the order inequalities of (5) with the two fixed rows 0 and $`m+1`$. The lower bound $`d`$ is **not** required of a competitor. Take the convex hull of the attainable vectors of energies on rows 1 through $`m`$, so finite mixtures are allowed.

**Claim.** If a vector has all its entries strictly greater than the respective $`\mathcal E_j(h)`$, the given packings cannot be global minimizers.

First the functions defining the height arrays can be taken continuous with finite windows, up to arbitrarily small errors in the energies. For each of the finitely many origin coordinates approximate its bounded measurable function in $`L^1(\mu)`$ by a continuous function depending on finitely many coordinates. This is possible by regularity on a compact metric space and uniform approximation of continuous functions by cylinder functions. Clip to the interval $`[0,B_{m+1}]`$. Extend by shifts to get raw requests $`W_{j,i}`$. Starting with the fixed top $`H_{m+1,i}=\max(0,h_{m+1,i})`$, set
```math
 H_{j,i}=\min(W_{j,i},H_{j+1,i},H_{j+1,i-1})
 \quad(j=m,m-1,\ldots,1).
 \tag{7}
```
The competitor itself is fixed by this operation. The error at each site is bounded by the sum of the input errors in a fixed finite cone, so the $`L^1`$ error can be made arbitrarily small by stationarity. The energies are continuous in this approximation by boundedness. Keep the strict gains. The block averages of the energies of these continuous rules evaluated on the original arrays now converge to their limiting expectations. The actual fixed top is positive throughout the block for small $`q`$.

For a finite mixture, divide the block into subintervals of a fixed length $`B`$ and choose an independent rule per subinterval according to the mixture probabilities. Use these raw requests together in (7). The $`O_m(1)`$ steps near each interface and the last incomplete subinterval can change the averages by only $`O_m(1/B+B/L)`$ because the requests are bounded and (7) looks only a bounded distance across an interface. On the other steps, the sums on different subintervals are independent and bounded by $`O_m(B)`$, with total variance $`O_m(LB)`$. Choose $`B`$ large and then $`L`$ large. Chebyshev's inequality for all $`m`$ sums gives a deterministic choice with every mean gain bounded below by a positive constant. This also explains why separate good subsequences for the different rows would be insufficient.

Choose endpoints $`l,r`$ within $`p`$ sites of the block ends at which the original first-row height is at least $`2d`$. Move exactly the indices
```math
 I_j=[l,r-j+1]\cap\mathbb Z,\qquad 1\le j\le m .
```
Every parent of a changed site in the preceding row is changed too, except for the wall. Fixed children of changed sites are either in the top row, or on the two sides of the patch, where they descend from one of the two chosen endpoints. They therefore have original heights at least $`d`$ by the diagonal inequalities up to $`o(1)`$. To ensure compatibility with these fixed children, use their actual heights in the descending construction (7) at the sides as well. This changes only $`O_m(1)`$ sites. Interpolate a sufficiently small fixed fraction toward a constant assignment $`0<s_1<\cdots<s_m<d`$ on the changed sites. We retain strict mean gains and get uniformly positive height gaps on every affected diagonal, including at the sides and the fixed top.

In row $`j`$ count the steps from the fixed index $`l-1`$ through the fixed index $`r-j+2`$, including both crossing steps. Let $`A`$ and $`Z`$ denote these two indices. Use the final heights on changed sites and the old ones on the rest. The mean $`\xi_j`$ of
```math
 \tfrac12(H_{j,i+1}-H_{j,i})^2-ja b_{i+1}
 + (t_{j,i+1}-t_{j,i})/q^2\qquad (A\le i<Z)
```
is bounded below by a positive constant, by (4), (6), the strict mean gains and bounded end costs for the heights. Set the new tangential offsets starting from $`t_{j,A}`$ by prescribing increments
```math
 q^2\left[ja b_{i+1}-\tfrac12(H_{j,i+1}-H_{j,i})^2+\xi_j\right].
```
The final value is exactly $`t_{j,Z}`$. All new offsets are $`O_m(Lq^2)=o(q)`$. By the expansions in §2 this gives strictly positive squared excess of order at least $`q^2`$ horizontally and $`q`$ diagonally, uniformly over the patch. The six-neighbour and reflection arguments in [ROW.md](ROW.md) apply unchanged. They are uniform here since any sequence of potential interfering pairs would have the same local straight-lattice limit. In particular, at a vertex with both incident row-1 sites changed in the middle of the block we can now clear the reflection. This proves the claim.

## 4. Weights cannot escape to infinity

Suppose the claim never applies. The convex hull for rows through $`m`$ contains the original energy vector and misses its translate by the open positive orthant. Separation in $`\mathbb R^m`$ gives a nonzero vector $`\lambda^{(m)}\ge0`$ such that the original array maximizes the weighted sum of energies. Choose $`p\ge2`$ in §2.


Allow local rules to depend additionally on independent fair bits attached to sites of the horizontal index line. All approximation and realization in §3 hold with these inputs. Continuous finite-window rules have continuous conditional expected energies depending on a finite data window. The variance estimate holds on independent blocks by generating the bits within each block independently and ignoring a fixed number of end steps. Equivalently each random finite-window rule can be evaluated with a fresh independent string per block and a fixed amount of padding. Use the convex hull and separation for this enlarged class from the outset.

For $`p\le j\le m`$ lower all rows $`k<j`$ by $`d`$, truncating at zero. Use one independent bit $`Z_i`$ per index, replacing row $`j`$ by $`h_{j,i}-d Z_i`$ after lowering the rows below. This respects (5)'s vertical order by the original lower bound at $`j`$, and raises the expected energy of this row by $`d^2/4`$. All lower rows with $`k\ge p`$ only translate, so their energies do not change. The loss on each $`k<p`$ is at most its original energy. Consequently
```math
 \lambda^{(m)}_j\, d^2/4
 \le\sum_{k<p}\lambda^{(m)}_k\mathcal E_k(h).
```
The sum of the first $`p-1`$ weights is positive, and we normalize it to 1. All weights are now bounded independently of $`m`$. Passing to a diagonal subsequence gives bounded nonnegative weights $`\lambda_j`$ with $`\sum_{k<p}\lambda_k=1`$. Every modification confined to finitely many rows satisfies
```math
 \sum_j\lambda_j(\mathcal E_j(H)-\mathcal E_j(h))\le0. \tag{8}
```
Indeed for all larger $`m`$ it was one of the admissible modifications. In (8) the sum has finite support.

## 5. Opposite changes of height

Let $`r<p`$ be the first positive weight. Take $`M>2\max_{1\le j<p}B_j`$ positive and let
```math
 A=\{\sup_{j,i} h_{j,i}> M\}.
```
This event is shift invariant and has positive measure by (6), since otherwise all energies would be bounded by $`M^2/2`$. Almost surely on $`A`$ there is a fixed row (depending on the sample) with sites of height greater than $`M`$ arbitrarily far in both directions. Indeed the event of a last such site at any particular index in a given row has probability zero, by stationarity and disjointness of its translates. This applies to first sites as well.

The energy in row $`r`$ on this event is positive,
```math
 \mathbb E_\mu[1_A(h_{r,1}-h_{r,0})^2]>0. \tag{9}
```
If it vanished, this row would be constant in the horizontal direction almost surely on $`A`$, by stationarity. Its constant would be at least $`2d`$ by (5) and the row-1 property of §2. On $`A`$ set the lower rows to zero and subtract $`dZ_i`$ in row $`r`$ with independent fair bits. Outside $`A`$ leave everything unchanged. This is admissible and violates (8) since the weights below $`r`$ vanish.

Use the nonnegative function $`f(s)=\tfrac12\min(s,(M-s)_+)`$ for $`s\ge0`$. Both $`F_\pm(s)=s\pm f(s)`$ are increasing, fix zero and are the identity on $`[M,\infty)`$. All changes below are made on $`A`$ only. For a cutoff $`J`$ we can use $`F_-`$ on rows 1 through $`J`$, leaving the top row $`J+1`$ and everything above it fixed. To use $`F_+`$ set
```math
 H^{(J)}_{j,i}=
 \min\left(F_+(h_{j,i}),\
       \min_{i-(J+1-j)\le s\le i} h_{J+1,s}\right),
 \qquad 1\le j\le J .
 \tag{10}
```
Each child has a subset of its parent's descendants, so (10) preserves order. It never lowers a height. For fixed $`j,i`$, on $`A`$ it eventually equals $`F_+(h_{j,i})`$. In fact choose two sites above $`M`$ in the same row, one far enough to the left and one far enough to the right of $`i`$. Their descendant intervals grow one step to the left per row, eventually overlap, and cover the entire interval in (10) for all large $`J`$.

We justify passage to the infinite sum in (8). Write $`\tilde h=h\wedge M`$. By stationarity and (5),
```math
 \sum_{j\ge1}\mathbb E |\tilde h_{j,1}-\tilde h_{j,0}|
 \le 2\sum_{j\ge1}(\mathbb E\tilde h_{j+1,0}-\mathbb E\tilde h_{j,0})
 \le 2M. \tag{11}
```
Consider the change in a half squared difference along one edge with original heights $`s,t`$. For the minus sign, when both heights are at most $`M`$ the absolute change is bounded by a constant times $`M|\tilde s-\tilde t|`$. When both are at least $`M`$ it vanishes. For $`s<M<t`$ it is
```math
 (t-s)f(s)+\tfrac12 f(s)^2\ge0 . \tag{12}
```
The other mixed order is symmetric. By (11) and bounded weights, the negative terms are summable in expected weighted magnitude. The partial sums of the signed expected weighted changes are nonpositive by (8) for every $`J`$. Thus the positive terms on $`A`$ are summable as well, including (12).

For the clipped plus sign, both low endpoints move by amounts in $`[0,M]`$. Its negative part in this case is at most $`\tfrac12(s-t)^2\le M|\tilde s-\tilde t|/2`$. On a mixed edge the higher endpoint is fixed and the lower increases by at most $`f(s)`$, so any loss is at most $`(t-s)f(s)`$ in the order of (12). This gives an integrable lower bound for all $`J`$ on the product of the row index and probability space, including the weights and the restriction to $`A`$. Fatou's lemma, with change zero above $`J`$, gives the plus-sign inequality in the limit. The minus-sign limit is absolutely integrable by the preceding paragraph.

Adding the two inequalities eliminates the linear terms, leaving
```math
 0\ge\sum_{j\ge1}\lambda_j\mathbb E
 \left[1_A(f(h_{j,1})-f(h_{j,0}))^2\right].
```
Every term is nonnegative and the $`r`$ term is strictly positive by (9) since $`f(s)=s/2`$ on row $`r`$. This proves that a finite simultaneous gain exists, a contradiction by §3. The proof does not require a lower bound on the fraction of the original arc in $`A`$ independent of the height bounds.
