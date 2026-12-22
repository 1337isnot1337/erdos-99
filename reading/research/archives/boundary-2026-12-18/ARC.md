> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/ARC.md) · source SHA-256 `c269ccf454fa420be3f8feaf0f0c6a3d15f08c2b75545f53002e66867f603a3f`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# What a single arc of complete layers would have to do

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

The argument also simplifies the dependencies of [CYCLIC.md](CYCLIC.md). In particular we need no precise threshold for the size of the jumps, and no price comparisons that use a phase change tending to zero.

## 1. Result

Assume the strictly filled polygon setting, and the representations in §1 of the cyclic note, now only on an arc of length at least $`T_0/q`$ for some fixed $`T_0>0`$, $`q=D^{-1/2}`$. The bounds $`c\le\delta_i/q^2\le C`$, the full rows of each fixed depth, the bounded scaled heights and uniform convergence of $`t_{j,i}/(2aq)`$ to $`u_j`$ are needed only on the arc. Use the disk limit and maximum turn tending to zero for the entire boundary. Let $`u_0=0`$, $`V_j=\sum_{s=1}^j |u_s-u_{s-1}|`$. Assume $`V_j=O(j)`$.

**Conclusion.** Necessarily
```math
 u_1=0,\qquad \liminf_{j\to\infty}|u_j-u_{j-1}|>0,
```
and the sequence $`u_0,u_1,\ldots`$ is monotone. In particular $`|u_j|`$ grows at least linearly for all sufficiently large $`j`$. For a whole cycle with common phases the monotone case too is impossible.

The result still assumes common phases and a height bound separately in each fixed row. In the arc assertion, linear growth of the cumulative variation is an additional hypothesis. In the cyclic assertion it follows from §2 of [GROWTH.md](GROWTH.md).

## 2. The initial row and small jumps

Write $`r_j=|u_j-u_{j-1}|`$, $`\pi_j=2r_j`$, $`S_j=2V_j`$. Use the side and column conventions of the cyclic note. In particular (1) of that note applies on intervals of length between $`L_D`$ and $`T_0/q`$, where $`qL_D\to0`$ but $`L_D\to\infty`$ slowly enough relative to the phase errors in the sense specified there.

If $`u_1\ne0`$, each wall vertex away from the ends must be blocked by the incident first-row site on a definite side dictated by that sign. Indeed no unrelated blocker can approach the unit arc by the two listed first-row sites. At such a vertex the two endpoint distances of a candidate have squared difference $`2t_{1,i}`$ up to sign. The larger distance cannot approach within $`O(q^2)`$ of one, by the assumed nonzero limit of $`t_{1,i}/q`$. Only the nearer endpoint can be blocked. Thus every first-row site on a trimmed arc is used and has scaled height $`|u_1|+o(1)`$ uniformly by the endpoint test in §2 of the reset note. Its mean horizontal energy tends to zero, contradicting (1) of the cyclic note.

We may now trim the arc by $`o(1/q)`$ at each end and assume $`|t_{1,i}|=O(q^2)`$. This is the run argument of §2 of [RESET.md](RESET.md). A consecutive string of used sites has increments at least $`acq^2/2`$ and hence length $`o(1/q)`$ by $`u_1=0`$. Thus there are unused sites, and at each one the adjacent signs and the lower bound on the two increments give the $`O(q^2)`$ estimate at all three sites. Between these triples monotonicity suffices. In particular in the support of any fixed-window limit there is a uniform $`d_0>0`$ and $`L_0`$ such that every string of $`L_0`$ columns contains a first-row residual at least $`2d_0`$, by summing the horizontal inequality.

