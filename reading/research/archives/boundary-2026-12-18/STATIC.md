> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/STATIC.md) · source SHA-256 `cd35fc7830d98d9a32a22dde59ca86b0bf80345ddf058b23c1d8edf184c64ed5`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# The limit in a column when the prices favour one direction

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

All assumptions and notation from [PRICE.md](PRICE.md) remain in force. The conclusion concerns the selected limiting law on full rows in that note.

## 1. The limit and admissible lowerings

Define
```math
 h_i=\lim_{j\to\infty}z_{j,i}\in[0,\infty],\quad
 P=\liminf_{\sigma_j=+1}2r_j,\qquad N=\liminf_{\sigma_j=-1}2r_j
```
with value $`+\infty`$ for finitely many occurrences. Both prices are positive and at least one is finite. The column inequalities give $`h_{i+1}\ge h_i-P`$ when $`P`$ is finite and $`h_i\ge h_{i+1}-N`$ when $`N`$ is finite. Almost surely the $`h_i`$ are either all finite or all infinite, since infinity propagates in at least one direction and an invariant random half-line with a finite starting point is impossible.

On the event of finite values the following facts hold.

* We have $`\mathbb E[|\Delta h_0|^2;\ h\text{ finite}]<\infty`$. Indeed use (5) of the price note divided by $`m`$ with fixed $`M`$. The truncated horizontal differences squared are bounded by its integrands. Use convergence of the columns, nonnegative bounded weights with positive arithmetic mean in the limit, Fatou's lemma and then monotone convergence in $`M`$.
* No finite change to values $`0\le h'_i\le h_i`$ with the same two static inequalities can increase the sum of squared horizontal differences on the affected steps.

For the second assertion suppose a finite change gave a strict gain. Let $`I`$ be the set of strictly changed sites, and increase its targets slightly to $`(1-\tau)h'_i+\tau C`$ where $`C`$ is larger than every target, every value in $`I`$ and the values of its immediate neighbours. With $`\tau>0`$ small, all remain strictly below $`h_i`$, keeping the gain. These targets have strict incoming inequalities at each changed site. For an unchanged incoming neighbour this follows by the increase of the target, and for two changed sites by the positive price. Missing infinite-price requirements are eventually automatic, since only bounded values enter. Thus the incoming inequalities hold for all sufficiently late actual prices.

From some fixed row $`j_0`$ through a large row $`m-1`$ cap $`z`$ by these targets on $`I`$, keeping all other values. The min operation preserves every required inequality. A fixed neighbour has height at most its limit and lowering only a parent does no harm. At earlier rows use descending minima from the two children, leaving the wall alone. The corrections change only a fixed finite set, and the top is admissible. By convergence to $`h`$ the gain per sufficiently late row before weighting is bounded away from zero, while the total cost in earlier rows is bounded independently of $`m`$. Positive limiting average weight contradicts finite maximality.

## 2. Infinity is impossible if one price is infinite

Reflect to assume $`P<\infty`$, $`N=+\infty`$. For any $`p\in(0,P)`$ and large integer $`L`$ use a static pattern $`a_i`$ repeating $`pL,p(L-1),\ldots,p,0`$ in that order with uniformly random starting residue. This satisfies both price inequalities on all rows past a fixed $`j_0`$, depending on $`L,p`$.

With top $`m>pL+j_0+1`$, take
```math
 Z_{j,i}=\max\{(z_{j,i}-m)_+,\ \min(z_{j,i},a_i)\}\qquad(j_0\le j<m).
```
Before row $`j_0`$ use just the truncated subtraction, and keep the top unchanged. This is feasible by the min and max rules and $`0\le Z\le z`$. The loss on an edge $`l\le u`$ is at most $`(u-l)|[l,u]\cap[0,m+pL]|`$, since when $`u>m+pL`$ the new larger-site value is $`u-m`$, and the former smaller endpoint is at most $`\max(l-m,pL)`$. This shows that any shrinkage of the absolute difference is at most the indicated intersection length. On a step with both values at most $`m`$, the loss bound covers the entire old energy, so one may credit the entire new energy separately. Hence by (2) and (5) of the price note, the total weighted energy of these latter steps from $`j_0`$ onward per column is at most $`C_1(m+pL)`$ with $`C_1`$ independent of $`L,p`$ (take $`j_0\ge b`$).

On the event of all heights infinite the probability of failing $`z_{j,0},z_{j,1}\ge pL`$ tends to zero there as $`j\to\infty`$. The probability of exceeding $`m`$ at either endpoint before the top tends to zero uniformly by column monotonicity and (7) of the price note at the top. Thus, dividing by $`m`$ and letting $`m\to\infty`$, the credited amount divided by $`m`$ has lower limit at least
```math
 \mathbb P(h\text{ infinite})\,w\,p^2 L/2
```
by averaging the pattern, with $`w>0`$ from §4 of that note. Letting $`L\to\infty`$ for fixed $`p`$ proves finiteness almost surely.

## 3. The positive runs

Continue with $`P<\infty`$, $`N=+\infty`$. Set $`b_i=P+h_i-h_{i-1}\ge0`$. On any fixed interval with fixed exterior, maximizing squared differences is equivalent to maximizing the sum of $`b_i^2`$, since the sum of the first differences is fixed.

For consecutive positive $`b_i,b_j`$ with $`i<j`$ the heights from $`i`$ through $`j-1`$ decrease by $`P`$ each step. If $`h_{j-1}>0`$, lower all those heights by $`d=\min(b_i,h_{j-1})`$. The only changes of $`b`$ are $`b_i\mapsto b_i-d`$ and $`b_j\mapsto b_j+d`$. Finite maximality gives
```math
 b_i\ge b_j+d,\qquad
 d=h_{j-1},\qquad b_i\ge P+h_j.\tag{1}
```
In particular $`h_j\le h_i-h_{i-1}\le h_i`$.

Almost surely there are zero heights arbitrarily far in each direction. Otherwise restrict by stationarity to the event of no zeros. Positive $`b_i`$ occur arbitrarily far both ways there since a right tail of zeros of $`b`$ contradicts nonnegativity and a finite first index is impossible. The positive $`b_i`$ would decrease strictly by (1). For a rational level strictly between any two successive values this gives a unique last index above that level almost surely on an invariant event. A countable union of null sets excludes this case.

In every positive run between zeros the maximum is attained at its first index. Indeed that index has positive $`b`$ and succeeding positive-$`b`$ sites do not have greater heights by (1). Each intervening step decreases by $`P`$. Also at a positive-$`b`$ index $`i`$ within a run,
```math
 h_i\le b_i+h_{i-1},
```
where the predecessor height $`h_{i-1}`$ itself is zero or at most the preceding positive $`b`$ by (1). Hence
```math
 \mathbb E[\mathbf 1_{b_0>0} h_0^2]\le 4\mathbb E b_0^2<\infty.
```
For the count of predecessors each positive $`b`$ is used at most once, by stationarity (sum over each possible displacement and translate). From each such index through the next descending string the total height is at most $`h_i(1+h_i/P)`$. The same counting argument now gives
```math
 \mathbb E h_0<\infty,\qquad \mathbb E h_0^2=\infty,\qquad
 \mathbb E[z_{j,0}^2]\sim A j^2/2 .
```
The last two facts are (11) of the price note and monotone convergence. Thus the conditional case would require unbounded positive runs between zeros with large initial jumps and an integrable height having infinite second moment. The case $`N=+\infty`$ includes finitely many appearances of the negative sign.
