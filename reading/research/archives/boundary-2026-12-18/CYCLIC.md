> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/CYCLIC.md) · source SHA-256 `8f65b2ad2b0647e93d75211b623fc5fac04f62c2d043254dbf6d553ea25619bd`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Exclusion of complete cyclic arrays with bounded scaled errors

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This note removes the restriction on the curvature ratio in [TIMEBLOCKS.md](TIMEBLOCKS.md). It uses the direction changes in [SWITCH.md](SWITCH.md). The hypotheses on the existence and accuracy of the rows are material.

## 1. Setting and result

Use a sequence of globally diameter-minimizing packings with a convex hull polygon $`P=(p_i)`$ of unit sides, $`k`$ vertices, and strict interior as in [PROOF.md](PROOF.md). In particular every distance involving an interior point is strictly above one. Write $`D`$ for the diameter tending to infinity, $`q=D^{-1/2}`$, $`a=\sqrt3/2`$, $`e_i=p_{i+1}-p_i`$ and let $`J e_i`$ be its inward unit normal. The turns $`\delta_i`$ satisfy $`c\le\delta_i/q^2\le C`$ for fixed $`0<c\le C<\infty`$. Use the disk limit from the proof note.

Assume that for every fixed $`j\ge1`$ and sufficiently large diameters the entire cyclic list of sites
```math
 x_{j,i}=p_i+(j/2+t_{j,i})e_i+(ja+q h_{j,i})J e_i
```
is present, with distinct labels throughout the arrays, and
```math
 \sup_{D,i}|h_{j,i}|<\infty,\qquad
 \max_i |t_{j,i}/(2aq)-u_j|\to0 .
```
There is no growth bound on the constants as $`j`$ varies. Use $`x_{0,i}=p_i`$, $`u_0=0`$.

**Theorem.** These hypotheses are inconsistent.

The two changes in the proof use different lengths along the polygon. First we show that **every** arc of about $`T/(mq)`$ columns at depth $`m`$ has a positive fraction of residual heights at least $`\rho m`$, with $`T,\rho`$ fixed. The possibility of making that length small compared with $`1/q`$ comes from the reversals. Then we use the high values in each such arc to pay for a change around the whole cycle. Only the first two rows will need tangential corrections on these arcs in the second change.

For prices in this note use $`\pi_j=2r_j=2|u_j-u_{j-1}|`$ and
```math
 V_j=\sum_{s=1}^j r_s,\qquad S_j=2V_j,\qquad z_{j,i}=h_{j,i}-V_j.
```
We use the following inputs.
* By [RESET.md](RESET.md) and [THRESHOLD.md](THRESHOLD.md), $`u_1=0`$, $`r_j\ge r_*>0`$ for $`j\ge2`$, and $`S_j\le K j`$.
* By the switch note, the signs of the differences $`u_j-u_{j-1}`$ for $`j\ge2`$ change with positive lower density. In particular the numbers of strict local maxima and strict local minima of $`u`$ at indices $`2,\ldots,m-2`$ are each at least $`\theta m`$ for all sufficiently large $`m`$, with a fixed $`\theta>0`$.
* In original side indices the parents of $`(j,i)`$ are $`(j-1,i),(j-1,i+1)`$. In every fixed-window limit each child residual is nonnegative and dominates one parent and the other parent minus $`\pi_j`$. At zero price it dominates both. Translate individual rows in the column variable by integers so that the free step keeps the column and the other step changes it by $`\sigma_j=\pm1`$. This choice also works for $`j=1`$. The translations have magnitude at most the number of rows. In the finite array the inequalities have uniform errors $`o(1)`$ for fixed depth. They follow by expanding the two diagonal distances.
* For any fixed number of rows we may choose integers $`L_D\to\infty`$ so that $`q L_D\to0`$ and $`\max_i|t_{j,i}-2aq u_j|=o(q^2L_D)`$ for all of them. For weak limits on windows about a uniformly sampled index in **any interval** of length at least $`L_D`$, the law is stationary under column translation. If $`A`$ denotes $`a`$ times the limiting mean normalized turn in the interval then
```math
 E_j=\tfrac12\mathbb E|\Delta z_j|^2\ge A j,\qquad ac\le A\le a C. \tag{1}
```
Here $`\Delta`$ is forward horizontal difference. Indeed (2) of the reset note sums on that interval with vanishing normalized endpoint error. This also works if its length times $`q`$ tends to a fixed positive number. A fixed integer shift of the interval does not change any limiting average.

