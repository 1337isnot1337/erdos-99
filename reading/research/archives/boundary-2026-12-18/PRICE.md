> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/PRICE.md) · source SHA-256 `6e30b5b6c38d66fa0dd23e196cdd0d71eff23eda3bb48ec7951cc2a0f9f2ab7e`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Vanishing phase changes and delayed starts

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This note is conditional on the cyclic array assumptions of [RESET.md](RESET.md). It removes the fixed loss in the comparison of that note. A different construction controls the resulting weights uniformly in depth. All results here concern the case $`u_1=0`$, $`\liminf r_j>0`$, $`V_j\le Kj`$, after the earlier exclusions.

## 1. A law and weights on the infinite array

Use the notation and column convention of [WINDOW.md](WINDOW.md). The array is nonnegative with $`z_0=0`$, and the two inequalities on the step to row $`j`$ are
```math
 z_{j,i}\ge z_{j-1,i},\qquad z_{j,i+\sigma_j}\ge z_{j-1,i}-2r_j,\qquad \sigma_j\in\{-1,1\}.
```
Each row has a fixed uniform bound, allowed to depend arbitrarily on $`j`$. The normalized turns belong to $`[c,C]`$. Write $`E_j=\frac12\mathbb E|\Delta z_j|^2`$, where $`\Delta`$ signifies forward difference in the column. Let $`b\ge2`$ be the first positive jump. There is a stationary law on the original fixed-window limits, a scalar $`A\in[ac,aC]`$ and nonnegative weights $`\lambda_j`$ for $`j\ge1`$ such that
```math
 E_j\ge Aj,\qquad \lambda_j(E_j-Aj)=0,\qquad
 \sum_{j<b}\lambda_j Aj=1.\tag{1}
```
For each finite $`m`$ and each admissible change $`Z`$ of rows $`1,\ldots,m-1`$ keeping the top $`m`$ and the bottom zero, one has
```math
 \sum_{j<m}\lambda_j E_j(Z)\le\sum_{j<m}\lambda_j Aj=:W_m .\tag{2}
```
This applies to continuous stationary finite-window rules with independent bits or finite mixtures. On **each individual array of the support**, no such change confined to a finite horizontal interval can increase the weighted sum of horizontal energies on the affected steps. Randomized choices are allowed in this assertion as well.

We also have a derivative inequality. For a fixed $`m>b`$ consider continuous finite-window functions $`T_{j,i}`$ in $`[0,1]`$ on rows $`b\le j<m`$, stationary in the column, such that for each step within these rows of price $`p=0`$ or $`2r_j`$,
```math
 T_{\rm child}-T_{\rm parent}
 \le C_T(z_{\rm child}-z_{\rm parent}+p) . \tag{3}
```
It suffices that this hold on all inputs satisfying the original array constraints, with $`C_T<\infty`$ allowed to depend on the test. Then for a common $`C_0`$ independent of the test and horizon,
```math
 -\sum_{b\le j<m}\lambda_j\mathbb E(\Delta z_j\,\Delta T_j)\le C_0 . \tag{4}
```
The inequality holds for finite mixtures of these tests. In particular one may average over translates of a periodic rule with an arbitrary finite period, measuring the differences averaged over the period. The period variant in (2) is also allowed.

### Proof

Use §3 of the reset note with horizon $`n>b`$ and fixed $`d\in(0,\min(1,r_b/4))`$. In the separation argument use as target on row $`j`$ the **mean curvature requirement** $`Aj`$, with $`A`$ equal to $`a`$ times the mean normalized turn of the selected interval in the limit. In detail, subtract $`ja`$ times the interval mean of $`\delta_{i+1}/q^2`$ in the finite test, in place of the old mean energy. A strict excess above this requirement is exactly what the cumulative tangential correction in §3 there needs. The mean on a shifted interval has the same limit for any fixed shift. Include the turns in the weak limit. By the original tangential step inequality and vanishing end error one has $`E_j\ge Aj`$. The block construction tests periodic rules as well by using uniform starting residue in each block. The resulting comparison is to $`W_n`$ rather than to the possibly larger weighted original energy. A possible weight on row zero has target zero and can be dropped since its new energy is nonnegative.

