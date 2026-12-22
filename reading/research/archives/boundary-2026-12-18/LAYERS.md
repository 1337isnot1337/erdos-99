> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/LAYERS.md) · source SHA-256 `38e11b38f02a55c33a44df3ce4464bcb184076e8671350431c3cacd4cdaf4d89`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Sharp thickness of a fixed number of layers

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This is a packing result with no prescribed rows, no requirement of global optimality and no minimum positive clearance. It uses the strip rigidity proof in [STRIP.md](STRIP.md).

## Theorem

Let convex polygons of unit sides have $`k\to\infty`$ vertices and, after scaling by diameter and centring, tend to a disk of radius $`1/2`$. Suppose the maximum turn tends to zero. Take any unit-separated packing in the polygon including its vertices. For a fixed integer $`m\ge1`$ let $`H_m`$ be the depth of the $`mk`$-th shallowest **interior** site, counted with multiplicity, with value infinity if there are fewer. Write
```math
 a=\sqrt3/2,\qquad q=\sqrt{2\pi/k},\qquad
 T_m=\frac{m(m+3)}2,\qquad B_m=\sqrt{aT_m}.
```
Then
```math
 \boxed{\liminf\frac{H_m-ma}{q}\ \ge B_m.} \tag{1}
```
This is sharp for regular polygons, even with every pair involving an interior site strictly separated. The sharpness construction only packs these layers. It does not realize the total population required at a global optimum.

Here is a version with losses. If the turns are $`O(1/k)`$ uniformly, for each fixed $`0<B<B_m`$ the number of interior sites at depth at most $`ma+Bq`$ is at most $`mk-\Omega(\sqrt k)`$. If only a lower bound $`\delta_i\ge c q^2`$ on the turns is known, with $`0<c\le1`$, the same conclusion holds for $`B<\sqrt c B_m`$. When every vertex is an endpoint of a diameter $`D`$, one may use any fixed $`c<1/2`$ eventually. Indeed the diameter direction gives $`2D\sin(\delta_i/2)\ge1`$ by summing the inequalities for the two neighbours, and $`k\sim\pi D`$ by perimeter continuity.

## 1. Control of the positional errors

It suffices to consider a fixed $`B>0`$ and sites at depth at most $`ma+Bq`$. For the first assertion keep exactly $`mk`$ of them if possible. For the losses assertion suppose along a subsequence that the shortfall $`r`$ is $`o(1/q)`$. The strip bound ensures the shortfall is nonnegative eventually. We use $`r=0`$ in the first assertion.

Call an index regular if the grid description of the strip note holds on a window of radius $`20m+20`$ with a sufficiently small fixed error tolerance $`\tau`$ depending only on $`m`$. There are at most $`O_{m,\tau}(r)`$ exceptional indices. On regular windows write
```math
 x_{j,i}=p_i+(j/2+t_{j,i})e_i+(ja+d_{j,i})n_i,\qquad 0\le j\le m.
```
The errors in row zero vanish. Overlapping listings agree in their common interior since different listed grid sites are separated in the limit, and the grid coordinates here refer to the very same index $`i`$. Put $`R_i=\max_j(|t_{j,i}|+|d_{j,i}|)`$ on regular indices and zero elsewhere. Take $`\tau`$ so small that $`\max R_i`$ is as small as needed below. Write $`\delta_i`$ for the turn from $`e_{i-1}`$ to $`e_i`$. For any fixed window length set $`\Delta_i`$ equal to the sum of the turns in that window about $`i`$. We may increase the fixed length a bounded number of times below. Throughout, $`\sum_i\Delta_i=O_m(1)`$ and $`\max_i\Delta_i=o(1)`$.

Here and below an estimate requiring adjacent rows or indices is used where the full indicated neighbourhood is regular. Put $`u_{j,i}=t_{j,i}/(2a)`$. Expanding the distances to the two parents in row $`j-1`$ gives
```math
 \begin{split}
 d_{j,i}+u_{j,i}&\ge d_{j-1,i}+u_{j-1,i}-O_m(R_i^2),\\
 d_{j,i}-u_{j,i}&\ge d_{j-1,i+1}-u_{j-1,i+1}
             -O_m(R_i^2+R_{i+1}^2+\Delta_i).
 \end{split} \tag{2}
```
Indeed the reference vectors from those parents are $`(1/2,a)`$ and $`(-1/2,a)`$ up to the indicated frame error. Also $`d_{m,i}\le Bq+O_m(\Delta_i)`$. For this last claim a closest boundary point has bounded arclength separation, so its segment lies within $`O_m(\Delta_i)`$ of the reference line. In a nearly straight unit chain the required window is bounded in terms of $`m`$.

