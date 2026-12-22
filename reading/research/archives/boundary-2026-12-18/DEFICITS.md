> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/DEFICITS.md) · source SHA-256 `606e65d70b3a24c70339cc19786bb861d525801a245cd3d700ddb92fbded2d63`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Counting a height loss only once

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This note uses the weighted comparison in [PRICE.md](PRICE.md) in the case of one direction and constant step cost. Gaps in the set of rows with substantial weight matter. A drop at one site may propagate to the next in a later row when the weight is quite different. We count such steps in groups and give an explicit competitor whose score is controlled by the same maximum over groups.

## 1. Column limits and the statement

Take the stationary law and the weights of the price note. Reverse the columns if necessary. Assume the inequalities from row 1 onward are
```math
 z_{t+1,i}\ge z_{t,i},\qquad z_{t+1,i+1}\ge z_{t,i}-p,\qquad p>0,\quad t\ge1.
```
Here $`z_{0,i}=0`$, all $`z`$ are nonnegative, and the price at entry to row 1 is immaterial. Each row has a deterministic finite upper bound $`B_t`$. For any finite change respecting the inequalities the weighted sum of changes of the energies
```math
 E_t=\tfrac12\sum_i (z_{t,i+1}-z_{t,i})^2
```
is nonpositive, with nonnegative bounded weights $`\lambda_t`$. In comparing rows it suffices to sum the steps incident to the changed columns. The arithmetic means of the weights tend to $`w>0`$, and for every fixed $`k`$,
```math
 \limsup_{s\to\infty}\sum_{t=s}^{s+k-1}\lambda_t\le(k+1)w.
```
These assertions are from §§1,3,4 of the price note. By [STATIC.md](STATIC.md), almost surely $`h_i=\lim_t z_{t,i}`$ is finite for every column, but $`\mathbb E h_0^2=\infty`$. Each run of strictly positive column limits begins after a zero, and the largest height in the run occurs at its first column.

Write
```math
 U=\sup_{s,k\ge1} U_{s,k},\qquad U_{s,k}=\frac{1}{k+1}\sum_{t=s}^{s+k-1}\lambda_t .
```
We have $`U\ge w>0`$. If $`U>w`$ it is attained. Indeed any sequence with $`k\to\infty`$ has limsup at most $`w`$, by partitioning into fixed lengths $`l`$, using the bound above except at finitely many early starts, and sending $`l\to\infty`$. Sequences with bounded lengths and unbounded starts have the same upper bound.

**Claim.** Suppose there are arbitrarily large values $`H`$ at beginnings of positive runs for which, with that column given index 0,
```math
 h_{-1}=0,\qquad h_0=H,\qquad
 h_i\le H-pi+C\quad(0\le i<N),\qquad h_N\le C,\quad N=\lceil H/p\rceil ,
 \tag{1}
```
with a common $`C`$. One may take different realizations obeying the stated conclusions, including the same weights and row bounds. Then
```math
 \boxed{\qquad U=w,\qquad U_{s,k}<w\quad\hbox{for every finite block}.\qquad} \tag{2}
```
For instance (1) cannot occur for arbitrarily large $`H`$ if the weights are eventually periodic with at least one zero per period. A full period with a zero removed at its end gives a block of ratio $`w`$, unless the period consists entirely of zeros, excluded by $`w>0`$. More generally it suffices that one finite block has ratio at least $`w`$.

In particular the claim applies if unbounded first heights occur with the entire subsequent descent through zero given by $`(H-pi)_+`$. It permits bounded additional height along the descent. Condition (1) is extra. The static argument alone allows further large increases before the end of the first descent.

## 2. A bound on the energy above the descending profile

Put $`a_i=H-pi`$ for $`0\le i<N`$, and $`F=\sum_{0\le i<N}a_i^2`$. Use the edges from $`-1`$ through $`N`$, both endpoint sites fixed. Compare row $`t`$ with
```math
 z^*_{t,i}=\max(z_{t,i},a_i)\quad(0\le i<N).
```
Let $`G_t=E_t(z_t)-E_t(z^*_t)`$. We will show that on **any** finite interval $`I`$ of rows,
```math
 \sum_{t\in I}\lambda_t G_t\le U F+2R U\sum_i a_i,\qquad R=C+p. \tag{3}
```
Here and below the sums of $`a_i`$ run only over $`0\le i<N`$.

