> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/OFFSET.md) · source SHA-256 `d2c5663342192046e0857da057221fc3a0aed387201622874eb21d73c5dc163e`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A layer exclusion with sideways errors on the square-root scale

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This extends [ROW.md](ROW.md) to nonzero scaled sideways offsets that vary from one row to another. It does not assume a uniform lower bound on any positive clearance.

## Statement

Use the strict polygon setting of [PROOF.md](PROOF.md) and put $`q=D^{-1/2}`$. Suppose indices are centred so that on every fixed finite patch, for all large members of a sequence,
```math
 c q^2\le\delta_i\le Cq^2,\qquad
 x_{j,i}=p_i+(j/2+t_{j,i})e_i+(ja+q h_{j,i})J e_i,\quad j\ge1 .
```
The $`x_{j,i}`$ are distinct interior points and $`0<c\le C`$ are constants. For every $`j`$ require $`|h_{j,i}|\le B_j`$ and
```math
 t_{j,i}=2a q u_j(q)+q^2 w_{j,i},
 \qquad |w_{j,i}|\le B_j,\qquad u_j(q)\longrightarrow u_j .
 \tag{1}
```
The bound $`B_j`$ can grow arbitrarily fast in $`j`$. Set $`u_0=0`$.

**Theorem.** If
```math
 V=\sum_{j\ge1}|u_j-u_{j-1}|<\infty, \tag{2}
```
the polygons cannot be global minimizers. In particular any constant tail of limiting row phases is allowed. The horizontal error in (1) can be of order $`q`$ even when its difference from row to row is of that order. Only its variation *within* one fixed row has been restricted to order $`q^2`$.

The argument will also give a criterion when (2) fails. Two points in the proof matter. Different phases give two different diagonal inequalities even in the limit. And when we strictify an array we must join it to the two sides of the unmodified packing, where a diagonal may be arbitrarily close to equality.

## Limits and high rows

Write $`b_i`$ for the limit of $`\delta_i/q^2`$, and retain $`w,h`$ for limits of these variables on every fixed window after a diagonal extraction. Put
```math
 r_j=|u_j-u_{j-1}|,\qquad V_j=\sum_{k=1}^j r_k,\qquad z_{j,i}=h_{j,i}-V_j .
```
Take $`z_{0,i}=0`$. The lengths of diagonals from row $`j-1`$ to row $`j`$ give
```math
 h_{j,i}\ge h_{j-1,i}-(u_j-u_{j-1}),\qquad
 h_{j,i}\ge h_{j-1,i+1}+(u_j-u_{j-1}).
```
Indeed the limiting diagonal vectors before deviations are $`(1/2,a)`$ and $`(-1/2,a)`$ in the local side frame. Their squared length excesses divided by $`2a q`$ have limits given by the differences in these inequalities. Thus on either diagonal from a parent to a child
```math
 z_{\rm child}\ge z_{\rm parent}-d,\qquad
 d\in\{0,2r_j\}. \tag{3}
```
Exactly one designated parent has $`d=0`$ and the other has $`d=2r_j`$, allowing both to be zero. In particular $`z\ge0`$.

Horizontally the same expansion as in the row note gives
```math
 w_{j,i+1}-w_{j,i}+\tfrac12(z_{j,i+1}-z_{j,i})^2\ge ja b_{i+1}.
 \tag{4}
```
Rotating the common $`O(q)`$ phase over one edge costs only $`O_j(q^3)`$. In particular the sum of half squared differences over any $`L`$ consecutive edges is at least $`jacL-2B_j`$. For any fixed $`A>0`$ choose $`j`$ with $`jac>(A+2V)^2/2`$. In this row every sufficiently long fixed interval has a $`z>A+2V`$. Since the loss on every path is at most $`2V`$, all $`z>A`$ on every sufficiently high row. We have proved
```math
 m_j=\inf_i z_{j,i}\longrightarrow\infty. \tag{5}
```

