> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/THRESHOLD.md) · source SHA-256 `9f4b5ff30466ca051a550f540cca659856114c8ed034e47cd5572d8a24cd2304`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Exclusion of cyclic arrays with nearly constant mean turning

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Subject to the complete-row and scale assumptions of [RESET.md](RESET.md), we exclude all growth rates of the inter-row shifts for the regular polygon. In fact we need only limited variation of local mean curvature and can allow irregular turns.

## 1. Statement

Use the strictly filled minimizing polygons of [PROOF.md](PROOF.md) and $`q=D^{-1/2}`$, $`a=\sqrt3/2`$. Suppose the turns $`\delta_i`$ satisfy $`c q^2\le\delta_i\le Cq^2`$ for constants $`0<c<C<\infty`$. Assume that for each fixed $`j\ge1`$, through the entire cycle for sufficiently large members of one sequence, there are distinct interior sites
```math
 x_{j,i}=p_i+(j/2+t_{j,i})e_i+(ja+q h^{(D)}_{j,i})J e_i,\qquad
 \max_i|t_{j,i}/(2a q)-u_j|\to0,\qquad
 \sup_{D,i}|h^{(D)}_{j,i}|<\infty.
```
Here $`p_i`$ are the polygon vertices, $`e_i=p_{i+1}-p_i`$, and $`J`$ is positive rotation by $`\pi/2`$. All such rows are disjoint. Put $`u_0=0`$, $`r_j=|u_j-u_{j-1}|`$, $`V_j=\sum_{s\le j}r_s`$. The bounds may depend arbitrarily on $`j`$.

Let $`c_*,C_*`$ bound from below and above respectively every subsequential limit of the mean of $`\delta_i/q^2`$ on cyclic intervals whose lengths tend to infinity as $`D\to\infty`$. One can always take $`c_*=c`$, $`C_*=C`$. Set
```math
 \alpha=\sqrt{a c_*/2},\qquad \beta=\sqrt{a C_*/2},\qquad 0<\alpha\le\beta.
```
Then necessarily
```math
 \boxed{\quad r_j\ge\alpha\quad(j\ge 2).\quad} \tag{1}
```
Moreover if $`C_*/c_*\le 1.002`$ these hypotheses lead to a contradiction. In particular they are impossible for a regular polygon, where $`D\delta_i\to2`$ uniformly by $`k\sim\pi D`$.

The conclusion is conditional on the array hypotheses, which do not follow just from a half-lattice in a local limit. The lower bound (1) uses the law in [PRICE.md](PRICE.md) and the argument of [FRONTS.md](FRONTS.md). The upper comparison uses **every sufficiently long test interval** at a fixed finite number of rows, as needed for a cyclic replacement.

## 2. The rows with small weights cannot be consecutive very often

Take the law and weights of the price note. Their arithmetic means tend to $`w>0`$ by (9) there and summation by parts. For every fixed $`k`$,
```math
 \sum_{j=t}^{t+k-1}\lambda_j\le (k+1)w+o_k(1)\qquad(t\to\infty) \tag{2}
```
by (10) there. Call a time bad if $`\lambda_t<w/4`$. The starts of consecutive bad pairs have density zero. Indeed in a block of fixed length $`K`$ select $`n`$ disjoint bad pairs. Their contribution is at most $`nw/2`$. Apply (2) to the intervening and end intervals, of which at most $`n+1`$ are nonempty. The total is at most
```math
 (K+1-n/2)w+o_K(1).
```
Average over consecutive blocks of length $`K`$ and take a maximum disjoint selection in each. The limiting upper average of $`n`$ is at most two. All bad pairs inside the block are covered by at most three times this many starts, since each meets a selected pair. Include one possible crossing pair per block and send $`K`$ to infinity.

## 3. Long spatial intervals with nonadjacent positive columns