Add $`pi`$ to each height before computing differences. This does not affect the comparison, since the cross term telescopes and the endpoints agree. Write
```math
 d_i=(H-pi-z_{t,i})_+,\qquad e_i=(pi+z_{t,i}-H)_+
```
at the sites from $`-1`$ to $`N`$ and restore the time subscript as needed. We have $`d_{-1}=D=H+p`$, $`d_N=0`$, $`e_{-1}=0`$, $`0\le e_i\le R`$. In these shifted coordinates the two lists are $`H+e_i-d_i`$ and $`H+e_i`$ in the interior. At $`-1`$ both equal $`H-D`$. Expanding the squares and using $`d_i e_i=0`$ gives
```math
 G_t=\sum_{i=0}^{N-1}
 \big[d_i(d_i-d_{i-1})+d_i(e_{i-1}+e_{i+1})\big]. \tag{4}
```

For $`0<r<H`$ count
```math
 J_t(r)=\#\{i:0\le i<N,\ d_{t,i-1}\le r<d_{t,i}\}.
```
We first check
```math
 G_t\le\int_0^H (2r+2R)J_t(r)\,dr .\tag{5}
```
For each positive increase of $`d`$ the quadratic summand is at most $`d_i^2-d_{i-1}^2`$. Their sum is therefore bounded by the integral with factor $`2r`$. If $`e_{i-1}>0`$ then $`d_{i-1}=0`$, so $`d_i e_{i-1}`$ is covered by the first factor $`R`$ times the total positive increase.

For the terms $`d_i e_{i+1}`$ consider each consecutive run of positive $`d`$ ending at $`i`$. Only the last position in a run can contribute. If the run begins after a zero, the total positive increase from that zero covers $`d_i`$. For the initial run starting at 0 use $`m=\min_{0\le j\le i}d_j`$. The positive increases within that run cover $`d_i-m`$. The negative contributions of $`d_j(d_j-d_{j-1})`$ at the decreasing steps of this run have total magnitude at least $`m(D-d_i)`$, counting the edge from $`-1`$. Since all the subsequent $`h_j`$ through $`N`$ are at most $`H`$ for large $`H`$ by the maximum property and (1), we have
```math
 e_{i+1}\le p(i+1)\le D-d_i .
```
The part $`m e_{i+1}`$ is thus covered as well. This proves (5).


The two time inequalities give
```math
 d_{t+1,i}\le\min(d_{t,i-1},d_{t,i}).
```
At a fixed level $`r`$, any position $`i`$ can be counted in $`J_t(r)`$ at most once over all time, because at $`t+1`$ it already has $`d_{t+1,i}\le r`$. For two adjacent counted positions $`i,i+1`$ their times are consecutive in that order. Indeed at the time of the first count the second cannot yet be counted, and one step later it must be counted if ever. Also $`i=0`$ cannot be counted. Counted positions are in the initial segment of $`L(r)=\#\{i:a_i>r\}`$ columns. Group those counted in $`I`$ into maximal consecutive spatial intervals. An interval of $`k`$ counts uses $`k`$ successive weights of total at most $`(k+1)U`$, and its preceding position is not counted. Charging that position too gives
```math
 \sum_{t\in I}\lambda_t J_t(r)\le U L(r).
```
Integrating in (5) proves (3).

## 3. Replacing the beginning of the evolution

Fix $`s,k\ge1`$. There is a constant $`C_{s,k}`$ independent of $`H`$ such that for every sufficiently large prefix length $`m`$ the comparison forced by optimality is
```math
 \sum_{t=1}^{m-1}\lambda_t G_t
 \ \ge\ U_{s,k} F-C_{s,k}H^2-o_{m\to\infty}(1). \tag{6}
```
Here $`H`$ and the realized sample are fixed when taking the error to zero.

First describe the proposal ignoring the last join. Set all sites $`0,\ldots,N-1`$ to zero up to time $`s-1`$ starting at time 1. At time $`s`$ mark the positions $`0,k+1,2(k+1),\ldots`$ with their $`a_i`$ values and leave the others at zero. In the next $`k-1`$ rows put height $`a_i`$ on all descendants of these marks, using steps 0 or 1, and zero elsewhere inside the interval. From time $`s+k`$ use $`z_t^*`$ there. At each step a value $`a_i`$ can be carried straight and gives $`a_i-p=a_{i+1}`$ to the next column. The left exterior site is always zero and the last $`a_{N-1}`$ is at most $`p`$. Thus all inequalities hold including the two spatial joins.

