> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/FRONTS.md) · source SHA-256 `21bbaa997d1cd9af911bf637a868635e4c54df4838d506b87fdc9f7a8557dc07`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Large height changes and exact zeros in the residual

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

We use the complete cyclic row assumptions and the law, weights and column convention of [PRICE.md](PRICE.md). This argument treats both signs of phase change, including arbitrary sign changes. There is no assumption that the residual limits are finite.

## 1. Conclusions

Let $`l_{t,i}=\min(z_{t,i},z_{t,i+1})`$, $`u_{t,i}=\max(z_{t,i},z_{t,i+1})`$ and $`D_{t,i}=u_{t,i}-l_{t,i}`$. Omit the column subscript when sampling column zero. Then
```math
 \boxed{\qquad
 \sum_{t\le m}\lambda_t\mathbb E[D_t^2\,\mathbf1_{l_t>0}]=o(m^2).
 \qquad} \tag{1}
```
In contrast there is a $`c_*>0`$ such that
```math
 \boxed{\qquad
 \sum_{t\le m}\mathbb E[D_t^2\,\mathbf1_{l_t>0}]\ge c_*m^2
 \qquad} \tag{2}
```
for all large $`m`$. One may replace positivity by $`l_t\ge d`$ for a fixed $`d>0`$ in (2). Thus a positive lower density of the weights must be arbitrarily close to zero. More precisely there is a fixed $`L`$ such that for every fixed $`\epsilon>0`$, the starts of blocks of $`2L+1`$ consecutive weights all at least $`\epsilon`$ have density zero. This is compatible with positive mean and an upper bound of twice the mean for the limit superior, as in the price note.

The input facts are horizontal stationarity, finite upper bounds in each fixed row, the two inequalities
```math
 z_{t+1,i}\ge z_{t,i},\qquad
 z_{t+1,i+\sigma_{t+1}}\ge z_{t,i}-p_{t+1}
```
for $`\sigma_t=\pm1`$, $`p_t=2r_t\ge0`$, $`\sum_{t\le m}p_t=O(m)`$, and local maximality of the weighted squared horizontal differences under finite changes respecting these bounds and the wall. The $`\lambda_t`$ are nonnegative and bounded. The price note gives
```math
 Q_m=\mathbb E z_{m,0}^2\sim A m^2/2,\quad
 \sum_{t\le m} E_t\sim A m^2/2,\quad
 E_t=\mathbb E D_t^2/2\ge At,\quad E_t=At\ (\lambda_t>0),
```
with $`A>0`$. Also $`\mathbb E z_{m,0}=O(\sqrt m)`$ and the weighted sum in (5) of that note is $`O(M+m)`$ for every cutoff $`M>0`$. Finally, by §2 of [RESET.md](RESET.md) there exist $`L`$ and $`d>0`$ such that at least one of every $`L`$ consecutive columns has $`z_{1,i}\ge d`$, throughout the support.

## 2. Total variation on a finite rectangle

For a fixed sample, a column interval $`J`$ of length $`O(m)`$ and $`M>0`$, let $`b_{t,i}=\min(z_{t,i},M)`$. We have
```math
 \sum_{1\le t\le m}\sum_{[i,i+1]\subset J}
 |b_{t,i+1}-b_{t,i}|\le C m(M+m). \tag{3}
```
Indeed when $`\sigma_{t+1}=1`$, each rightward drop satisfies
```math
 (b_{t,i}-b_{t,i+1})_+
 \le b_{t+1,i+1}-b_{t,i+1}+p_{t+1}.
```
For the opposite sign bound rightward increases by the increments in the left column plus the price. In either case the total variation on that row is at most twice the sum of the controlled differences plus $`M`$, by telescoping in the spatial variable. The vertical increments are nonnegative, with sum at most $`M`$ per column, proving (3).

## 3. Lowering the positive small values