The same baseline as in §4 of the reset note, $`Y_j=(z_j-2d)_+`$ below $`b`$ and $`Y_j=z_j+d`$ from $`b`$ onwards, is feasible with the modified prices. The normalization in (1) is possible. If only row zero had weight, an independent choice of $`0,d`$ on that row below constant rows $`d`$ through $`b-1`$ would suffice. If there are weights only from $`b`$ onwards, subtract $`d`$ with truncation below a chosen such row and independently with probability $`1/2`$ there as in the reset note. This gains $`d^2/4`$ on that row, with no loss on other weighted rows.

On the bounded early rows the total weighted loss of the baseline is at most $`C_0 d`$, uniformly by the normalization and $`A\ge ac`$. All later differences are unchanged. Hence the weighted surplus above targets is at most $`C_0d`$. The derivative bound supplies a uniform bound for each fixed weight as $`d`$ varies.

To obtain it, lower $`Y_j`$ by $`dT_j`$ on rows $`b,\ldots,m-1`$, leaving the other rows alone, for $`m\le n`$. At the first jump the straight inequality is automatic. On the turning step a parent of height at least $`2d`$ lost $`2d`$ and the price decreased by $`2d`$, and a smaller parent became zero. Thus lowering the child down to $`z_b`$ is allowed. Internal edges work by (3) for $`dC_T\le1`$ and the top step only improves. This proves (4) on these laws by expanding the squares against the baseline, dropping nonnegative quadratic terms and dividing by $`d`$. In particular put
```math
 T_{j,i}=(H-2V_j-z_{j,i})_+/H,\qquad H=M+2V_m,\quad M>0.
```
The field does not increase on either edge since $`z+2V`$ does not decrease. On a horizontal step of endpoints $`l\le u`$ the negative product in (4) is at least $`(u-l)|[l,u]\cap[0,M]|/H`$. Therefore
```math
 \sum_{b\le j<m}\lambda_j
 \mathbb E\big[(u-l)|[l,u]\cap[0,M]|\big]\le C_0(M+2V_m).\tag{5}
```
Taking $`m=t+1`$ and $`M`$ above the fixed upper bound of row $`t`$ bounds $`\lambda_t`$ by $`E_t\ge atc`$. This is the fixed-row bound we need.

Take $`n\to\infty`$, $`d\downarrow0`$ along a common sequence, extracting limits of laws, $`A`$ and all fixed weights. All coordinates used have compact ranges. The surplus estimate proves (1). Equations (4) and (5) pass on fixed horizons. To see (2), make a proposed change with top $`m\ge b`$ on the approximating laws, projecting continuous rules to the original price bounds by nonnegative truncation followed by descending minima with the children plus prices. This preserves the desired limits. Take its baseline modification through $`m-1`$ with the modified top and keep the baseline elsewhere. Above the changed rows the original energies dominate the targets. The early errors disappear with $`d`$. Tests with smaller horizons follow by using a larger horizon and keeping the other rows unchanged.

Finally, finite strict gains on individual arrays are excluded by the open-cylinder argument of §3 of the window note, since the original array has equality in (2). One detail for arbitrary finite proposals is that their feasibility can be restored continuously near the original input. Use a box holding the changed outputs with the exterior fixed, and first impose lower bounds from the bottom and fixed predecessors by maxima in increasing row order. The minimal feasible floors from these fixed data alone are bounded by the original array. Now impose upper bounds from the children and fixed top by descending minima. These upper bounds preserve all the floors, and the final values satisfy the edge bounds. At the original finite proposal the two corrections do nothing. Thus a strict gain would persist in a neighbourhood. This concludes the proof.


## 2. Tail bound and second moment

Pick $`1\le s<b`$ with $`\lambda_s>0`$. The cap estimate of §4 of the reset note applies with the **original** heights and prices in this law. We give the details. For $`m>b`$ the cap $`C_{s,i}^{(m)}`$ is the minimum over paths from $`(s,i)`$ to row $`m`$ of terminal height plus the path cost. Raise $`z_s`$ independently at each site with probability $`1/2`$ to the larger of its current value and $`\min(M,C_s^{(m)})`$. Propagate the increases by maxima. This requires no change to the top and only increases values up to $`M`$. For $`M`$ larger than twice the uniform bound on row $`s`$, the conditional variance on that row gives at least $`M^2\mathbb P(C_{s,0}^{(m)}\ge M)/16`$ in mean energy. All weighted losses at rows before $`b`$ are bounded by (1). Each loss on the later rows is at most $`(u-l)|[l,u]\cap[0,M]|`$. Equations (2) and (5) imply
```math
 \mathbb P(C_{s,0}^{(m)}\ge M)\le C_1(M+m)/M^2.
```