Below all large depths are chosen **before** the final limit $`q\to0`$. Constants written as fixed are independent of those large depths unless otherwise indicated.

## 2. Transferring energy and height estimates

Here are conventions for both changes. For a fixed finite depth, use scaled heights $`b_{j,i}`$ and tangential offsets
```math
 t'_{j,i}=2a q f_{j,i}+q^2 w_{j,i},\qquad U_{j,i}=f_{j,i}+q w_{j,i}/(2a).
```
In the constructions $`f`$ is bounded and varies by $`O(q)`$ in each horizontal step. The corrections have bounded increments and $`q w`$ is bounded. Bounds here may depend on depth and on all choices made before sending $`q`$ to zero. Along a row the squared length of a step minus one, divided by $`2q^2`$, is
```math
 \Delta w_{j,i}+\frac{2a}{q}\Delta f_{j,i}
 +\tfrac12(\Delta b_{j,i})^2-ja\delta_{i+1}/q^2+o(1). \tag{2}
```
Indeed the components of the step are $`1+\Delta t'-ja\delta_{i+1}+O(q^3)`$ and $`q\Delta b+O(q^2)`$ in the outgoing side frame. On diagonals it suffices that the child height exceed each parent height plus the absolute difference of their $`U`$ values by a fixed positive amount. More precisely it suffices to use the signed phase difference from the two original diagonal inequalities. A parent and child with the same index require $`b_{\rm child}+U_{\rm child}> b_{\rm parent}+U_{\rm parent}`$, the other diagonal requires $`b_{\rm child}-U_{\rm child}>b_{\rm parent}-U_{\rm parent}`$. A fixed positive margin on these comparisons makes squared distances strictly above one, by their leading terms of order $`q`$. These tests also hold against the unchanged top and ends, with their actual phases.

For (2) define the required energy
```math
 R_{j,i}=ja\delta_{i+1}/q^2-(2a/q)\Delta f_{j,i}.
```
When the mean of $`g_i=\tfrac12(\Delta b_{j,i})^2-R_{j,i}`$ on a block of steps is strictly positive with fixed margin, start $`w`$ at zero and set $`\Delta w=\bar g-g_i`$, where $`\bar g`$ is that mean. This returns to zero. Whenever $`R_{j,i}\le B`$, $`B\ge1`$, one may ensure
```math
 |w_{j,i}|\le 2(B+1)\cdot\text{block length}, \tag{3}
```
independently of large positive energies. In fact prescribe the differences $`\xi-g_i`$ with $`0<\xi\le1`$ at most the margin, and raise some of the negative differences toward zero so the sum is zero. The sum of all positive differences is at most $`(B+1)`$ times the length. This proves (3), with bounded increments for fixed depth. We always include an outgoing step at block joins. For a finite open arc the row endpoints can have $`w=0`$, working on the internal steps of that row.