If $`\liminf r_j=0`$, taking $`L_0`$ small jumps of the same direction forces a uniform positive minimum residual on a fixed row and all subsequent rows, as in §2 of the reset note. Indeed on each chosen step one has the option to turn, each such turn costs less than $`d_0/L_0`$, and the available first-row ancestors form an interval of at least $`L_0+1`$ columns. Take an empirical limiting law on an interval of length $`L_D`$ in the middle of the trimmed arc, using diagonal selection through all fixed rows. It has (1) of the cyclic note. The no-improvement condition of [WINDOW.md](WINDOW.md) follows on just these intervals by the fixed positive residual argument in §2 of the reset note. Its implementation only uses the interval and bounded neighbourhoods of its ends inside the arc. Therefore [SPARSE.md](SPARSE.md) gives a contradiction. This proves the strict lower limit. Zero jumps at finitely many indices are still allowed.

## 3. One family of early changes

Suppose first that there are two jumps, a positive one at $`b_+`$ and a negative one at $`b_-`$. Put $`B=\max(b_+,b_-)`$. Take a trimmed arc of $`L+1`$ sites with $`qL\to T`$ for fixed $`0<T<T_0`$ and fixed buffers available at each end. Use depth $`n>B`$ and the stepped patch of §3 of the cyclic note. Take a constant $`d>0`$ smaller than one quarter of each of $`1,r_{b_+},r_{b_-}`$. For $`0\le j<n`$ use
```math
 f_j(x)=u_j+(1-x)d\,\mathbf1_{j<b_+}
          -xd\,\mathbf1_{j<b_-}+\zeta(1-2x),\quad
 f_n=u_n,\quad x=i/L .
```
Here $`\zeta>0`$ can be arbitrarily small at fixed $`n`$, with $`\zeta<d/8`$. Let $`W_j(x)`$ denote the cumulative variation of the $`f`$'s through row $`j`$. For every $`j<n`$
```math
 W_j(0)-f_j(0)=V_j-u_j-d-\zeta,\qquad
 W_j(1)+f_j(1)=V_j+u_j-d-\zeta .
```
At $`x=0`$ the positive jump is shortened, and at $`x=1`$ the negative jump is shortened. For $`B\le j<n`$ one has $`W_j(x)=V_j-d`$ and $`W_n(x)\le V_n-d+\zeta`$.

For the cyclic version only one nonzero jump $`b`$ is needed. Put $`B=b`$ and take
```math
 f_j=u_j+d\,\operatorname{sign}(u_b-u_{b-1})\mathbf1_{j<b}
```
with $`0<d<\min(1,r_b)/4`$. Here $`\zeta=0`$ and there are no ends. The same statements about $`W`$ from row $`B`$ on hold.

In both versions use **auxiliary prices** $`\tilde\pi_j=0`$ for $`j\le B`$ and $`\tilde\pi_j=\pi_j`$ for $`j>B`$, keeping the old column convention. This strengthens the lower constraints in the early rows for every $`x`$. Allow nonnegative residuals $`Z_j`$ on all rows $`0\le j<n`$ with these prices and require compatibility at the top $`Z_n=z_n+d/2`$. In the finite array an $`o(1)`$ error is allowed in these requirements. Use scaled heights
```math
 W_j(i/L)+\ell_j+ Z_{j,i},\qquad
 \ell_j=\frac{d}{8}\frac{\min(j+1,B+1)}{B+1}
             +\frac{dj}{16n}\quad(0\le j<n).
```
The cyclic version uses its constant $`W`$. The increments through row $`B`$ are at least $`d/(8(B+1))`$, and $`\ell_j<d/4`$ throughout. On the top step the phase at row $`n-1`$ differs from $`u_{n-1}`$ by at most $`\zeta`$, and $`W_{n-1}=V_{n-1}-d`$. Applying the original signed diagonal tests with the auxiliary top allowance therefore leaves margin at least $`d-\zeta-d/2-\ell_{n-1}>0`$. This calculation also covers an originally zero top price. Hence the diagonal tests permit corrections to the phase smaller than $`d/(100(B+1))`$ on rows $`j<B`$, with corrections $`o(1)`$ at fixed $`n`$ on the rest. At the arc ends take buffers with $`Z=0`$ and zero tangential corrections on the endpoint sites. The two displayed endpoint identities and the shift of at least $`\zeta`$ at either end give the strict joins exactly as in §3 of the cyclic note. The phase shifts $`f_j`$ contribute additional costs in (2) of that note bounded above by $`C_T`$ in rows $`j<B`$, with $`C_T`$ independent of $`n`$. Everywhere else their costs are bounded by $`4a\zeta/(qL)`$ and thus can be made as small as desired by first choosing $`\zeta`$ small, then taking $`D`$ large. On the cycle there are no such costs.