For each fixed $`B`$ and for arbitrarily large $`t`$ there is a sample in the support having at least $`B`$ consecutive columns on which in **every** row through $`t`$ no two neighbouring residuals are both positive. In the column convention $`z_{t,i}`$ is the scaled height less $`V_t`$, after a rowwise index translation.

Here are the details. Use starting times $`t`$ in $`[m/2,m]`$ for which $`[t,t+2B]`$ has no adjacent bad times. By §2 these include all but $`o_B(m)`$ of the starts. For each choose a sign $`s`$ that occurs at least $`B`$ times in $`\sigma_{t+1},\ldots,\sigma_{t+2B}`$, and let $`F^s_{t,0}`$ and $`c(t,k,s)`$ be as in §§4–5 of the fronts note. This nonnegative variable has mean $`G_t\ge At`$, so its total expectation over the selected times is at least a fixed positive multiple of $`m^2`$ for large $`m`$.

Omit a sample at time $`t`$ if at some good time $`t+k`$, $`0\le k\le2B`$, the column $`c(t,k,s)+s`$ has strictly positive residual in row $`t+k`$. The amount of the above total lost this way is $`o_B(m^2)`$. Indeed at each such $`k`$ first replace $`F^s_{t,0}`$ by $`F^s_{t+k,c(t,k,s)}`$ with total expected absolute error $`o_B(m^2)`$ by (7) of the fronts note. That latter quantity vanishes or has smaller endpoint strictly positive. On good times its sum of expectations under that restriction is $`o_B(m^2)`$ by (1) and (5) of the fronts note, since $`\lambda_{t+k}\ge w/4`$ and $`(u^2-l^2)=(u-l)^2+2l(u-l)`$. Sum over the finitely many $`k`$ and allow both signs.

Hence some time and sample in the support remain. The visited columns $`c(t,k,s)+s`$ form a consecutive interval of at least $`B+1`$ sites, visited in order with possible repetitions. Each column visited at a good time is zero in every row up to $`t`$ by monotonicity and nonnegativity. Neighbouring visited columns cannot both have been missed by the good times, since the last visit to one and first visit to the next are consecutive times. This proves the assertion.

For any fixed $`j\ge2`$ use these intervals with $`t\ge j`$. A positive row-1 residual at an interior index has both neighbours zero in row $`j`$. By going straight to $`j-1`$ and turning on the last step it is at most $`2r_j`$. As $`u_1=0`$, row-1 residuals are just the first scaled heights. They are uniformly bounded. The mean horizontal energy on these intervals is at most
```math
 (2r_j)^2/2+O(1/B)
```
since positive values are nonadjacent. On the other hand it is at least $`a c_*-o(1)`$ as $`B\to\infty`$. Indeed §2 of the reset note gives $`t_{1,i}=O(q^2)`$ uniformly, so summing the first-row step inequality on an interval pays only a bounded endpoint error in scaled units. Every fixed sample window in the support can be approximated by actual windows. For growing $`B`$ choose a diagonal sequence of actual windows with the displayed mean energy error tending to zero. The definition of $`c_*`$ applies there. Combining the bounds proves (1).

## 4. A terminal capacity estimate on arbitrary intervals

Assume now $`C_*/c_*\le1.002`$. Freeze a top row $`m\ge100000`$. Use the interval lengths $`L_D\to\infty`$ of §2 of the reset note for rows through $`m`$:
```math
 q L_D\to0,\qquad
 \max_{j\le m,i}|t_{j,i}-2a q u_j|=o(q^2 L_D).
```
For example choose $`q L_D`$ tending to zero more slowly than both $`q`$ and the maximum phase error after division by $`q`$. Partition the whole cycle into intervals of lengths in $`[L_D,2L_D]`$. Any subsequential empirical law from one such interval per polygon, using the **original** side indexing, satisfies
```math
 E_s=\tfrac12\mathbb E(\Delta z_s)^2\ge a c_* s=2\alpha^2 s,\qquad
 Q_s=\mathbb E z_s^2,\qquad
 Q_s+2V_s\mathbb E z_s\ge\alpha^2s(s+1) . \tag{3}
```
The first inequality follows by summing the horizontal step estimate in the reset note, now with $`o(L_D)`$ error from the endpoints. For the second use $`x(y+2r_t)\ge v^2`$ where $`v`$ is a parent residual and $`x,y`$ its two children, the first reached at zero cost. Stationarity gives $`Q_t-E_t+2r_t\mathbb E z_t\ge Q_{t-1}`$. Sum over $`t\le s`$ and use monotonicity of the means. This is the telescoping argument of the price note. The law is stationary by the growing lengths, and supported on fixed-window limits by uniform boundedness. The inequalities on the diagonals pass to the limit. Neither the law nor its spatial variation is otherwise restricted.