We use limiting laws on blocks to realize a common strict energy margin. The following details apply whenever the height rule uses bounded continuous functions of fixed windows and finite random choices. On a block use independent copies of the rule in consecutive pieces of a fixed large length $`R`$. For propagation through $`n`$ rows, use empty buffers of width at least $`2n+4`$ at each end and force the residual part of the rule at the seam to vanish when needed. For a nonnegative field required to be nondecreasing to both children, set this part to zero in the buffers and take descending minima with the children, with zero as lower bound. A terminal field at the fixed top, if needed, need only dominate the requests to it. This alters a bounded number $`O(n)`$ of entries at each end, plus a uniform $`o(1)`$ on the rest in case the old limiting inequalities had $`o(1)`$ errors. This follows by induction downwards. For rules given by propagating marks, omit marks whose descendants could reach a seam. When an additional field is the unaltered baseline on all columns, the buffers can leave that baseline in place. Remainders shorter than $`R`$ give vanishing errors on growing blocks. The effect on the means for fixed depth is $`O_n(1/R)+o(1)`$ with constants allowed to depend on the data of the rules. Random periodic patterns always have uniform starting residue. Thus expected means agree with the limiting computations to arbitrary accuracy, first choosing $`R`$ large, then $`D`$ large. Variances of the means are $`O_{n,R}(1/\text{length})`$, by independence beyond neighbouring pieces. All finitely many strict inequalities for the means hold for some choices on that block. Choices on distinct blocks need not be simultaneous probabilistic events. Seam buffers make them separately implementable. If a uniform statement failed, pass to a sequence of failing blocks and a subsequential stationary limit as in (1). An assignment with the stated limiting margins and the preceding implementation then contradicts failure. We give the places where different lengths are used below.


## 3. Short arcs with little height cannot occur

We claim there are fixed $`T>1`$, $`\rho,\beta>0`$ such that for every sufficiently large fixed $`m`$, on every arc of $`L+1`$ consecutive indices, for all sufficiently large diameters,
```math
 L=\left\lceil\frac{T}{mq}\right\rceil,\qquad
 \boxed{\quad \#\{i\text{ on the arc}:z_{m,i}\ge\rho m\}\ge\beta(L+1).\quad} \tag{4}
```

### The phase profile

Use side indices $`0,\ldots,L`$ on the arc, moving indices $`0\le i\le L-j`$ in each row $`0\le j<m`$. Let $`b>0`$ be less than $`r_*/4`$. At the strict local minima of the phase sequence among indices $`2,\ldots,m-2`$ set $`\ell_j=b`$, otherwise $`\ell_j=0`$. At its strict local maxima in that range set $`r'_j=b`$, otherwise $`r'_j=0`$. For $`0\le x\le1`$ let
```math
 f_j(x)=u_j+b(1-2x)+(1-x)\ell_j-x r'_j\quad(0\le j<m),\qquad
 f_m=u_m,\qquad
 W_j(x)=\sum_{s=1}^j |f_s(x)-f_{s-1}(x)|.
```
Use $`f_{j,i}=f_j(i/L)`$. At $`x=0`$ this raises only the minima in addition to a uniform translation. Each complete minimum through $`m-2`$ saves $`2b`$ of variation by row $`m-1`$, since its two incident steps are shortened and such pairs of steps are disjoint. At $`x=1`$ the analogous assertion holds for the maxima. The last step costs at most $`r_m+b`$. Therefore by convexity there is $`c_0>0`$, independent of $`m`$, such that
```math
 W_m(x)\le V_m-c_0m \quad(0\le x\le1) . \tag{5}
```
At the two ends, with a possibly smaller fixed $`c_0>0`$,
```math
 W_j(0)-f_j(0)\le V_j-u_j-c_0(j+1),\qquad
 W_j(1)+f_j(1)\le V_j+u_j-c_0(j+1)\quad(0\le j<m). \tag{6}
```
Indeed $`W_j`$ at the left saves at least $`2b`$ times the number of minima through $`j-1`$ and the translated phase is at least $`u_j+b`$. This yields the bound for large $`j`$ by the positive lower density, and the $`b`$ alone handles a bounded initial set. The proof on the right uses the maxima. All functions $`W_j`$ have bounded Lipschitz constants for fixed $`m`$.