## 4. Extracting reversals without a global phase change

Take the same stationary laws on short blocks as before, with top $`n`$. Use a target $`F>1`$ on **each** row $`0,\ldots,B-1`$, including the wall, large enough to exceed $`jaC+C_T+1`$ for those rows. For $`j\ge B`$ use target $`Aj`$, where $`A`$ is the limiting mean normalized turn times $`a`$ on the block. If all short blocks admit simultaneous strict energy gains bounded away from zero above these targets, take sufficiently small $`\zeta`$ in §3. Correct on each block, where $`qL_D\to0`$ gives the required small corrections, and obtain the contradiction by the transfer in §2 of the cyclic note. Use empty end buffers in $`Z`$ and descending minima with the prices, as there. For the last $`O(n)`$ missing entries of the stepped rows one can end the final short block $`O(n)`$ earlier in those rows and impose a zero buffer. These changes have vanishing effect on energies.

Consequently at every $`n`$ there is a limiting law on short blocks with nonnegative weights $`\lambda_j`$ not all zero such that for every admissible finite-window test with auxiliary prices and the indicated top
```math
 \sum_{j<n}\lambda_j E_j(Z)
 \le F\sum_{j<B}\lambda_j+A\sum_{B\le j<n}j\lambda_j . \tag{1}
```
To check the passage, take the supremum of the minimum gain in each physical short block under the weak price inequalities and zero buffers, using actual mean turns and the nonnegative part of the original top residual plus $`d/2`$. A positive uniform lower bound would suffice for the construction just given. Choose failing blocks, pass to a subsequential weak limit, and use independent pieces for any proposed finite mixture of limiting rules with strict gains. Projection to the auxiliary prices by descending minima costs $`o(1)`$ away from the seams as in the cyclic note, or costs $`o(1)`$ in mean by weak convergence if feasibility is known only on the limiting law. This excludes simultaneous strict gains. Separation of the convex set of expected energy vectors from the open target orthant proves (1).

Here is a detailed list of modifications needed to use [SWITCH.md](SWITCH.md). This also shows why no assumption on the first index of a nonzero jump was needed.

* The baseline is zero through row $`B-1`$, then $`z_j+d/2`$. The test increasing just one later energy by $`d^2/16`$ works exactly as there. Thus the early sum of weights is positive. Normalize it to 1 and take a subsequence with a common limiting index $`s<B`$ of weight at least $`1/B`$. The later weights are at most $`16F/d^2`$. Pass to the limit with all smaller fixed horizons as in §1 there, retaining the baseline above each such horizon.
* Bound (2) there holds with $`2F/d`$ replacing $`A/d`$, starting at $`B`$. For caps to row $`m`$ from row $`s`$ put marks at that row with independent probability one half up to a given height $`M`$ when the cap allows. Use zero below, propagate by maxima using the auxiliary prices and the baseline above, and use nonnegativity on the other early rows. The cap probability bound now has a constant depending also on $`B`$. The cost of changing the first $`B`$ prices is at most $`S_B`$, a fixed number. The path argument giving (3) only needs the positive lower bound on **late** prices, and one may ignore any fixed number of initial steps in counting the turns. This gives the same (3) and (4).
* In the delayed start proof replace $`W_m`$ by $`F+A\sum_{B\le j<m}j\lambda_j`$. The leading denominator defining $`w_m`$ is unchanged. All estimates for $`w_m`$ still hold since the delayed starts are after $`B`$. In the proof of positivity of $`w`$, all disjoint early changes use row $`s`$ and its fixed positive weight. The other early rows cost nothing compared with the zero baseline. The expected budget for the selected changes is $`F`$, so the contradiction with the infinite second moment is unchanged.
* In the free-cut argument start with $`s_{\rm time}\ge B`$, use binary heights of size at most $`d/2`$ and replace the budget $`A`$ by $`F`$. The typical-time limit proof uses only these bounds, the estimates on the weights and the upper and lower bounds on the late prices in mean and from below respectively. Finite initial exceptions do not enter these limits.