At times $`s`$ through $`s+k-1`$ the intervals from consecutive marks are separated by at least one zero. Each complete block of $`k+1`$ sites with leftmost index $`j`$ contributes at least $`a_{j+k}^2`$ in energy from the two steps into and out of the positive segment, counting the step from index $`-1`$ for the first block. The sum of these lower bounds is at least $`F/(k+1)-2H^2`$. Indeed the difference between the mean of the squares on each block and the smallest is bounded by the drop of the squares across that block, and an unfinished block costs at most another $`H^2`$. Through time $`s+k-1`$ every reference row $`z_t^*`$ has energy $`O_{p,C}(H^2)`$ by (1). The first edge costs $`O(H^2)`$ and the other differences are bounded by $`p+2C`$. Thus the proposed weighted excess over the reference on this prefix is at least the main lower bound in (6). Later rows of the proposal coincide with the reference.

For the join to the unchanged row $`m`$, use $`a_i'=(a_i-\epsilon)_+`$ everywhere in the proposal, including in all the maxima. This still satisfies the price inequalities. Since $`h_i\ge a_i`$ by propagation from column 0, one can take $`\epsilon=\epsilon_m\to0`$ so that $`a'_i\le z_{m,i}`$ simultaneously on the finite interval. The join is then admissible. We justify the vanishing error in energy accumulated over the growing length of time. For $`t\ge s+k`$ the two versions of the reference differ at each site by at most $`\epsilon_m`$. A bound by $`m\epsilon_m`$ alone would be insufficient. In fact the references can be compared by repeating (3) with the **lowered profile itself**. The following formulation makes this precise.


Let $`G_t^\epsilon`$ be the original energy less the reference with $`a'`$ instead of $`a`$. For $`t`$ beyond a fixed $`T`$ all $`z_{t,i}`$ in the interval exceed $`\epsilon`$ whenever $`\epsilon`$ is small enough. Here we use $`a_i>0`$ for every $`i<N`$ and finiteness of $`N`$. The proof of (5) now works for this reference with $`d_i`$ replaced by $`(d_i-\epsilon)_+`$, $`D`$ by $`D-\epsilon`$, and $`R`$ by $`R+1`$. Indeed on a positive deficit,
```math
 (D-\epsilon)-(d_i-\epsilon)=p(i+1)+z_{t,i}
 \ge p(i+1)+\epsilon
 \ge (p(i+1)+z_{t,i+1}-H+\epsilon)_+ .
```
Write $`\rho_T=\max_{0\le i<N} d_{T,i}`$. The same level count, now supported on $`0<r<\rho_T`$, bounds
```math
 \sum_{t=T}^{m-1}\lambda_t (G_t^{\epsilon_m})_+
 \le U N(\rho_T^2+2(R+1)\rho_T).
```
This tends to zero with $`T`$, uniformly for sufficiently large $`m`$. The bound holds also for the original $`G_t`$ with $`\epsilon=0`$. The weighted optimality test on the actual finite proposal gives the lower bound of (6) with $`G_t^{\epsilon_m}`$ on the left, since the first $`s+k-1`$ proposed rows converge to those just analyzed. For each fixed $`T`$ their comparison on the left passes to $`G_t`$ on $`t<T`$ by continuity, at a loss of at most the displayed tail bound. Taking $`T\to\infty`$ proves (6), since the series of positive parts converges. In particular the total series is finite.

On the other hand, for each fixed $`T`$ and all sufficiently large $`H`$, on rows 1 through $`T`$ we have
```math
 G_t\le -H^2/4.
```
Indeed the original energy is $`O_T(N+1)`$ from the fixed row bounds and the reference has the first step of height at least $`H`$. Combining (3) on the remaining rows with (6) gives
```math
 \frac14\sum_{t=1}^T\lambda_t
 \le C_{s,k}+2R U\,\frac{\sum_i a_i}{H^2}
          +(U-U_{s,k})\frac{F}{H^2}. \tag{7}
```
If $`U`$ were attained, use a maximizing fixed block. Since $`\sum_i a_i=O_p(H^2)`$ the bound would hold uniformly in $`T`$, by taking $`H`$ arbitrarily large for each $`T`$. This contradicts the positive limiting mean and proves (2).

## 4. Limitations

If $`U`$ is not attained, the last term of (7) can grow linearly in $`H`$ even for a block very close to maximizing. Increasing the block length or its starting time can also increase $`C_{s,k}`$. A further problem is that a second large rise in the first $`N`$ steps would invalidate the uniform bound on $`R`$. Variation in the costs or reversals of direction can destroy the consecutive-time rule in §2. None of these possibilities is eliminated here. The arithmetic checks in [deficits_check.py](../../../../research/archives/boundary-2026-12-18/deficits_check.py) concern the finite identities, inequalities and costs for artificial arrays. They do not test global maximality or the existence of any law from a packing.