Take $`\eta>0`$ smaller than $`c_0/10`$ and let $`R_0=c_0m/3`$. We will use scaled heights
```math
 b_{j,i}=W_j(i/L)+(j+1)\eta+G_{j,i},\qquad 0\le j<m.
```
The nonnegative fields $`G`$ are nondecreasing towards both children within the patch up to uniform $`o(1)`$. They vanish along the two stepped ends and, at the last changed row, are at most the residual at either relevant top child plus $`R_0+o(1)`$. Require
```math
 \max_{j,i}|q w_{j,i}/(2a)|<\eta/8 . \tag{7}
```
Then all internal diagonals are strict by the $`\eta`$ margin, since neighbouring evaluations of $`f,W`$ at different arguments cost $`o(1)`$. At the top use (5) including its last phase step, and $`m\eta+R_0<c_0m`$. At the left end the unchanged child $`(j+1,-1)`$ has height minus phase at least $`V_j-u_j-o(1)`$, using the monotonicity of $`V-u`$ and nonnegativity of the old residual up to $`o(1)`$. At the right end the unchanged child $`(j+1,L-j)`$ has height plus phase at least $`V_j+u_j-o(1)`$. Apply (6) in each case, using $`i/L=1-o(1)`$ at the right. The stepped shape means no moved child has an unchanged lower parent. The initial and terminal same-row steps against unchanged sites gain a horizontal amount of order $`q`$ by the shift of at least $`b`$ at each end. Endpoint corrections are zero. Thus (2) remains to be achieved inside each changed row.

### Recovering energy after truncation

A bound for the additional requirement in (2) is
```math
 -(2a/q)\Delta f_{j,i}\le 8ab\,m/T=:D_0 m/T.
```
Divide the arc into $`J_0`$ consecutive intervals as equally as possible. Intersect each with each moved row and assign steps by their left endpoints. At full length, through any of these subintervals first suppose the limiting law of (1) satisfies
```math
 \mu=\mathbb E\min(z_{m,0},K m)\le \tau m .\tag{8}
```
Here $`K\ge1`$ is increased if necessary so $`S_m\le Km`$. On that law put
```math
 H_j=(z_j-(S_m-S_j))_+,\qquad U_j^c=\min(z_j,S_m),\qquad 0\le j\le m.
```
Each child in $`H`$ dominates **both** parents, $`H_m=z_m`$. The array $`U^c`$ obeys the original prices by truncation. The telescoping product inequality from (4) of the switch note gives
```math
 \sum_{j\le m} E_j(U^c)
 \le \mathbb E (U_m^c)^2 + S_m\mathbb E U_m^c\le 2Km\mu.
```
For any $`0<\epsilon<1`$, the two nonnegative contributions to an absolute difference of $`z_j`$, split at $`S_m-S_j`$, give
```math
 E_j(H)\ \ge\ (1-\epsilon)E_j-\epsilon^{-1}E_j(U^c).
```
Indeed the other, truncated difference is bounded by the absolute difference in $`U^c`$; apply $`2xy\le\epsilon x^2+\epsilon^{-1}y^2`$ to the original difference and that truncated difference. Consequently
```math
 \sum_{j=0}^{m-1}
 \big(Aj+D_0m/T+1-E_j(H)\big)_+
 \le \epsilon a C m^2/2+D_0m^2/T+m+2K\tau m^2/\epsilon . \tag{9}
```
Choose $`\epsilon`$ small, $`T`$ large and $`\tau>0`$ small, all fixed, so for all sufficiently large $`m`$ this is less than $`R_0^2/3`$.

Use $`G=H`$ plus a pulse. Choose a row $`s`$ in $`[0,m-1]`$ and add zero below it, alternating $`0,R_0`$ at $`s`$ with uniformly random parity, and $`R_0`$ everywhere above it through $`m-1`$. The field satisfies the required monotonicity and top comparison. The mean energy gain at $`s`$ is exactly $`R_0^2/2`$ by cancellation of the cross term. On all other rows the pulse leaves the energy unchanged. By (9) choose probabilities of the different $`s`$ so that on every row the final energy is at least $`Aj+D_0m/T+1`$. In the finite construction the term $`W_j(i/L)`$ in the heights contributes only $`o(1)`$ to energies. Use §2 to realize these averages with margin at least $`1/2`$, including zero buffers in $`G`$ at all seams and at both ends. On the physical array the $`H`$ terms can be computed with the actual residuals and then projected by descending minima. The weak monotonicity errors are uniformly $`o(1)`$ before buffering. At the top use $`(z_m)_++R_0`$ for the purpose of these minima. The stepped ends cost at most $`O_m(1)`$ discarded sites per row.