Take an interval $`I`$ of $`m`$ columns and $`0<\eta<1/4`$. Set $`S_t=\sum_{j\le t}p_j`$. Fix a threshold $`H`$ with $`\eta H\ge 2S_{m+1}`$. On rows $`1,\ldots,m`$ lower by the same infinitesimal amount exactly those sites satisfying
```math
 \operatorname{dist}(i,I)\le m-t,\qquad z_{t,i}>0,\qquad z_{t,i}+S_t\le\eta H .
```
Denote the indicator by $`B_{t,i}`$. This is admissible for sufficiently small positive amounts, which may depend on the entire finite configuration. Any tight constraint into a selected site has parent height at least that positive height. The parent satisfies the spatial and cutoff conditions since $`z+S`$ never decreases on either forward step. Thus every such parent is selected too, and there can be no tight incoming edge from the zero wall. Only finitely many other inequalities are affected. The derivative at zero must satisfy
```math
 \sum_{1\le t\le m}\lambda_t\sum_i \Delta z_{t,i}\,\Delta B_{t,i}\ \ge0 .
```
Here and below $`\Delta`$ is a forward horizontal difference. Any positive summand before weighting requires that the larger site be selected, hence is at most the absolute difference of the heights truncated to $`\eta H`$. On internal steps of $`I`$ with $`u_{t,i}\ge H`$ and $`0<l_{t,i}\le\eta H/2`$ the summand is at most $`-H/2`$. Apply (3) on the interval expanded by $`m+1`$ at both ends. The result is
```math
 \sum_{t\le m}\lambda_t\sum_{[i,i+1]\subset I}
 \mathbf1_{u_{t,i}\ge H,\ 0<l_{t,i}\le\eta H/2}
 \le C m(\eta+m/H). \tag{4}
```

For $`H\ge C_0 m/\eta`$ with a sufficiently large absolute choice relative to the price bound, an occurrence anywhere in $`I`$ implies that $`z_{2m}`$ has at least $`m`$ sites of height at least $`H/2`$ in $`I`$ expanded by $`m`$ on each side. Indeed go straight until row $`m`$, then take all descendants, with total cost at most $`S_{2m}`$. Their columns fill a consecutive interval of length $`m+1`$ by the two choices on each step. Hence the probability of such an occurrence is at most $`3\mathbb P(z_{2m,0}\ge H/2)`$, by stationarity and counting. Applying this factor to the right of (4) and taking expectations, then dividing by $`m-1`$, gives
```math
 \sum_{t\le m}\lambda_t\mathbb P(u_t\ge H,\ 0<l_t\le\eta H/2)
 \le C\eta\,\mathbb P(z_{2m,0}\ge H/2).
```
For fixed $`\eta`$ sum with weights $`4H^2`$ over dyadic $`H`$ starting at the first power above $`C_0m/\eta`$. This bounds the left side of (1) restricted to $`u_t`$ above this starting value and $`0<l_t\le\eta u_t/4`$ by $`C\eta Q_{2m}`$, with $`C`$ independent of $`\eta`$. The part with $`u_t`$ below the starting value is $`O_\eta(m)`$ by (5) of the price note and boundedness of the finitely many initial rows.

## 4. The sharp count for propagation

Put $`X_{t,i}=z_{t,i}^2`$ and $`(B^s X)_i=\max(X_i,X_{i-s})`$ for either sign $`s`$. Define
```math
 F^s_{t,i}=(X_{t,i}-X_{t,i+s})_+,\qquad
 G_t=\mathbb E F^s_{t,0}=\tfrac12\mathbb E(u_t^2-l_t^2)=E_t+\mathbb E(l_t D_t).
```
The expression is independent of the sign by stationarity. Also $`\mathbb E(B^s X_t)_0=Q_t+G_t`$. For $`s=\sigma_{t+1}`$ the expected positive part of $`(B^sX_t)_0-X_{t+1,0}`$ is at most $`2p_{t+1}\mathbb E z_{t,0}`$ by the propagation inequalities. Summing costs $`O(m^{3/2})`$ through time $`m`$. Since
$`Q_{m+1}-Q_1-\sum_{t\le m}E_t=o(m^2)`$, we have both
```math
 \sum_{t\le m}\mathbb E(l_t D_t)=o(m^2),\qquad
 \sum_{t\le m}\mathbb E|X_{t+1,0}-(B^{\sigma_{t+1}}X_t)_0|=o(m^2). \tag{5}
```
In particular on $`l_t>\eta u_t/4`$, $`D_t^2\le (4/\eta)l_tD_t`$. By boundedness of the weights this part of (1) is $`o_\eta(m^2)`$ for each $`\eta`$. Combining with §3 and letting $`\eta`$ decrease to zero proves (1).