For fixed $`F<\infty`$, $`j\ge b`$, and all large $`T`$ use $`m=\lceil 10(j+T)\rceil`$. Among the steps after row $`j`$ at least $`m/4`$ have the same sign and $`r_k\le R`$, for a fixed $`R\ge 1`$ since $`V_m\le Km`$. Let this sign be positive, reflecting if necessary. For constants $`\eta=1/(100R)`$ and $`\gamma>0`$ small enough, a high entry $`z_{j,x}\ge T`$ gives
```math
 C_{s,i}^{(m)}\ge\gamma T\qquad
 (x+2\eta T\le i\le x+3\eta T).\tag{6}
```
Indeed let $`r_k\ge\epsilon>0`$ past a fixed index $`j_0`$. On a path of cost $`<\gamma T`$ at most $`j_0+\gamma T/(2\epsilon)\le\eta T`$ steps turn. Its row $`j`$ column is between $`x`$ and $`x+4\eta T`$. Starting at $`x`$ use the same suffix with enough additional positive turns from the chosen steps to end in the same column. Its terminal height is at least $`(1-\gamma-8R\eta)T\ge\gamma T`$. This proves (6), which works for any starting row $`s\le j`$. Counting the indicated caps and using stationarity gives
```math
 \mathbb P\left(\max_{|i|\le FT} z_{j,i}\ge T\right)\le C_F(T+j)/T^2.\tag{7}
```

Put $`Q_j=\mathbb E z_{j,0}^2`$. For every large $`j`$ we have, uniformly for $`M\le C_2 j`$,
```math
 \mathbb E[(z_{j,0}-M)_+^2]\ge A j(j+1)/2 - O_{C_2}(j^{3/2})\qquad(M\ge0).\tag{8}
```
To see this, if $`Q_j\le C_3 j^2`$, then $`\mathbb E z_{j,0}=O_{C_3}(\sqrt j)`$. Integrate (7) from $`\sqrt j`$ to $`j`$ and use Cauchy-Schwarz with (7) at $`j`$ for the part above $`j`$. Since the array is nondecreasing in columns, the telescoping argument of §2 of the window note gives
```math
 Q_j\ge\sum_{i\le j}E_i-2V_j\mathbb E z_{j,0}.
```
Subtracting $`M`$ with truncation loses at most $`2M\mathbb E z_{j,0}`$. If $`Q_j>C_3 j^2`$ use the triangle inequality in $`L^2`$, choosing $`\sqrt{C_3}>C_2+\sqrt A+1`$.

## 3. Delaying a horizontal pattern

In fact the weights are uniformly bounded and
```math
 w_m=\frac{W_m}{A m(m-1)/2}\quad\text{has a finite limit as }m\to\infty . \tag{9}
```
For $`1\le k<m`$ and $`l=m-k`$, place sites of residual height $`(z_{l,i}-2V_m)_+`$ on one residue class modulo $`k+1`$ in row $`l`$. Use zeros elsewhere in that row and in all preceding rows. Carry every placed height unchanged to all its descendants through row $`m-1`$. The actual top $`z_m`$ dominates the requests since their original ancestors have cost at most $`2V_m`$ along any path to them. Within each row the descendants of one mark occupy a consecutive interval of length at most $`k`$, and distinct marked intervals are separated by at least one zero. Consequently the expected energy in **each** row $`l,\ldots,m-1`$ after averaging the starting residue is
```math
 \mathbb E[(z_{l,0}-2V_m)_+^2]/(k+1).
```
Apply (2) and (8). For $`1\le k\le\sqrt m+2`$ and large $`m`$,
```math
 \sum_{i=m-k}^{m-1}\lambda_i
 \le (k+1)(1+O(m^{-1/2}))w_m .\tag{10}
```
Taking $`k=1`$ bounds individual weights by $`3w_m`$ at $`i=m-1`$. To bound $`w_m`$, take $`l=t^2`$ and $`m=(t+1)^2`$. In (10) one can use $`k=2t+1`$ since the same proof uses only $`k=O(\sqrt m)`$, with the implicit constant fixed. Then
```math
 W_m-W_l\le A(m-1)(k+1)(1+O(1/t))w_m
 \le \big[A(m(m-1)-l(l-1))/2+O(m)\big]w_m.
```
Thus $`w_m\le (1+O(1/t^2))w_l`$ for successive squares. This bounds the sequence at squares and gives a limit there by summability of all positive increments. Between squares monotonicity of $`W_m`$ gives the same limit. This proves (9) and the uniform weight bound. In particular $`\limsup_j\lambda_j\le 2\lim_m w_m`$.