Now fix $`J_0`$ so large that (3) implies (7) on each such subinterval. This is possible since $`R_{j,i}\le (a C+D_0)m`$ and the lengths times $`q`$ converge to $`T/(J_0m)`$. Correct on the subintervals with zero endpoint values at their joins. The estimates allow the last $`O(m)`$ differences in the lengths between rows. Test (2) gives strict horizontal gains on every internal step.

If (4) fails, with sufficiently small fixed $`\rho,\beta>0`$, select a sequence at fixed $`m`$ with fewer than $`\beta(L+1)`$ such sites. On each subinterval the limiting expectation in (8) is at most $`(\rho+2KJ_0\beta)m`$, by splitting the finite averages at $`\rho m`$ and using the vanishing negative parts of the residuals. Choose the constants with this less than $`\tau m`$. The preceding construction would give a strict change on this arc.

For completeness, every changed point lies in the old hull. The positive lower bound $`\eta`$ in scaled height at the wall and bounded scaled tangential displacements give strict inclusion by the support argument in §4 of [SWEEP.md](SWEEP.md). The fixed-depth non-wall rows already have positive unscaled depth. All possible limiting neighbours at distance one are accounted for by the local triangular positions, using unchanged buffers and the top as well. Indeed around each moved non-wall limit site its six lattice neighbours are present. Any additional distance-one point would be closer than one to a listed neighbour. At the wall the interior part of the unit arc between the two first-row positions is covered by open unit disks of those positions. Other unlisted sites therefore cannot interfere. All unchanged distances involving old interior sites were strict on the lower side in the finite packing. The only remaining unit contacts are on paths of old wall sites. Open these from the ends inside the hull and contract as in the proof note. This contradiction proves (4).


## 4. A cyclic change using the high sites

Fix $`d>0`$ with $`d<\min(1,r_*/4)`$. Choose $`m`$ large and put $`n=20m`$. Use constant phases
```math
 f_0=f_1=d\,\operatorname{sign}(u_2),\qquad f_j=u_j\ (j\ge2).
```
Write $`V'_j`$ for their cumulative variation, so $`V'_0=V'_1=0`$ and $`V'_j=V_j-d`$ for $`j\ge2`$. With these phases the turning prices are unchanged except that $`\pi'_2=\pi_2-2d`$. The free step and the other step keep the same indexing. At the fixed top the new residual is $`z_n+d`$. The rows below it will have heights
```math
 b_j=V'_j+\ell_j^*+Z_j
```
where $`Z`$ satisfies the new prices with a top of $`z_n`$ up to $`o(1)`$. We use a common allowance independent of the construction of $`Z`$,
```math
 \ell^*_0=d/16,\qquad \ell^*_1=d/8,\qquad
 \ell^*_j=d/4+(j-2)d/(4n)\quad(2\le j<n).
```
For the expansion and single-row rules below use $`Z_n=z_n+d/2`$ instead of $`z_n`$ for the comparison. This still leaves the required top margin because $`\ell^*_{n-1}<d/2`$. The constant increments ensure all signed diagonal tests if the corrections $`|q w/(2a)|`$ on rows 0 and 1 are at most $`d/100`$ and on the later rows are $`o(1)`$ as $`q\to0`$ at fixed $`n`$.

### Early marks

Use the column convention of §1. For a mark at site $`(s,i)`$, $`s=0,1`$, its cap is the minimum of $`z_{n,l}`$ plus the sum of **new** prices on a path from that site to $`(n,l)`$. With the choice of small $`\rho`$ in (4), there are fixed $`\gamma,\beta'>0`$ with the following property. On every interval of length between $`2(L+1)`$ and $`4(L+1)`$ the fraction of caps at least $`2\gamma m`$ in each early row is at least $`\beta'`$, for all sufficiently large fixed $`m`$ and sufficiently small $`q`$.

