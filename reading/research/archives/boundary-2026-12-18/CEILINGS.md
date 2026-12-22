> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/CEILINGS.md) · source SHA-256 `b8c13633e187993489844482576c05356048f75ad0c3a00c820abe9f7394d15e`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Testing the first row against arbitrary deeper points

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This gives a necessary condition on a **single** complete row. The points beyond it need not form rows or have any prescribed contacts.

## Hypotheses and test

Use the polygon hypotheses of [DRIFT.md](DRIFT.md). Assume the turns satisfy $`c/D\le\delta_i\le C/D`$ and the row
```math
 x_i=o_i+t_i e_i+q h_i n_i,\qquad
 o_i=p_i+e_i/2+a n_i,\quad a=\sqrt3/2,\quad q=D^{-1/2}
```
has $`t_i=o(1)`$ and $`0\le h_i\le B`$ throughout the cycle, with distinct sites. By the first-row argument of §2 there, $`|t_i|\le B_0 q^2`$ with a fixed $`B_0`$. Write $`Z=Y\setminus\{x_i\}`$. Define the room above an equilateral position by
```math
 r_i=\min_{z\in Z}(|z-o_i|-1).
```
It is a signed distance margin from the fixed deeper points, with an empty minimum taken as infinity. To measure vertical room more precisely, fix $`M>B+1`$ and set
```math
 C_i=\min\left(M,\
 \min_{\substack{z\in Z\\ |z-o_i|\le1+2Mq}}
 \frac{(|z-o_i|^2-1)_+}{2q\,(z-o_i)\cdot n_i}\right).
 \tag{1}
```
Here $`s_+=\max(0,s)`$ and the same empty-minimum convention applies.

For an interval $`I=[l,r]`$ of $`m\ge2`$ consecutive sites, keep the exterior heights $`H_{l-1}=h_{l-1}`$ and $`H_{r+1}=h_{r+1}`$. Put
```math
 E^*_I=\max_{0\le H_i\le C_i,\ i\in I}
 \frac12\sum_{i=l-1}^r(H_{i+1}-H_i)^2 .
```

**Theorem.** There is a constant $`K`$ depending only on $`c,C,B,B_0,M`$ such that for all sufficiently large members of a globally minimizing sequence, whenever
```math
 m q\le 1/K,\qquad C_i\ge K m q \quad(i\in I),
```
one has
```math
 E^*_I \le \sum_{i=l} ^{r+1}\frac{a\delta_i}{q^2}
  +\frac{t_{l-1}-t_{r+1}}{q^2}+K m^2 q.
 \tag{2}
```
Here $`\delta_i`$ is the turn from $`e_{i-1}`$ to $`e_i`$. The fixed endpoints in the maximum are essential.

The maximum is attained using only $`0`$ and $`C_i`$ at each site. To compute it start with value zero at $`h_{l-1}`$. To each next permitted height $`v`$ assign the largest of the preceding values at $`u`$ plus $`(v-u)^2/2`$. At the last step allow only $`h_{r+1}`$. This uses a bounded number of operations per site. The assertion follows by convexity in each variable separately, followed by induction over the interval.

Two consequences hold uniformly.

* On such an interval the sum of lateral gaps $`\sum_{i=l}^{r+1}(|x_i-x_{i-1}|-1)`$ is $`O(m^2 q^3)`$. The true scaled heights, clipped to the box if necessary, attain the maximum within $`O(m^2 q)`$.
* There are constants $`C_1,C_2`$ such that if $`r_j>C_1 q`$ then both $`r_{j-1}`$ and $`r_{j+1}`$ are at most $`C_2 q^2`$. Thus a site without a close obstacle on the scale $`1/\sqrt D`$ has two neighbours with obstacles on the scale $`1/D`$.

## Proof

If $`z\in Z`$ is within $`1+2Mq`$ of $`o_i`$, its projection $`v=(z-o_i)\cdot n_i`$ satisfies $`v\ge a-o(1)`$ uniformly. In a limiting frame centred at $`o_i`$, the three row sites tend to $`(-1,0),(0,0),(1,0)`$. A limiting candidate has norm 1 by separation, and its horizontal component has magnitude at most $`1/2`$ by separation from the two flanking sites. Its vertical component is nonnegative, because the interior points have depth at least $`a`$ from the supporting line. This proves the assertion. Expanding $`|z-x_i|^2`$ now shows
```math
 h_i\le C_i+O(q),\qquad r_i\ge-O(q^2).
 \tag{3}
```
All constants in this proof are independent of the interval and diameter.