Let $`\mu`$ be a subsequential weak limit of the empirical distributions of translates of this array along intervals $`[1,L]`$ with $`L\to\infty`$. Each fixed row is bounded, so the countable product of the row boxes is compact metrizable. The measure is shift invariant. All the inequalities are closed and persist on its support. In particular the expected energy of row $`j`$ satisfies
```math
 E_j=\tfrac12\mathbb E_\mu(z_{j,1}-z_{j,0})^2\ge jac .
```

## If all the energies increase in a finite set of consecutive layers

Fix $`m`$ with $`m_{m+1}>1`$. Allow replacement of rows 1 through $`m`$ by bounded residual heights $`Z\ge0`$ with (3), retaining rows 0 and $`m+1`$. Use continuous functions of a finite window, applied at each index. Independent fair bits at sites may be used too. A rule must be admissible on the original limiting array and all its translates, as well as their limits. Use expected energies, and allow finite mixtures of rules.

**Realization.** A strict increase in every one of the $`m`$ expected energies gives a contradiction.

Here are details. Take an arbitrarily long sample interval from the limiting array witnessing convergence to $`\mu`$ and use the rule or mixture inside. For a mixture take long subintervals of fixed length $`B`$ and sample a rule independently on each, with fresh independent bit strings including any needed padding. Treat the proposed heights as requests and on rows $`m`$ down through 1 replace each by its minimum with both child heights plus the respective $`d`$ in (3). The top is fixed. All values remain nonnegative. Outside $`O_m(1)`$ indices of each cut the rule is unchanged. The mean losses at cuts are $`O_m(1/B+B/L)`$ with constants allowed to depend on the rules. The energy sums on block interiors are independent with total variance $`O_m(LB)`$, and their expectations before ignoring ends converge after division by $`L`$ to the stated expectations up to the same end errors. Take $`B`$ large and then $`L`$ large along the subsequence. Chebyshev's inequality gives a deterministic assignment with gains bounded below by a positive constant times $`L`$ in all rows.

Use the following choice of the two ends. Choose $`0<\eta<1`$ unequal to any of the countably many original residual heights. Start the moved interval in row 1 at $`[l,r]`$ a bounded distance inside the sample ends. If the interval in row $`j-1`$ is $`[s,t]`$, take $`[s,t-1]`$ in row $`j`$ and include the left candidate $`s-1`$ precisely if its original $`z`$ is less than $`\eta`$, and the right candidate $`t`$ by the same test. Ensure $`O(m)`$ buffer sites outside these intervals. Put no moved sites in row $`m+1`$. Each changed site with a fixed parent other than the wall has original $`z<\eta`$. Each fixed child of a changed site has $`z>\eta`$.

To obtain weakly feasible values at these cuts one may simply use the original values on the last $`m+1`$ columns near each side, joined to the requests as follows. Take the original $`z`$ on the fixed sites. On changed sites with fixed ancestry, first raise the request if necessary to dominate all the bounds from those fixed ancestors along all directed paths. These lower bounds are at most the original $`z`$ there. The ancestry and influence have depth at most $`m+1`$. Then do the descending minimum with the actual fixed children as well. This still respects all ancestor lower bounds because every continued path gives the corresponding lower bound for the child, or is already obeyed at a fixed child. The resulting values satisfy (3) and the correction due to these ends affects only $`O_m(1)`$ sites. This costs bounded energy, retaining strict gains.

There is a strictly feasible reference assignment on all changed sites. Take a constant $`s_j`$ in each changed row, with $`0<s_1<\cdots<s_m<\eta`$, all sufficiently close to $`\eta`$. For a changed child of a fixed parent its original $`z`$ already dominated the parent bound and was less than $`\eta`$ (for the wall the bound is at most zero). Choose $`s_1`$ above all these finitely many original values for non-wall parents. Fixed children have $`z>\eta`$. So every affected diagonal inequality is strict. Interpolate the chosen heights a sufficiently small fraction toward this assignment. The finite patch retains all energy gains.