## 4. The limiting mean weight is positive

Suppose instead $`\lambda_j\to0`$, in particular the case $`\lim w_m=0`$. For every large $`j`$ there is positive probability that $`z_{j,0}\ge 2j`$. Otherwise (7) integrated to $`2j`$ gives $`Q_j=O(j\log j)`$, contradicting (8). Almost surely there are only finitely many powers of two $`T`$ with $`\max_{|i|\le T}z_{T,i}\ge T`$, by (7) and summability. There exist arbitrarily large such **last** powers on arrays in the support. In fact take $`j`$ itself a large power of two with the indicated event and choose a sample in the support with a finite last power.

Fix such a last power $`T`$ and high entry. Use (6) with $`m=20T`$ and $`j=T`$. On a fixed positive multiple of $`T`$ consecutive sites of row $`s`$ use independent increases to $`\gamma T/2`$ with probability $`1/2`$ and propagate as before. The expected gain at this row in the weighted sum is at least $`c_4 T^3`$ for $`T`$ large since the original row is bounded. All altered steps lie in $`|i|\le 30T`$ and all the original heights there through row $`m`$ are bounded by $`64T`$, by monotone columns and the choice of the last scale.

The original unweighted sum of energies in the affected box is $`O(T^3)`$. Indeed sum the inequality $`x(y+2r_j)\ge v^2`$ for pairs of children of a common parent $`v`$ in the fixed interval, naming the straight child $`x`$. Subtract the products from the mean squares of the two children. Each row contributes a boundary cost $`O(T^2)`$ and a cost $`O(r_j T^2)`$ besides the difference of sums of squares. Telescope and use $`V_m=O(T)`$. Therefore the weighted loss is $`o(T^3)`$, by smallness of all sufficiently late weights and the uniform bounds on each of the remaining finitely many rows. This contradicts local maximality in (2). We have proved
```math
 0<w:=\lim_m w_m<\infty .
```

In fact
```math
 Q_m\sim\sum_{j\le m} E_j\sim A m^2/2.\tag{11}
```
For the upper bound fix a small $`\delta>0`$ and a large integer $`l`$. In $`[l,(1+\delta)l]`$ there exists a block of consecutive indices $`[t,t+k)`$ with $`k=\lfloor\sqrt l\rfloor`$ on which the mean weight is at least $`w-o(1)`$ as $`l\to\infty`$. The overall arithmetic mean tends to $`w`$ there by summation by parts from (9) (the errors on partial sums of $`i\lambda_i`$ are uniformly $`o(l^2)`$ on this range). Partition into such blocks and use bounded weights for the remainder. Apply the delayed start at $`t`$ with top $`m=t+k`$. By (2), $`\mathbb E[(z_{t,0}-2V_m)_+^2]\le (1+o(1))A m^2/2`$. This bounds $`Q_t=O(t^2)`$ by the triangle inequality. By (7) as in §2, $`\mathbb E z_{t,0}=O(\sqrt t)`$, so the cost of truncating the second moment in this way is $`O(t^{3/2})`$. Thus $`Q_l\le Q_t\le(1+o(1))A(1+\delta)^2l^2/2`$. Let $`\delta\downarrow0`$ and use (8), (1) and the telescoping inequality in §2 to conclude (11).


## 5. An integrable maximal height

For $`F<\infty,\rho>0`$ let
```math
 X=\sup\left(\{T=2^l:l\in\mathbb Z_{\ge0},\
       \max_{|i|\le FT} z_{T,i}\ge \rho T\}\cup\{0\}\right).
```
Then
```math
 \mathbb E X<\infty .\tag{12}
```
In particular this improves the weak tail estimate from (7), which by itself would not ensure a finite first moment.

Fix $`\rho>0`$, replacing it by $`\min(\rho,1)`$ if needed. If $`z_{T,x}\ge\rho T`$ with $`T`$ large, apply (6) at that site with threshold $`\rho T`$, row $`T`$ and top $`m=20T`$. The same proof works since there are still more than enough suffix steps. The finite increase on row $`s`$ in §4 gains at least $`c_\rho T^3`$ before losses. Consequently local maximality from (2) forces
```math
 \sum_{b\le j<m}\lambda_j\sum_{[i,i+1]\subset I}
     (u-l)|[l,u]\cap[0,T]|\ge c'_\rho T^3,\qquad I=[x-30T,x+30T].\tag{13}
```
Here the change is upward only through heights at most $`T`$, occurs within $`I`$, and the total weighted loss in the fixed earlier rows is only $`O(T)`$.