Take a maximizing choice $`H_i`$. We will move the selected sites to
```math
 o_i+t'_i e_i+q H'_i n_i,\qquad |t'_i|\le K_1 m q^2 .
```
Here $`K_1`$ depends only on $`B,B_0,C,M`$ and can be fixed in advance as below. Choose $`K_2`$ large compared with $`K_1+1`$ and clip the new heights to $`[K_2 m q,C_i-K_2 m q]`$. This is possible if $`K\ge2K_2`$. It costs at most $`O(m^2 q)`$ in energy since all heights are bounded. At either endpoint of a changed side the squared distance to the new point is at least
```math
 1+2a q H'_i-|t'_i| .
```
Choose $`K_2`$ so that this also gives strict distance greater than one from the reflections of both endpoints, since each reflection moves by at most $`Cq^2`$. For a fixed deeper point in (1), the positive lower cutoff on $`C_i`$ ensures the numerator before taking the positive part is positive. Its squared distance from the new point minus 1 is at least
```math
 2q v(C_i-H'_i)-2|t'_i|\,|z-o_i|.
```
This is strictly positive for $`K_2`$ sufficiently large. Sites outside (1) stay clear since the total displacement from $`o_i`$ is at most $`Mq+K_1 m q^2<2Mq`$ if $`K`$ is sufficiently large. There are no other possible conflicts except consecutive row sites. This follows from the local straight-chain limit, since the displacements are $`O(q)`$.

If (2) fails for sufficiently large $`K`$, the adjusted energy exceeds the first two terms of (2) by more than $`K m^2 q/2`$. Keep the offsets at $`l-1,r+1`$ fixed and set
```math
 t'_i-t'_{i-1}=a\delta_i-\frac{q^2}2(H'_i-H'_{i-1})^2+\xi q^2,\qquad l\le i\le r+1.
```
Choose $`\xi`$ to hit the fixed right endpoint exactly. It exceeds $`K m^2 q/(2(m+1))`$ and is bounded in magnitude by a constant depending only on $`C,B,B_0,M`$. This proves the promised offset bound by taking $`K_1`$ sufficiently large before choosing $`K_2`$ and $`K`$. Direct expansion as in §2 of [DRIFT.md](DRIFT.md) gives
```math
 \frac{|x'_i-x'_{i-1}|^2-1}2=\xi q^2+O(q^3)
```
uniformly. Indeed the increments of $`t'`$ are $`O(q^2)`$ and the offsets themselves are $`O(q)`$, so that their rotation through angle $`O(q^2)`$ contributes only $`O(q^3)`$. All these row distances are strict. At the vertex common to two consecutive changed sites every reflection blocker has been cleared. No other site can interfere there since the two row sites converge to the endpoints of the arc of candidate blockers. The path argument in [PROOF.md](PROOF.md) yields a contradiction.

For the first consequence, inserting the original heights, clipped by (3), loses at most $`O(mq)`$ in energy. Apply the original spacing expansion and sum. It gives the first two terms of (2) plus the sum of lateral gaps divided by $`q^2`$, up to $`O(mq)`$. This proves both estimates.

For the second, fix $`M`$ so large that $`M^2/2>3a C+2B_0+1`$. If $`r_j>2M q`$, then $`C_j=M`$. Each two-site interval containing $`j`$ has maximum energy at least $`M^2/2`$, by taking $`M`$ at $`j`$ and zero at the other site. For large $`D`$ this contradicts (2) if the other cap is at least $`2Kq`$. Thus each adjacent cap is less than $`2Kq`$. In (1) this implies that some fixed deeper point has distance at most $`1+O(q^2)`$ from the relevant tip, proving the result.

## A sideways movement and a count without a prescribed second row

For $`q\le s=o(1)`$ call $`z\in Z`$ a support for site $`i`$ at tolerance $`s`$ if $`|z-o_i|\le1+s`$. For all sufficiently large members a point supports at most two sites, and these are consecutive. Indeed every supported site sees it at height at least $`a-o(1)`$ above the tip and with horizontal component of magnitude at most $`1/2+o(1)`$. Tips within bounded distance correspond to a bounded number of steps, so the local straight-chain limit proves the assertion.