For each row, with its two fixed end neighbours $`A,F`$, the number
```math
 G_j=w_{j,F}-w_{j,A}+\sum_{i=A}^{F-1}
 \left(\tfrac12(Z_{j,i+1}-Z_{j,i})^2-ja b_{i+1}\right)
```
is strictly positive by (4) and the gains. Redistribute the offsets $`w`$ by starting from the left end and making each inequality (4) have surplus $`G_j/(F-A)`$. This gives the prescribed fixed right value. In the true polygon use the original $`u_j(q)`$ in (1), these new $`w`$ on the changed sites and heights $`V_j+Z_{j,i}`$. All new horizontal distances are strictly greater than 1 with squared margins of order $`q^2`$ or larger, and all affected diagonals have squared margins at least of order $`q`$. This uses a finite patch, so the convergence of the inequalities is sufficient. Every moved site has all six neighbours of the limiting unit hexagon in the original array including the wall. Any unlisted interference would approach its unit circle and then be at distance at most $`2\sin(\pi/12)<1`$ from one of those neighbours, impossible. All modified interior sites stay inside. At a wall vertex with both incident first-row sites changed, reflection costs $`O(q^2)`$ and no further site can approach the unit arc between its two tips by separation. The reflection followed by opening paths and contraction, as in the proof note, gives a contradiction.

## Separating weights

Suppose no such simultaneous gain exists for any sufficiently large $`m`$. For each such $`m`$ the convex set of expected energy vectors contains $`(E_1,\ldots,E_m)`$ and misses its translate by the open positive orthant. Finite-dimensional separation gives nonnegative weights $`\lambda^{(m)}_j`$, not all zero, for which the original limiting array maximizes weighted energy.

Choose $`p\ge2`$ so that $`m_j>2`$ for all $`j\ge p`$. For $`p\le j\le m`$ use $`Z=(z-1)_+`$ below row $`j`$ and $`Z_{j,i}=z_{j,i}-\xi_i`$ with independent fair bits $`\xi_i`$. Leave the rest unchanged. Contracting toward zero by truncation preserves (3), and the only lower neighbours not shifted down by the full 1 started below 1. The modified row has residual heights at least 1. Thus the rule is admissible. Its expected gain in row $`j`$ is $`1/4`$, and rows $`p`$ to $`j-1`$ have exactly unchanged energy. It follows that
```math
 \lambda^{(m)}_j/4\le\sum_{k<p}\lambda^{(m)}_k E_k .
```
Normalize the sum on the right to one. This is possible since otherwise all weights vanish. Pass to a subsequence to obtain bounded nonnegative $`\lambda_j`$ with $`\sum_{k<p}\lambda_k E_k=1`$. Every admissible rule supported in finitely many rows satisfies
```math
 \sum_j\lambda_j(E_j(Z)-E_j)\le0. \tag{6}
```
Indeed append unchanged rows and pass to the limit in that finite sum.

## A bound on horizontal differences across a range of heights

Use the notation $`\Delta`$ for the difference at horizontal indices 1 and 0 of one row. For $`M>2V+2`$ put
```math
 g(z)=
 \begin{cases}
 1& z\le M,\\
 2-z/M & M\le z\le2M,\\
 0&z\ge2M.
 \end{cases}
```
We claim
```math
 L_M=\sum_j\lambda_j\mathbb E_\mu|\Delta z_j|\,|\Delta g(z_j)|\le 4 . \tag{7}
```

To prove this take $`\psi`$ to be one through $`M`$, linear down to zero at $`3M`$ and zero thereafter. With $`\phi(z)=\min(z,1)`$ on $`z\ge0`$ use the change
```math
 Z_{j,i}=z_{j,i}-\epsilon\, T_j(z_{j,i}),\qquad
 T_j(z)=\phi(z)\psi(z+2V_j)
```
for a sufficiently small $`\epsilon>0`$. By (5) this changes only finitely many rows. Each map is increasing and fixes zero. On an edge with cost $`d`$ in (3) and parent value $`x\ge d`$,
```math
 T_j(x-d)\le T_{j-1}(x)
```
because $`d\le 2r_j`$. This proves (3) for the new variables, also when $`x<d`$ by nonnegativity and the downward change at the parent. Row zero stays fixed.