Following each line of (2) down to the wall gives a lower bound of minus the accumulated errors on both combinations. This bounds both from above at row $`m`$ by twice the depth bound plus the errors. Follow each line up to row $`m`$ to bound the combinations throughout. Thus for fixed $`l`$ and $`C`$ chosen sufficiently large in terms of $`m,B`$,
```math
 R_i\le C\left(q+\Delta_i+\max_{|s-i|\le l}R_s^2\right)
```
when all indices required are regular. Choose $`\tau`$ to bound the last term with its coefficient by $`\frac12\max_{|s-i|\le l}R_s`$. Iteration on the entire cycle when $`r=0`$, or up to distance $`O_m(\log k)`$ from the exceptional indices otherwise, gives
```math
 R_i\le C' q+W_i,\qquad W_i\ge0,\quad \sum_iW_i=O(1),\quad \max_i W_i=o(1). \tag{3}
```
For example take $`W_i=C\sum_{b\ge0}2^{-b}\max_{|s-i|\le bl}\Delta_s`$. The summability follows from $`\sum_b2^{-b}(2bl+1)<\infty`$. For a finite iteration use $`\lceil2\log_2 k\rceil`$ steps so the remainder is $`o(q)`$, excluding all indices within $`l(\lceil2\log_2 k\rceil+3)`$ plus a fixed buffer of any exceptional one.

For $`r=0`$ let $`I`$ be the whole cycle. Otherwise trim a further $`O_m(\log k)`$ indices from the ends of each remaining interval, discarding short intervals as needed, so that the sum of $`W_i`$ at the retained endpoints and their two immediate neighbours on either side is $`o(1)`$. This is possible by choosing a cut minimizing that sum among $`\lceil\log k\rceil`$ possibilities at each end in disjoint portions, using the global sum bound in (3). Thus $`|I|=k-o(k)`$, and the sum of $`R_i`$ in these endpoint neighbourhoods is $`o(1)`$ since $`q r=o(1)`$. In either case over $`I`$ and its immediate neighbours,
```math
 \max R_i=o(1),\qquad \sum R_i^2=O(1).
```
The sums of the error bounds in (2) are $`O(1)`$. Following the two diagonals to the wall as above shows $`\sum (d_{j,i})_-=O(1)`$ for each fixed row, where $`z_-=\max(-z,0)`$. These estimates use the buffers just described, with fixed sizes increased if needed.

## 2. The curvature contribution

Sum on $`i\in I`$, ignoring or including single crossing steps at the interval ends at a cost $`o(1)`$ in all quadratic sums and sums of first differences of errors. Use steps from $`i`$ to $`i+1`$. Let
```math
 E_j=\tfrac12\sum_{i\in I}(d_{j,i+1}-d_{j,i})^2,\qquad
 Q_j=\sum_{i\in I}d_{j,i}^2,\qquad
 A_I=\sum_{i\in I}\delta_{i+1}.
```
The two step components in the frame of side $`i`$ are
```math
 1+\Delta t-ja\delta_{i+1}+O_m(\delta_{i+1}^2+\delta_{i+1}R_{i+1}),
 \qquad \Delta d+O_m(\delta_{i+1}),
```
where here $`\Delta t,\Delta d`$ denote successive differences within row $`j`$. Separation first gives
$`\Delta t\ge-O_m((\Delta d)^2+\delta_{i+1})`$ by taking a square root. The sum of negative parts is bounded, and the sum of signed differences is $`o(1)`$ by the endpoint choice. Hence $`\sum|\Delta t|=O(1)`$ and $`\sum(\Delta t)^2=o(1)`$. Summing the squared-distance inequalities, all remaining errors tend to zero since $`\sum\delta_i=2\pi`$ and both the turns and $`R_i`$ tend uniformly to zero on the retained windows. We obtain
```math
 E_j\ge ja A_I-o(1). \tag{4}
```

## 3. A product of the two diagonal inequalities