We propose **one common new phase $`u_m`$** in all rows through the top, including the wall. All allowed child heights must then dominate both parents, with no shift cost. The largest nonnegative height available to a single seed at column $`i`$ of row $`s<m`$ is
```math
 C_{s,i}=\min\{h_{m,x}: i-(m-s)\le x\le i\}
```
in the original side indexing, using the scaled heights $`h=z+V`$. At height $`j`$ its descendants form the integer interval $`[i-(j-s),i]`$. In this frame the original child residual dominates each parent residual less a cost at most $`2r_j`$. Thus, if $`B=V_m-V_s`$ and $`x=z_{s,i}`$,
```math
 C_{s,i}\ge V_m+(x-2B)_+ . \tag{4}
```

If $`V_m\ge1.001\beta m`$, use the uniform bound $`\mathbb E C_{s,0}^2\ge 1.002\beta^2m^2`$ for all $`s`$. Otherwise by (1)
```math
 0.99895\beta m\le\alpha(m-1)\le V_m\le 1.001\beta m.
```
For all $`s`$ this gives $`\mathbb E C_{s,0}^2\ge0.9979\beta^2m^2`$. For $`0.89m\le s<m`$ we have also $`B\le0.113\beta m`$ by (1), and claim the stronger bound
```math
 \mathbb E C_{s,0}^2\ge1.28\beta^2m^2. \tag{5}
```
Indeed (4) implies
```math
 C_{s,i}^2-V_m^2\ge
 \frac{V_m}{V_m+B}\left(x^2+2V_s x-4B V_m\right).
```
For $`x\le2B`$ the right side is nonpositive. Otherwise cancel $`x-2B`$ and use $`(x+2V_s)/(x+2V_m)\ge V_m/(V_m+B)`$. By (3) the mean gain in units of $`\beta^2m^2`$ is at least
```math
 \frac{0.99895}{0.99895+0.113}\big(0.998\cdot0.89^2-4\cdot1.001\cdot0.113\big)>0.30 ,
```
which proves (5).

## 5. Realizing gains on every interval

Write $`d_s`$ for the corresponding lower bound on $`\mathbb E C_{s,0}^2/(\beta^2m^2)`$, equal to $`1.002`$ throughout in the first case, and to $`0.9979`$ then $`1.28`$ in the second. There are rational densities $`\rho_s`$, $`0\le s<m`$, with
```math
 \rho_s> \frac{2.0002}{d_s m^2},\qquad
 \sum_{s=0}^{m-1}(m-s+1)\rho_s<1. \tag{6}
```
For the first case use $`1.0001(1+3/m)/1.002<1`$. For the second case the sum at the given thresholds is at most
```math
 1.0001\left(\frac{1+3/m}{0.9979}
 -0.11^2\left(\frac1{0.9979}-\frac1{1.28}\right)\right)<1.
```
Here $`2\sum_{\lceil0.89m\rceil\le s<m}(m-s+1)\ge0.11^2m^2`$, by putting $`n=\lfloor0.11m\rfloor`$ and using $`n(n+3)\ge (0.11m)^2`$ for these $`m`$.