Set $`H=T+2V_m`$, and take a test on $`b\le j<m`$ given by
```math
 T_{j,i}=\chi_{j,i}^2(H-2V_j-z_{j,i})_+/H,\qquad
 \chi_{j,i}=\max(0,1-(\operatorname{dist}(i,I)-(m-j))_+/T).
```
Use zero above this box. The test is nonincreasing on all steps, so satisfies (3). The unaveraged left side of (4) over this box is at least $`c''_\rho T^2`$ for $`T`$ sufficiently large. Indeed inside $`I`$ use (13) divided by $`H`$. On every other step the error is at most $`H|\Delta\chi|^2`$ before weighting. To check, a positive product $`\Delta z\Delta T`$ requires the larger endpoint $`u`$ below the positive-part threshold and $`\chi_u>\chi_l`$. With $`d=u-l`$ the product is bounded above by $`2d\chi_u |\Delta\chi|-d^2\chi_u^2/H`$. The total weighted error is $`O(T)`$ by (9), the horizontal Lipschitz bound $`1/T`$ and $`O(T^2)`$ affected steps.

Now restrict to a finite list of scales from a sufficiently large starting power through $`T_*`$ and tile the line by intervals of a very large integer length $`L`$. For each high entry put a candidate interval of radius $`B T`$ about it, $`B>100+2F`$. Omit candidates meeting or extending past a tile endpoint. In each tile select disjoint closed candidate intervals greedily in decreasing order of radii, with fixed tie breaking. The sum of the fields just constructed stays in $`[0,1]`$, is nonincreasing on every step and has disjoint horizontal supports with buffers. It can be used in (4) with the starting residue averaged. To justify the dependence on inequalities in this selection, for each possible candidate replace the high-entry indicator by a continuous ramp equal to one from the threshold up and zero below threshold minus $`\delta`$. With independent uniform parameters select candidate flags of those probabilities and run the same finite greedy rule. Equivalently average the fields over the finitely many possible flags with their product probabilities, a continuous function of the input on each tile. This gives an admissible test in (3) since each selected shape is nonincreasing regardless of the input heights. Let $`\delta\downarrow0`$ for fixed $`L,T_*`$ by bounded convergence.

Equation (4) therefore bounds the expected sum of $`T^2`$ of the selected intervals in a tile by $`C_\rho L`$. On the part at distance at least $`(2B+F)T_*`$ from the tile endpoints, every column with a high witness at distance $`\le FT`$ is covered by the threefold enlargement of a selected interval of radius at least $`BT`$. Thus the sum there of the translated maximal scales in the list is at most $`C_B`$ times the selected sum of squares. Average, let $`L\to\infty`$, then send $`T_*`$ to infinity by monotone convergence. The small starting scales add a bounded variable. This proves (12).

For a consequence define $`B_j^*`$ as the maximum $`z_{j,0}`$ on the support. For $`T\ge j`$, a height $`\ge 2T`$ at the origin implies $`X\ge T`$ with $`\rho=1`$ by the next power of two and column monotonicity. Thus integrating the tail on $`[2j,B_j^*]`$ costs $`o(B_j^*)`$ in the second moment by integrability. On $`[0,2j]`$ the cost is $`O(j\log(2+j))`$ by (7). In view of (11),
```math
 B_j^*/j^2\longrightarrow\infty.
```
The same argument gives $`\mathbb E(z_{j,0}\wedge C_5 j^2)^2=o(j^2)`$ for each fixed $`C_5`$. The argument proving (9) of the reset note now forces $`W_j/J^5`$ there to exceed any fixed constant on at least $`J/3`$ indices in $`[J/2,J]`$ for all sufficiently large $`J`$. Indeed take $`T=C_5J^2`$ with any fixed $`C_5>0`$ in §6 there. On each length-$`T`$ subinterval the probability of clipping is $`o(1/T)`$ by (12), so even any fixed multiple of $`T^2`$ steps can be tested. This statement uses $`W_j`$ in the notation of that note for the tangential oscillation, distinct from the weighted sum here.