With row $`j`$ fixed write $`d_i=d_{j,i}`$ and $`b_i=u_{j,i}-u_{j-1,i}`$. Both $`d_i+b_i`$ and $`d_{i-1}-b_{i-1}`$ are at least $`d_{j-1,i}`$ up to errors whose absolute sum is $`O(1)`$. This follows from (2) since $`\sum |\Delta u_{j-1}|=O(1)`$. The negative part of $`d_{j-1,i}`$ also has bounded sum. All factors tend uniformly to zero, so
```math
 \sum_{i\in I}(d_i+b_i)(d_{i-1}-b_{i-1})\ge Q_{j-1}-o(1).
```
For instance replace both factors by their maximum with $`(d_{j-1,i})_+`$, with total replacement error $`O(1)`$ in the factors and hence $`o(1)`$ in the products.

Expanding, the two mixed sums cancel up to $`o(1)`$, by shifting indices to take differences of $`b`$ and using $`\sum |\Delta b|=O(1)`$. The last sum is $`-\sum b_i^2+o(1)`$ for the same reason. Therefore
```math
 Q_j\ge Q_{j-1}+E_j+\sum_{i\in I} b_i^2-o(1). \tag{5}
```
The squared tangential differences enter with a **positive** sign. No rate of convergence of the initial grid description was assumed.

Finally $`d_i=d_{m,i}`$ may be clipped to $`[0,Bq]`$ with total absolute change $`O(1)`$ by the depth estimate and the negative-part bound. This costs $`o(1)`$ in $`Q_m,E_m`$. On the clipped interval
```math
 (Bq)^2-x^2-y^2+xy=(Bq-x)(Bq-y)+x(Bq-x)+y(Bq-y)\ge0.
```
Consequently $`Q_m+E_m\le k B^2q^2+o(1)`$. Adding (4) and (5) gives
```math
 2\pi B^2\ge a T_m A_I+
 \sum_{j=1}^m\sum_{i\in I}(u_{j,i}-u_{j-1,i})^2-o(1). \tag{6}
```
For the whole cycle $`A_I=2\pi`$. When $`\delta_i=O(1/k)`$ it is $`2\pi-o(1)`$, and under the lower turn bound it is at least $`2\pi c-o(1)`$. These prove (1) and the losses assertions by contradiction along any putative failing subsequence.

## 4. Sharpness

Let $`K`$ be regular with turn $`q^2`$. There is a binary pattern of period $`T_m`$. For each $`l=1,\ldots,m`$ reserve $`m-l+2`$ consecutive positions, starting at $`b_l=\sum_{s<l}(m-s+2)`$. In row $`j\ge l`$ mark the interval
```math
 [r_l-(j-l),r_l],\qquad r_l=b_l+m-l .
```
Do this in each of $`P=\lfloor k/T_m\rfloor`$ full periods. The unused tail and unmarked positions are low. In row $`j`$ there are $`Pj`$ high intervals separated by at least one low position, each extending by one to the left per row after it first appears. Every child of a high site is high.

Put $`L=B_m+\sqrt q`$, set $`h_{j,i}=j\sqrt q+L\,1_{\rm high}`$, and take $`d_{j,i}=qh_{j,i}`$. Starting at zero choose offsets by
```math
 t_{j,i+1}-t_{j,i}=q^2\left[ja-\tfrac12(h_{j,i+1}-h_{j,i})^2+\xi_j\right],
 \qquad \xi_j=PjL^2/k-ja.
```
The sum of increments is exactly zero. Each $`t`$ is $`O_m(q^2)`$ since each full period followed by another full period has unscaled sum $`O_m(1/k)`$ and at most $`2T_m`$ final steps remain. In row $`m`$ with a nonempty tail the low-to-high transition at the end occurs on the last step of that tail, as in the displayed recurrence. We have $`\xi_j\ge c_m\sqrt q`$ eventually. Thus horizontal squared distances exceed one by $`2q^2\xi_j+O_m(q^3)>0`$. Diagonal squared distances exceed one by at least $`2a q\sqrt q-O_m(q^2)>0`$ by the inheritance rule. All other pairs outside the boundary sides have limiting local distances at least $`\sqrt3`$ or go to infinity by the near-circle geometry. Every interior site is inside and has depth at most $`ma+q(B_m+o(1))`$ by its reference supporting line. This proves sharpness.

For a numerical check and the finite binary patterns see [layers_check.py](../../../../research/archives/boundary-2026-12-18/layers_check.py). The asymptotic estimates are proved above, independently of the computations.