## 5. Following the larger endpoint

For a single dilation $`Y=B^r X`$ and $`s=\pm1`$, at $`i'=i+s\,\mathbf1_{s=r}`$ one has
```math
 (Y_{i'}-Y_{i'+s})_+\le(X_i-X_{i+s})_+ .
```
Indeed in both cases the left side is $`(X_i-\max(X_{i+s},X_{i+2s}))_+`$. Replacing $`Y`$ by the actual next row incurs a total expected error $`o(m^2)`$ by (5). Therefore
```math
 \sum_{t\le m}\mathbb E
 \left|F^s_{t+1,s\,\mathbf1_{s=\sigma_{t+1}}}-F^s_{t,0}\right|=o(m^2).
 \tag{6}
```
For detail the sum of the expected positive parts of the signed differences in (6) is $`o(m^2)`$ by the dilation bound. The sum of their expectations is $`G_{m+1}-G_1\ge-G_1`$ by stationarity, so the negative parts have this bound as well up to $`G_1`$.

By the triangle inequality, through any fixed $`k\le 2L`$ further steps and either sign $`s`$, (6) holds in the form
```math
 \sum_{t\le m}\mathbb E|F^s_{t+k,c(t,k,s)}-F^s_{t,0}|=o(m^2),
 \qquad c(t,k,s)=s\#\{t<r\le t+k:\sigma_r=s\}. \tag{7}
```
Here the shifts are deterministic, so stationarity applies even when they vary with $`t`$. One can use horizons $`m+2L`$ on the right.

For each $`t`$ choose a sign $`s`$ occurring at least $`L`$ times in the following $`2L`$ steps. Among the columns $`c(t,k,s)+s`$ for $`0\le k\le 2L`$ there are $`L`$ consecutive ones. At least one of them has $`z_{1,c(t,k,s)+s}\ge d`$. It still has that lower bound at row $`t+k`$. For that $`k`$, the term $`F^s_{t+k,c(t,k,s)}`$ either vanishes or has its smaller endpoint at height at least $`d`$. This proves, by (7), that for **any deterministic subset** $`J_m\subset\{1,\ldots,m\}`$,
```math
 \sum_{t\in J_m}G_t\le
 \sum_{t\in J_m}\sum_{k=0}^{2L}
 \mathbb E[(u_{t+k}^2-l_{t+k}^2)\,\mathbf1_{l_{t+k}\ge d}]
 +o(m^2). \tag{8}
```
Indeed one may use the sum of all nonnegative terms meeting the smaller endpoint restriction plus the sum of the absolute errors. The latter can include both signs and the entire range of times, giving an error uniform in $`J_m`$. The choice of the successful $`k`$ may depend on the sample.

In (8) we may replace the difference of squares by $`D_{t+k}^2`$, using (5) since each row is used at most $`2L+1`$ times. With $`J_m`$ all times through $`m`$, the left side is at least $`\sum_{t\le m}At`$. Apply this with $`m-2L`$ in place of $`m`$ to get (2). With $`J_m`$ the starts of blocks in §1 the right side is $`o_\epsilon(m^2)`$ by (1). Thus $`\sum_{t\in J_m}t=o_\epsilon(m^2)`$, implying $`|J_m|=o_\epsilon(m)`$. All but $`o(m)`$ of the disjoint blocks of length $`2L+1`$ have a term below $`\epsilon`$, as asserted.