Here is the cap comparison. Of the steps from $`m+1`$ through $`20m`$ at least $`4m`$ have one sign and price at most $`P`$ for a fixed $`P\ge1`$, by $`S_n\le Kn`$. Suppose this sign is positive. Choose $`\alpha>0`$ small with $`4P\alpha<\rho/4`$ and $`4\alpha<1`$, and $`\gamma>0`$ so small that $`3\gamma/r_*<\alpha/2`$ and $`6\gamma<\rho/2`$. If $`z_{m,x}\ge\rho m`$, consider a column $`i`$ with $`2\alpha m\le i-x\le3\alpha m`$. A path from $`(s,i)`$ of cost below $`3\gamma m`$ turns at most $`1+3\gamma m/r_*`$ times, counting a possible free turn on the first step. At row $`m`$ its column $`y`$ therefore lies between $`x`$ and $`x+4\alpha m`$ for large $`m`$. Follow its suffix instead from $`x`$, turning on $`y-x`$ additional unused positive steps among the indicated $`4m`$. It has the same terminal column and costs at most $`3\gamma m+4P\alpha m`$ from row $`m`$. By the original inequalities the terminal residual there is at least $`(\rho-3\gamma-4P\alpha)m-o(1)>2\gamma m`$. Paths of cost at least $`3\gamma m`$ already give the cap bound by $`z_n\ge-o(1)`$. Reflect for the other sign. In particular one may use just **one fixed integer shift** from $`x`$, in the stated range and with the chosen sign. Thus the high sites count with no multiplicity loss. Allowing for the fixed translations of the different rows, every indicated long interval has room for one whole shifted arc from (4). This proves the claim, for example with $`\beta'=\beta/5`$.

For each early row $`s`$ use a potential mark value
```math
 M_{s,i}=\min\{\gamma m,\ (\text{cap at }(s,i))_+\}.
```
The cap here can always be computed with $`(z_n)_+`$ to avoid small negative values. In the finite construction the caps are continuous local functions, and these mark values can be propagated to the top with that harmless correction. Use one of two early rules, indexed by $`s`$. Start with $`Z_0=Z_1=0`$ and $`Z_j=z_j`$ for $`2\le j<n`$. Use independent fair bits at row $`s`$ for giving the site value $`M_{s,i}`$ or zero. Increase later rows by propagating the requests with the new prices, taking maxima with the baseline. The weak inequalities follow from the cap test and the original inequalities from row 2 onwards. On the marked row the expected half squared difference on a step is at least $`(M_{s,i}^2+M_{s,i+1}^2)/8`$ by independence. Therefore, on the indicated long intervals the expected mean energy on row $`s`$ is at least $`\beta'\gamma^2 m^2/4-o(1)`$ before the buffer loss. The other early row needs only nonnegative energy in this rule.

### Paying for the marks on later rows

At a horizontal step in row $`j\ge2`$ write $`l\le u`$ for the original sorted residuals in the limit, and let
```math
 B(l,u)=(u-l)|[l,u]\cap[0,\gamma m]|.
```
Either early rule loses at most $`B(l,u)`$ from the old half squared difference. Indeed the updates are increases to values at most $`\gamma m`$ wherever changed. Any reduction in the absolute difference is therefore at most that intersection length.

A separate rule takes rows 0 and 1 zero and
```math
 Z_j=z_j+\frac d4-\frac{d}{4H}(H-S_j-z_j)_+,\qquad
 H=S_n+\gamma m,\qquad 2\le j<n .
```
It respects the prices since $`S_j+z_j`$ is nondecreasing along both kinds of step. The top allowance $`d/2`$ suffices. This gains at least $`d B(l,u)/(4H)`$ on every step from row 2 onwards, by expansion of the square. Finally, a rule to gain at a single row $`s\in[2,n-1]`$ adds zero to $`z_j`$ before $`s`$ starting at row 2, alternates additions $`0,d/4`$ with uniform parity at $`s`$, then adds $`d/4`$ everywhere above it. Use rows 0 and 1 zero. This leaves all late energies unchanged except for mean gain $`d^2/32`$ on row $`s`$.

