> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/SPARSE.md) · source SHA-256 `34f0abe198ca4de160ec71c6f3e10dbba187b91168306e65ab09a06e6ebcbe30`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Rare peaks in a stationary triangular array

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This continues [WINDOW.md](WINDOW.md), using its notation. The local estimate controls the spacing of tall entries even when their heights are arbitrarily large compared to their row number. We combine this with a downward change on a single cone of rows to control all the separating weights.

**Theorem.** The three assumptions in §1 of the window note are inconsistent.

In particular, in the bounded-row setting with $`V_j=O(j)`$ and $`\sum_{j\le l} E_j\ge c l^2`$, if a positive residual minimum occurs in any one fixed row and the geometric realizations of the lift note are available, the array cannot arise from globally minimizing polygons. The theorem concerns layers with these bounds. It does not give their existence.

## 1. The local estimate with variable parameters

For a horizon $`n`$ let $`\lambda_1,\ldots,\lambda_{n-1}`$ be any separating weights normalized as in (3) of the window note. Recall that $`s=s(n)<p`$ satisfies $`\lambda_s\ge c_1>0`$ and all weights from $`p`$ onwards are bounded by a common constant. Bounds below are uniform in $`n`$. For $`p<m\le n`$ the same weights still give maximality against tests through row $`m-1`$ leaving the top $`m`$ fixed. Define
```math
 W_m=\sum_{p\le j<m}\lambda_j.
```
All constants implicit in the estimates may depend on the data of the hypotheses. The constants for spatial intervals of length $`O(m)`$ may depend on the fixed multiplier in this length bound.

For $`M\ge1`$ put $`H=1+M+2V_m`$. As in the local downward estimate in §3 of the window note,
```math
 \sum_{j=p}^{m-1}\lambda_j\sum_{[i,i+1]\subset I}
 d\, |[l,u]\cap[0,M]|
 \le C\big(Hm+H^2 W_m/m\big) .\tag{1}
```
Here $`l\le u`$ are the endpoint values of the step, $`d=u-l`$, and $`I`$ is any interval of length $`O(m)`$. In fact in the cutoff computation on each row there are $`O(m)`$ possible error terms, each at most $`d_0 H^2/m^2`$ before weighting. The earlier rows have total error $`O(Hm)`$ as before. The proof works for every array in the support.

In particular, for all sufficiently large $`M\le m`$, the number $`N`$ of sites in row $`s`$ with cap at least $`M`$ to the top $`m`$ in any given interval of length $`O(m)`$ satisfies
```math
 N M^2\le C m^2 .\tag{2}
```
Just use the independent increases to $`M/2`$ there as in §3 of the window note. The bound $`W_m=O(m)`$ suffices. It is important in this form that $`C`$ is independent of $`M/m`$.

These local comparisons also give maximality of the weighted expected energies under every stationary law supported on the original support, for the changes used below. Indeed one can perform a proposed stationary change on a long finite interval and keep the original values elsewhere. Use descending minima with the fixed top at the cuts, and keep the original values next to fixed ancestors by enforcing their lower bounds before the minima, as in [LIFT.md](LIFT.md). Only $`O_n(1)`$ sites at the ends of each row differ from the proposed change. Equivalently one may allow a buffer of $`n`$ columns and take the maximum of the requests and the constraints from unchanged lower sites, then impose the descending minima on the enlarged interval. The original values satisfy the bounds from unchanged sites. Inside the interval the maxima and minima are continuous. Thus a strict gain in the alternate stationary law gives a strict expected total gain in some finite window on some array of the support, which is impossible by the open-cylinder argument of the window note. For the particular independent lift rule one can also simply leave row $`s`$ unchanged outside the interval and propagate increases by maxima. The cap test keeps the top fixed and only the ends are affected.

## 2. Spacing of very high entries

There exist fixed $`A,C_2>0`$ such that on every sufficiently large row $`j`$, for any $`T\ge A j`$, any two entries of height at least $`T`$ in that row have distance
```math
 L<4j\qquad\text{or}\qquad L\ge C_2 T^{3/2}. \tag{3}
```
All statements are throughout the support. To prove this let $`L\ge4j`$ be the distance between two such columns $`x<x'`$ and take
```math
 m=\lceil 32\max(L,T)\rceil,\quad n=m.
```
Choose $`R\ge1`$ so that at most $`m/10`$ of the $`r_k`$ through $`m`$ exceed $`R`$ (use $`R>10K`$). Fix $`\rho=1/100`$, $`\eta=1/(100R)`$, $`\gamma=\rho/100`$. We can require $`A\ge10/\eta`$. We refer to the step cost $`2r_k`$ as the price of turning.