**Lemma.** For a sufficiently large fixed $`R`$ the following holds uniformly for $`q\le s=o(1)`$. If $`r_j>R\sqrt s`$, a point supporting $`j-1`$ at tolerance $`s`$ cannot support any other site at that tolerance. The same conclusion holds for $`j+1`$.

Suppose to the contrary that $`z`$ supports $`j-2,j-1`$. Use the frame of side $`j-1`$ with origin $`o_{j-1}`$. The coordinate of $`o_{j-2}`$ is $`(-1,0)+O(q^2)`$ and that of $`o_j`$ is $`(1,0)+O(q^2)`$. By (3) and the two upper bounds on distance, subtracting squares gives
```math
 z=(-1/2,a)+O(s).
```
Let $`A`$ be a large fixed number. Apart from $`z`$ there is no member of $`Z`$ within $`1+3As`$ of $`o_{j-1}`$. Indeed, another such point has norm $`1+O_A(s)`$ and horizontal component in $`[-1/2-O_A(s),1/2+O_A(s)]`$ by separation from the two neighbouring row sites, which are within $`O(q)`$ of their tips. Its vertical component is positive. By separation from $`z`$ the angular separation must be at least $`\pi/3-O_A(s)`$ by the cosine rule. Thus it is at $`(1/2,a)+O_A(s)`$, within $`1+O_A(s)`$ of $`o_j`$, a contradiction.

Replace sites $`j-1,j`$ by
```math
 x'_{j-1}=o_{j-1}+As(e_{j-1}+n_{j-1}/(2a)),\qquad
 x'_j=o_j+T\sqrt s\, n_j.
```
Choose $`A`$ first, $`T^2>2A`$ next, and $`R>T`$ last. For the first displacement the unit vectors from the tip to $`p_j`$ and to the limiting position of $`z`$ are opposite, and the displacement is perpendicular to both. The new squared distance to $`p_j`$ is $`1+4A^2s^2/3`$, so it is still greater than one at $`p_j^*`$ for $`A`$ sufficiently large because the reflection has length $`O(q^2)`$. The new squared distance to $`z`$ is at least
```math
 1-O(q^2)-O(A s^2)+4 A^2s^2/3>1 .
```
The constants here are independent of $`A`$. The other endpoint moves farther away in relative coordinates, and all other points of $`Z`$ stay clear. The second displacement is smaller than $`r_j`$ and opens both endpoint distances, even for $`p_j^*`$. Between the two moved sites the new squared length is $`1+(T^2-2A)s+o(s)`$. The step to the unchanged site $`j-2`$ gains $`2As+o(s)`$ in squared length relative to one, and the step to $`j+1`$ gains $`T^2s+o(s)`$, using $`q\le s`$. Remaining distances follow from the same local limit as before. This frees the reflection at $`j`$. Reflecting the coordinates gives the other side.

**Corollary.** There are at least $`(1/2-O(1/\log\log D))k`$ distinct points of $`Z`$ within $`1+o(1)`$ of a tip. In particular they lie at depths between $`2a-o(1)`$ and $`a+1+o(1)`$ from the polygon boundary. The depth assertion follows from the local straight-chain limit and the fact that other supporting directions with bounded slack approach the same normal. Equivalently, a nearest boundary point is at bounded distance and its adjacent vertices are at bounded cyclic distance.

To count them, let $`F(s)=\#\{i:r_i>s\}`$ and let $`N(s)`$ count the distinct supports at tolerance $`s`$. Every index counted by $`F(R\sqrt s)`$ has a supported predecessor by the two-site test. By the lemma these predecessors require distinct points supporting no other site. Consequently
```math
 2N(s)\ge k-F(s)+F(R\sqrt s).
```
Set $`s_0=q`$ and $`s_{i+1}=R\sqrt{s_i}`$. Take $`b=\lfloor(\log_2\log(1/q))/2\rfloor`$. Then $`s_b\le R^2\exp(-\sqrt{\log(1/q)})=o(1)`$. Summation and monotonicity give $`2b N(s_b)\ge bk-k`$, as claimed. The argument is conditional only on the first-row hypotheses stated at the start of this note.