In (6) expansion and the nonnegative quadratic term imply $`\sum_j\lambda_j\mathbb E_\mu\Delta z_j\,\Delta T_j(z_j)\ge0`$. On $`[M,2M]`$ the slope of $`T_j`$ is $`-1/(2M)`$ and above 1 it is never positive. Its positive slope is at most one below 1. Integrating along each step gives
```math
 0\le\sum_j\lambda_j\mathbb E_\mu\Delta z_j\,\Delta T_j(z_j)
 \le 2\sum_{j<p}\lambda_j E_j-\tfrac12 L_M .
```
Here a step can cross below 1 only for $`j<p`$. This proves (7).

## Two perturbations with a common correction

Set $`f(z)=\min(z,(M-z)_+)`$ for $`z\ge0`$ and for either sign use
```math
 Z_j^\pm(z)=z+\epsilon\left(2V_j g(z)\pm f(z)\right) \tag{8}
```
in all rows $`j\ge1`$, with $`\epsilon=1/4`$. Both maps are increasing, nonnegative, and applied at zero in row zero they give zero. They affect only finitely many rows by (5). To check (3), at a parent value $`x\ge d`$ compare the corrections at $`x`$ and $`x-d`$ in child and parent rows. The increase in the common term is at least $`2r_j g(x-d)`$. The change of $`f`$ is at most $`d`$, and vanishes unless $`g(x-d)=1`$. This covers $`x\ge d`$. For $`0\le x<d`$ the largest possible parent image is at $`d`$, and we already checked that case with child input zero. Thus (8) is admissible.

Average the two inequalities (6). The mixed terms involving $`\Delta f`$ cancel. Dropping the nonnegative square of the common correction gives
```math
 \frac{\epsilon^2}{2}\sum_j\lambda_j\mathbb E_\mu(\Delta f(z_j))^2
 \le 2\epsilon V L_M\le 8\epsilon V . \tag{9}
```
Each fixed row lies eventually below $`M/2`$, so the left side restricted to any finite number of rows converges to $`\epsilon^2`$ times its original weighted energy. Thus $`\sum_j\lambda_j E_j<\infty`$. But $`|\Delta z|\,|\Delta g(z)|\le(\Delta z)^2/M`$, so $`L_M\le(2/M)\sum_j\lambda_j E_j\to0`$. Now (9) contradicts $`\sum_{j<p}\lambda_j E_j=1`$. This proves the theorem.

## Allowing unbounded accumulated sideways variation

A stronger sufficient condition in place of (2) is
```math
 V_j\le \eta\,\inf_i(h_{j,i}-V_j)
 \quad\hbox{for all sufficiently large }j,\qquad \eta=1/200 . \tag{10}
```
Here the $`h`$ are the limits on every fixed patch, for any one diagonal extraction satisfying the condition. Thus (10) compares the sum of the absolute sideways changes with the smallest excess depth still available after allowing for those changes. The numerical constant is for convenience.

Indeed (5) is automatic if $`V_j`$ is unbounded and (10) holds. In the bounded case it was proved already. We therefore still have (6) under the assumption that no gain is possible. Choose $`M_0>2`$ sufficiently large that for every row
```math
 V_j\le\eta\max(M_0,m_j)
```
and all rows $`j<p`$ have $`\sup_i z_{j,i}< M_0/2`$. Write $`g_M,f_M`$ for the functions above, for $`M\ge M_0`$. Estimate (7) holds unchanged. Whenever the range of a step meets $`[M,2M]`$ we have $`m_j\le 2M`$ and $`2V_j\le4\eta M<M`$, which is all the slope estimate needs.