Use a period divisible by all denominators. In each period lay out the seeds with frequency $`\rho_s`$ and reserved disjoint blocks $`[i-(m-1-s),i+1]`$ of length $`m-s+1`$. Each seed starts at the rightmost position $`i`$ before the spare column in its block, and carries the single height $`C_{s,i}`$ on all descendants in rows $`s,\ldots,m-1`$. Fill the rest by zeros. The top is unchanged. The spare column prevents contact between the supports of different seeds in a row. Both child inequalities hold, including at the top. Average uniformly over shifts of the period. The mean half squared horizontal difference on each row $`0\le j<m`$ is
```math
 \sum_{s=0}^j\rho_s\mathbb E C_{s,0}^2
 \ \ge\ 2.0002(j+1)\beta^2 .
```
This uses the two jumps of each block. The target is at most $`j a C_*=2j\beta^2`$.

For clarity, the mean gain is implementable on the actual finite intervals simultaneously. Use the actual terminal heights in the minima, nonnegative for sufficiently large $`D`$ by (1) and the uniform convergence of the diagonal inequalities on the fixed number of rows. On each interval randomly shift the pattern independently within disjoint subintervals of a fixed large length $`R`$. Omit any seed whose reserved block is not wholly inside its subinterval, and leave a final remainder of length less than $`R`$ unused. No positive site in a variable row needs a child in a different subinterval except possibly on the fixed top. At each boundary the loss in the expectation is $`O_m(1)`$ per row, since $`m`$ and all height bounds and the period are fixed. This estimate includes the two horizontal edges of each omitted block. One can also reserve one additional zero at both ends of every subinterval. The mean errors are $`O_m(1/R+R/L_D)`$. All empirical limits meet the expectations just proved, so there is a uniform positive margin on every interval, first taking $`R`$ large and then $`D`$ large. Otherwise extract a violating empirical limit by compactness. Variances of the normalized energies are $`O_{m,R}(1/L_D)`$ by independence and boundedness of subinterval contributions. Thus on **each** interval a deterministic choice meets the positive margins on all $`m`$ rows. No probability bound uniform in the number of intervals is required since they have separate choices.

To finish, interpolate the variable heights by a sufficiently small fixed fraction toward the constants $`(j+1)V_m/(2m+2)`$ on rows $`0\le j<m`$. They are strictly positive and strictly increase on both kinds of edges, with the last one strictly below the actual top uniformly for large $`D`$. Thus all the required diagonal gains are strict at order $`q`$, while the normalized horizontal energy margins persist. Write $`H_{j,i}`$ for the final scaled heights. Use tangential offsets $`2a q u_m+q^2 w_{j,i}`$ on each changed row. Start each interval with $`w=0`$ and prescribe the horizontal increments so that
```math
 w_{j,i+1}-w_{j,i}+\tfrac12(H_{j,i+1}-H_{j,i})^2
       -ja\,\delta_{i+1}/q^2
```
is its positive interval mean computed without the $`w`$ terms. Include the outgoing step. Thus the values return to zero and $`q^2 w=O_m(q^2 L_D)=o(q)`$, leaving the fixed leading phase undisturbed. The horizontal steps are strictly longer than one by the expansion in the reset note, including at the wall $`j=0`$. The top diagonal check only needs the $`o(q)`$ accuracy of its own tangential shifts. Other neighbours and containment are as in §3 of that note. In particular any additional site at bounded horizontal displacement has limiting height at least $`(m+1)a`$, by separation from each complete row, and the moved wall has inward displacement bounded below by a positive multiple of $`q`$ with tangential displacement $`O_m(q)`$. All moved sites are strictly inside, and all distances are strictly greater than one by the original strict filling on the untouched sites. Contraction gives the required contradiction.

The gain in (5) uses the upper row data only via the minimum over descendants. Ignoring that minimum and using just $`V_m`$ would not give the strict improvement at the threshold in (1).