Choose a constant $`B_0`$ so large that
```math
 B_0\beta'\gamma^2/4>a C+3 .
```
Use each early rule with probability $`B_0/m^2`$, the separate expansion rule with probability $`1/2`$, and spread the remaining probability equally over the single-row rules. For sufficiently large $`m`$ the remaining probability exceeds $`1/4`$, and $`2B_0/m^2<d/(8H)`$ since $`H=O(m)`$. The expected gain over the old energies in every late row is therefore at least $`d^2/(128n)`$ **on each step** in the limiting calculation. The early rules give both early rows mean energy greater than $`aC+2`$ on every indicated long interval. The separated additive allowances do not change any horizontal differences.

### Two lengths for correcting the horizontal steps

Tile the cycle into long intervals of lengths between $`2(L+1)`$ and $`4(L+1)`$, possible since $`k\sim\pi D`$. Independently in each, partition into short intervals of lengths between $`L_D`$ and $`2L_D`$ as in (1) through row $`n`$. This is possible for all sufficiently small $`q`$. Use the independent finite pieces of §2 in each short interval. On each such interval realize the following at once:
1. Every late row has positive margin over its requirement, using (1) and the mean gain bounded below by $`d^2/(128n)`$.
2. On each of rows 0 and 1 the mean energy is at least the predicted lower bound using the average of $`B_0 M_{s,i}^2/(4m^2)`$ on that **short** interval, less $`1/2`$.

For clarity, the second test uses the actual caps and allows the mean there to vanish. The complete-interval bound on $`M^2`$ is needed only on aggregating to a long interval. The random choices are made in pieces of fixed length, so their losses in both assertions are arbitrarily small for fixed $`m,n`$ by taking large pieces. At all seams leave the expansion and single-row additions under control by setting the added part to zero in the end buffers at every variable row and using descending minima on it within each piece. In the expansion rule the added part is nonnegative and nondecreasing on both steps up to $`o(1)`$, so this costs only a bounded number of entries at each end and uniform $`o(1)`$ elsewhere. This applies also to the nondecreasing additions in the single-row rules. Early marks are omitted near seams as in §2 and never reach those buffers. All rules agree there with the baseline of zero on the first two rows and original residuals above. At rows 0 and 1 of the finite array the baseline is exactly zero in these new coordinates. The same uniform estimates apply if $`z_j`$ is initially replaced by its nonnegative part to handle $`o(1)`$ errors. The random choices and buffers can be made in common side indices using the fixed row translations between the index conventions. This verifies the spatial joins.

Apply (2)–(3) to each late row on each short interval. Here $`\Delta f=0`$ and $`qL_D\to0`$, so the corrections to $`U`$ are $`o(1)`$. On rows 0 and 1 use instead the whole long interval. By the lower bound on the fraction of caps, both rows have mean energy above $`a C+1`$ there. By (3) their corrections to $`U`$ have absolute value $`O_{a,C}(T/m)`$, which is less than $`d/100`$ for sufficiently large $`m`$. The choice of $`m`$ could be made this large at the outset. This proves all the required horizontal and diagonal inequalities, with strict margins after passing back to physical distances.

All changed wall sites have strictly positive scaled height at least $`d/16`$. As at the end of §3 they and the changed non-wall sites lie in the original hull and have no possible unlisted limiting unit neighbours. Every wall site was changed in this construction, and every remaining original pair is strictly separated. Contraction strictly reduces the diameter. This contradiction completes the proof.

## 5. Scope

The argument uses only the strictly filled polygon setting and the stated hypotheses on the complete rows once the input results of §1 have been established. A local limit equal to a triangular half-plane would by itself give neither the uniform accuracy $`O(D^{-1/2})`$ nor a common leading shifted phase in each full row of the finite polygons. The argument does not establish those hypotheses for all minimizers.