Suppose first that at least $`m/2`$ of the steps through $`m`$ have price $`\le\rho T/m`$. After row $`j`$ there are then at least $`m/5`$ such steps of one sign. From any $`i\in[x+j,x'-j]`$ in row $`s`$ take any path of cost $`<\gamma T`$. Its column $`y`$ at row $`j`$ lies in $`[x,x']`$. There are at least $`L`$ of the selected steps in its suffix going straight or at least $`L`$ turning. As in the last case of §4 of the window note this permits changing the displacement either by all integers in $`[0,L]`$ or by all integers in $`[-L,0]`$, at added cost $`\le \rho T`$. Starting at one of the two high entries and making the appropriate change, we reach the same terminal site. Its height is at least $`(1-\gamma-\rho)T>\gamma T`$. Hence all the indicated starting columns have caps at least $`\gamma T`$. By (2)
```math
 L T^2\le C m^2\le C'\max(L,T)^2.
```
If $`L\le T`$ this bounds $`L`$ absolutely, impossible for large $`j`$. If $`L>T`$ this gives $`L\ge c' T^2`$.

Otherwise, after row $`j`$ there are at least $`m/6`$ steps of one sign with prices between $`\rho T/m`$ and $`2R`$. Reflect if needed to make this sign positive. On any path of cost $`<\gamma T`$, at most $`m/100`$ of these steps turn. Use all starting columns
```math
 x+2\eta T\le i\le x+3\eta T
```
with $`x`$ the location of one of the high entries in the chosen orientation. At row $`j`$ the displacement $`y-x`$ lies in $`[0,4\eta T]`$. Copying the suffix from $`x`$, we can use that many additional positive turns at added cost at most $`8R\eta T`$. The terminal height is again at least $`\gamma T`$. This time (2) gives
```math
 T^3\le C m^2\le C'\max(L,T)^2,
```
which suffices. This completes (3).

For **every** stationary law supported on the original support we obtain
```math
 \mathbb P(z_{j,0}\ge T)\le C j T^{-3/2}\quad(T\ge A j),\qquad
 \mathbb E z_{j,0}\le C j.\tag{4}
```
Indeed the count in an interval of length $`\lfloor C_2 T^{3/2}/2\rfloor`$ is at most $`4j+1`$, and integration yields the second assertion. The mean bound extends to all $`j\ge1`$ by the finitely many initial bounds.

Let $`B_j`$ be the maximum of $`z_{j,0}`$ on the original support. For the original law, (2) and §5 of the window note imply that
```math
 \mathbb E\big[z_{j,0}^2\mathbf 1_{z_{j,0}>Aj}\big]\ge c_3 j^2
```
for all large $`j`$. The tail bound (4) gives an upper bound $`C j\sqrt{B_j}`$, including the endpoint term $`(Aj)^2\mathbb P(z_{j,0}>Aj)`$. Thus
```math
 B_j\ge c_4 j^2\qquad\text{for all sufficiently large }j.\tag{5}
```

## 3. Subtracting different amounts in a high interval

We claim, uniformly for all large $`t<n`$,
```math
 \lambda_t\le C\frac{1+\log t}{t^2}.\tag{6}
```
Choose $`c_5>0`$ small enough that $`B_{\lfloor t/2\rfloor}\ge 2c_5 t^2`$ for large $`t`$ by (5). Set $`M=c_5 t^2`$. On some array of the support there is such a high entry in row $`\lfloor t/2\rfloor`$ at column zero. All its descendants in row $`t`$ have height at least $`2M-2Kt\ge M`$. They occupy at least $`t/2`$ positions inside $`[-t,t]`$, including zero. By (3), in row $`t`$ all columns with $`5t\le |i|\le9t`$ have height less than $`M`$. By the monotone columns the same holds on lower rows.

Take intervals $`I_j=[-6t-(t-j),6t+(t-j)]`$ for $`1\le j\le t`$. In rows $`j<t`$ replace $`z`$ by $`(z-M)_+`$ inside the interval. In row $`t`$ inside its interval do the same independently with probability $`1/2`$ per site, leaving that site unchanged otherwise. Leave all other values fixed. This is admissible since parents of a changed site inside the intervals are both in the preceding interval or on the wall. Common truncated subtraction preserves every edge inequality, and a larger value as child is allowed.