In (8) use $`B_j(M)=\min(2V_j,4\eta M)`$ instead of $`2V_j`$. If $`m_j\le2M`$ nothing in the admissibility test changes since the earlier $`V`$ values are also below the cutoff. Otherwise this row is fixed. A parent with original value at most $`2M`$ maps to at most $`2M`$ by monotonicity, and a higher one is fixed too. Thus with $`\epsilon=1/4`$,
```math
 \frac{\epsilon^2}{2}\sum_j\lambda_j\mathbb E(\Delta f_M)^2
 \le \epsilon\sum_j\lambda_j\mathbb E
       B_j(M)|\Delta z|\,|\Delta g_M|. \tag{11}
```

For an individual step let $`l,u`$ be the smaller and larger heights $`z`$, and $`d=u-l`$. Define
```math
 S(R)=\sum_j\lambda_j\mathbb E
 \left[\frac{d^2}{u}\,\mathbf 1_{\{M_0\le u\le R\}}\right],
```
using zero at $`u=0`$. Integrate (11) from $`M_0`$ to $`4R`$ against $`dM/M^2`$, where $`R\ge4M_0`$. The terms are nonnegative and only finitely many rows contribute. If $`M_0\le u\le R`$, the interval $`[2u,4u]`$ alone gives $`d^2/(4u)`$ for the integral of $`(\Delta f_M)^2`$. Hence the left side is at least $`\epsilon^2 S(R)/8`$.

For $`u\ge M_0`$ the other integral satisfies
```math
 \begin{aligned}
 \int_{M_0}^{4R}|\Delta g_M|\frac{dM}{M^2}
 &\le\int_{\max(l,M_0)}^u\int_{t/2}^t\frac{dM}{M^3}\,dt\\
 &\le \frac{3d}{2\max(l,M_0)u}.
 \end{aligned}
```
This uses the slope magnitude $`1/M`$ on $`[M,2M]`$. Since $`B_j(M)\le2\eta\max(l,M_0)`$, the right side for steps with $`M_0\le u\le R`$ is at most $`3\epsilon\eta S(R)`$, and there is no contribution from $`u<M_0`$.

Two end estimates are needed. On steps with $`u>R`$ and $`l\le R/2`$, the integrated term before the $`\epsilon`$ factor is at most $`3\eta d`$, and the weighted sum of $`d`$ on these steps is at most $`L_{R/2}\le4`$ because $`|\Delta g_{R/2}|=1`$. On the remaining steps with $`u>R`$, there is no contribution unless $`M>R/4`$. There $`B_j(M)\le4\eta M`$, so the bound is at most $`4\eta\int_{R/4}^{4R} L_M\,dM/M=O(1)`$ before the $`\epsilon`$ factor. Consequently
```math
 (\epsilon^2/8-3\epsilon\eta)S(R)\le O(1).
```
The coefficient is positive. This proves summability of the weighted $`d^2/u`$ on $`u\ge M_0`$. Moreover
```math
 d|\Delta g_M|\le 4(d^2/u)\,\mathbf 1_{\{u\ge M\}} .
```
Use the Lipschitz bound for $`u\le4M`$, and otherwise a nonzero left side needs $`l<2M`$ and hence $`d>u/2`$. Thus $`L_M\to0`$.

To finish, freeze the test function $`f`$ at $`f_{M_0}`$ and let only $`g_M`$ vary. Choose $`J`$ so high that $`m_j>M_0`$ for $`j\ge J`$. Replace $`B_j(M)`$ by $`2V_{\min(j,J)}`$. For sufficiently large $`M`$ the maps are increasing. Through row $`J`$ the old admissibility argument applies since $`g_M=1`$ wherever $`f_{M_0}`$ might change in the comparison. Above $`J`$ both parent and child have zero $`f`$ and the same nonnegative multiple of the decreasing $`g_M`$ as correction. If the child is below its parent the correction only helps, and otherwise the common map preserves order. The resulting version of (11) has right side at most $`2\epsilon V_J L_M\to0`$. The left side is at least $`\epsilon^2`$ by the first $`p-1`$ weights. This contradiction proves the extension.