This proves positive lower density of the switches. In particular both maxima and minima have the positive lower density used in §3 of the cyclic note. Thus (4) of that note holds on every indicated short arc within our arc with the necessary fixed buffers. In that proof one needs $`r_j`$ bounded below only at the incident steps of the selected extrema. Omit the finitely many initial extrema up to the index from which $`r_j`$ is bounded below. The constant $`b`$ in that construction may be chosen from the late lower bound, and its translation handles the enlarged finite initial interval in (6). The high-site estimate needs no information about the rest of the cycle.

## 5. The change at the high sites

Return to §3, now with $`n=20m`$ for a sufficiently large fixed $`m`$. Apply the construction in §4 of the cyclic note with the following choices.

1. Use a cap and an early rule for each of rows $`s=0,\ldots,B-1`$, always with the auxiliary prices. Any path of cost below $`3\gamma m`$ can turn on at most a fixed number of exceptional early steps and at most $`3\gamma m/r_*`$ further steps, where $`r_*`$ bounds the late $`r_j`$ from below. The same cap comparison therefore works. In any long interval of lengths as specified there there is space for the shifted subarc, allowing for the $`O_n(1)`$ shifts and any fixed buffers at the two ends of the whole patch. Thus the same constants $`\gamma,\beta'`$ work, after decreasing them if necessary.
2. The baseline is zero before row $`B`$ and $`z_j`$ from $`B`$ onward. The expansion and single-row rules start at $`B`$ and use $`d/4`$ as there. Their upper allowance $`d/2`$ is available. Leave $`Z=0`$ in fixed buffers at both ends of the arc. Where this requires cutting off the baseline as well, project by descending minima as in §2 of the cyclic note, affecting at most $`O_n(1)`$ sites per row. Include the baseline at interior seams.
3. Use probability $`B_0/m^2`$ for each of the $`B`$ early rules, choosing $`B_0\beta'\gamma^2/4>F+3`$. The coefficient available for the expansion rule stays $`1/2`$, and $`B B_0/m^2<d/(8H)`$ for sufficiently large $`m`$, with $`H=S_n+\gamma m`$. Thus late costs are covered with a strictly positive margin on each late row. Take $`\zeta`$ small enough at this fixed $`n`$ that its late cost is smaller than one quarter of the margin.
4. Use long intervals for correction on early rows and the short ones on later rows, as in the cyclic note. For the arc, take the length $`L`$ in §3 with $`qL\to T`$ and use for the long intervals lengths between $`2(L'+1)`$ and $`4(L'+1)`$ where $`L'=\lceil T'/(mq)\rceil`$ is the length parameter of (4) of the cyclic note, with its own fixed $`T'`$. There is room for the partition by first taking $`m`$ large. One can also choose the long intervals with lengths near $`3(L'+1)`$ to allow for incomplete last steps on the stepped rows. The early phase corrections are $`O_{B,T,F}(T'/m)`$ by (3) of the cyclic note. For sufficiently large fixed $`m`$ this is within the allowance of §3. The estimates use only the fixed upper bound on the requirements, including the early extra $`C_T`$, and work even if some energy terms are much larger. On the later rows the corrections are $`o(1)`$.

All joins are strict by §3 and the end buffers. The same finite-polygon contradiction as in the cyclic note follows. This proves that the assumed pair of opposite jumps is impossible on the arc. On the full cycle even the single nonzero jump required for the cyclic version is impossible, which contradicts §2.

This argument does not exclude an arc with a monotone phase sequence. At the end of a patch where the phase needs to be reduced, a sequence of only positive jumps may leave no height to make that change. The extension to varying phases along a single arc and the existence of the layers remain open here.