On internal horizontal steps of each earlier row the loss of half squared difference is at most
```math
 d\,|[l,u]\cap[0,M]|
```
because the difference shrinks by that intersection length. On row $`t`$ the conditional means are $`z-\tfrac12\min(z,M)`$, giving the same bound on the loss in the means. We gain additionally half the sum of the endpoint variances on every step, in particular a total of at least $`tM^2/8`$ from the indicated descendants. At each crossing step of an interval boundary both original values are below $`M`$, so any loss is again bounded by the displayed expression. This last fact avoids any dependence on possible much higher values elsewhere.

Use (1) with $`m=t+1`$ and core $`[-9t,9t]`$. The weighted loss from rows before $`p`$ is $`O(t)`$ by normalization and boundedness (rows constant in space have no loss). Thus
```math
 \lambda_t tM^2/8\le C\left(t+Mt+M^2 W_{t+1}/t\right),
 \qquad \lambda_t\le C(1+W_{t+1})/t^2.
```
The bound $`W_{t+1}=O(t)`$ first gives $`\lambda_t=O(1/t)`$, whence $`W_{t+1}=O(1+\log t)`$, proving (6). There is no assumption on the ratio of successive $`B_j`$.

## 4. Summability and the final comparison

Take any stationary law on the support. Since the child dominates the maximum of its two parents minus $`2r_j`$, stationarity gives
```math
 \tfrac12\mathbb E|\Delta z_{j-1}|\le
 \mathbb E z_{j,0}-\mathbb E z_{j-1,0}+2r_j .
```
Hence $`\sum_{j=1}^{l}\mathbb E|\Delta z_j|=O(l)`$ by (4) and $`V_{l+1}=O(l)`$. Summing (6) over dyadic blocks yields
```math
 \sum_{p\le j<n}\lambda_j\mathbb E|\Delta z_j|\le C_6, \tag{7}
```
uniformly in the stationary law, horizon and weights. The same sum over $`1\le j<p`$ is bounded since the positive-energy weights are bounded and rows of original zero energy are constant in space throughout the support.

Choose a large fixed $`M`$ and then a fixed $`j>p`$ such that $`z_{j,0}>4M`$ has positive probability under the original law, by (5) and the definition of support. Condition the law on the invariant event that this happens somewhere in the row. By recurrence, almost surely in this conditional law it happens arbitrarily far on both sides. Indeed use recurrence in both directions at the origin, then all countably many shifts. In the fixed sample choose two such columns $`x<-j`$ and $`x'>j`$, at distance $`L`$. By (1) of the window note, for all sufficiently large $`n`$ there are at least $`2L`$ steps of one sign between $`j+1`$ and $`n`$ with price at most $`M/L`$. For any $`s<p`$ any path from $`(s,0)`$ of cost below $`M`$ reaches row $`j`$ between the two columns. As in §2 we can reach its terminal site from one of the two high entries with total cost at most $`2M`$, hence terminal height at least $`2M`$. Thus almost surely
```math
 \min_{1\le s<p} C_{s,0}^{(n)}\ge M\qquad\text{for all sufficiently large }n,
```
where the cap uses top $`n`$. In particular choose $`n`$ so that this holds with probability at least $`1/2`$ at that horizon in the conditional law.

For $`s=s(n)`$ replace each entry in row $`s`$ with independent probability $`1/2`$ by the maximum of its old value and $`\min(C_{s,i}^{(n)}, M)`$, leaving it unchanged otherwise. Propagate increases upwards by taking the maximum with the parent bounds. No change at $`n`$ is needed. The variance estimate gives a new expected energy on row $`s`$ at least $`M^2/32`$ for $`M`$ larger than twice all the early bounds. The old weighted energy there is bounded. All other changes are increases only up to $`M`$, so the weighted losses per column are at most
```math
 M\sum_{s<j<n}\lambda_j\mathbb E|\Delta z_j|=O(M)
```
by (7) and its early-row analogue. The lower bound $`\lambda_s\ge c_1`$ gives a contradiction for sufficiently large $`M`$, by the comparison on stationary laws supported on the original support. This proves the theorem.
