> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/WINDOW.md) · source SHA-256 `1e0b3a6d134c80aed0fc0a5dfca4974d631eaec98182654da231da04d13cd43a`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Local energy comparison and the frequency of inter-row shifts

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

We work with the stationary array and necessary energy tests of [LIFT.md](LIFT.md). The new ingredient is to localize a downward energy test in space. This gives a bound at every position in the support of a stationary law, including positions which occur with very small positive probability.

## 1. Result

As in the lift note take a limiting array with row phases $`u_j`$, $`u_0=0`$, $`r_j=|u_j-u_{j-1}|`$, $`V_j=\sum_{l=1}^j r_l`$. Write $`z_{j,i}=h_{j,i}-V_j`$ for residual heights. Use the following hypotheses.

1. The law is stationary in $`i\in\mathbb Z`$. Every row is bounded by a finite constant depending on the row. The wall has $`z=0`$. The site's two parents one row lower are at indices $`i,i+1`$. Along either edge $`z_{\rm child}\ge z_{\rm parent}-b`$ with costs $`0,2r_j`$ in a fixed order across the row, either order allowed in each row $`j`$. Thus $`z\ge0`$. For some $`p\ge2`$ and $`d_0>0`$, $`z_{p,i}\ge d_0`$ throughout the support. This persists at every higher row.
2. $`E_j=\frac12\mathbb E(z_{j,1}-z_{j,0})^2`$ satisfies $`\sum_{j=1}^l E_j\ge c l^2`$ for every sufficiently large $`l`$, with $`c>0`$. Also $`V_l\le K l`$ with a fixed $`K<\infty`$.
3. For every $`m\ge p`$, no finite mixture of stationary finite-window rules on rows 1 through $`m-1`$, respecting the edge bounds and keeping row $`m`$ and the wall fixed, can strictly increase all their expected energies. Independent bits and auxiliary finite random choices are allowed. This is the test of §3 of the lift note, with the fixed top called $`m`$. In the geometric application one can use an ergodic law sampled from actual finite patches. The condition on $`p,d_0`$ supplies the room needed at the top and ends of those patches.

Then necessarily
```math
 \boxed{\quad \lim_{m\to\infty}\frac1m\#\{1\le j\le m:r_j\ge\epsilon\}=0
 \quad\text{for every }\epsilon>0.\quad} \tag{1}
```
Equivalently $`\sum_{j\le m}\min(r_j,1)=o(m)`$. There is no lower bound required on the nonzero step sizes, no upper bound on individual steps beyond that implied by $`V_l`$, and no condition on their signs.

In the hypotheses with $`E_j\ge c'j`$ and fixed bounded secondary offsets in each row of [OFFSET.md](OFFSET.md), assumption 2 on the energies is automatic by summation in the stationary law. In a cyclic array with steps of the form there and uniformly bounded turns at scale $`q^2=1/D`$, the $`O(l)`$ upper bound on $`V_l`$ follows from (5) and (7) of [GROWTH.md](GROWTH.md) as the within-row phase errors are $`o(q)`$. We address the possible lack of a positive residual minimum separately below.

## 2. A second moment lower bound

Reindex horizontally in each row so that zero-cost steps keep the same column. A positive-cost step from row $`j-1`$ to row $`j`$ then moves one unit in a chosen direction $`\sigma_j\in\{-1,1\}`$. Use this convention also at zero cost on both steps, choosing either direction to be distinguished. This only translates individual rows and preserves the common stationarity as well as each energy. The array is now nondecreasing along each column.

Put $`Q_j=\mathbb E z_{j,0}^2`$. For consecutive entries $`x,y`$ in row $`j`$ served by the same parent $`v`$ with costs $`0,2r_j`$, respectively, $`x(y+2r_j)\ge v^2`$. Taking expectations gives
```math
 Q_j-E_j+2r_j\mathbb E z_{j,0}\ge Q_{j-1}.
```
Summing and using monotonicity yields
```math
 Q_l+2V_l\sqrt{Q_l}\ge c l^2 ,\qquad
 Q_l\ge c_0^2 l^2,\qquad c_0=\sqrt{K^2+c}-K>0 \tag{2}
```
for large $`l`$.

## 3. Localizing a comparison

Use assumption 3 for a fixed large $`m`$. By finite-dimensional separation, nonnegative weights $`\lambda_j`$ not all zero make the original array maximal for $`\sum_{j<m}\lambda_j E_j`$. As in §5 of the lift note,
```math
 \sum_{j<p}\lambda_j E_j=1,\qquad
 \lambda_j\le 4/d_0^2 \quad(p\le j<m) \tag{3}
```
after normalization. Briefly, lowering earlier rows by $`d_0`$ with truncation at zero permits independent downward steps of $`d_0`$ with probability $`1/2`$ on any one row $`j\ge p`$. Later sites stay put. The gain on $`j`$ is $`d_0^2/4`$ and the only losses can occur below $`p`$. This bounds the later weights. If the sum before normalization vanished, zero-energy earlier rows with positive weight could be handled by taking the first such row $`s`$, zeroing rows below it, assigning independent $`0,d_0`$ on row $`s`$, and taking $`\max(z,d_0)`$ above $`s`$ through $`p-1`$. This loses no weighted energy and gains on $`s`$. Thus normalization is valid. Choose $`s<p`$ with $`\lambda_s E_s\ge1/(p-1)`$, so $`\lambda_s`$ is bounded below by a fixed positive number. The choice may depend on $`m`$.

We will compare ordinary **sums** of weighted energies for operations in any finite horizontal box on any array in the support. For the rules used here this follows from stationarity. If one such operation has positive expected total gain on a given array, it has positive gain in an open cylinder and occurs there with positive probability. The operations below are continuous on the input window for fixed parameters, except a choice that can be made in advance with strict room. Make the operation only there on widely spaced translates of the box and average uniformly over the starting residue. Changed positions for separate boxes, including the edges needed in the tests, are disjoint and independently admissible. This gives positive mean gain. To use only continuous local rules and finite mixtures as in the lift note, take a closed subcylinder of positive measure inside the open cylinder, and a continuous function equal to one on it and zero outside a slightly larger neighbourhood still in the cylinder. Interpolate the change by that factor. The transition set can have arbitrarily small probability by regularity (one may use a compact subset in place of a closed subcylinder). Changes remain admissible by convexity, and costs are uniformly bounded for this fixed operation on finitely many bounded rows. The averaging over the starting residue can alternatively be implemented by independent random markers: use a box when its marker is one and the other markers within twice the required separation are zero. This gives equal positive selection probabilities, commutes with translations, and permits finitely many bits in each window. Consequently no such positive total gain is possible, including for a one-sided directional derivative of a feasible change if the derivative were positive.

Fix any constant $`A>0`$. On row $`s`$ define the cap
```math
 C_{s,i}=\min\{z_{m,k}+\text{cost of the path}: (s,i)\to(m,k)\}.
```
We claim that on every interval of length $`O(m)`$, on every array in the support,
```math
 \boxed{\quad \#\{i:C_{s,i}\ge A m\}=O_A(1).\quad} \tag{4}
```
The implicit bound can depend on the constant in the interval length and the given law, but not on $`m`$ or the chosen interval.

### Local downward estimate

Fix a core interval $`I`$ of length $`O(m)`$ and put $`M=Am`$, $`H=1+M+2V_m`$. At each column in row $`j<m`$ put
```math
 \chi_{j,i}=\max(0,1-(\operatorname{dist}(i,I)-(m-j))_+/m).
```
These functions equal one on the core, are supported on $`O(m)`$ columns, have horizontal differences at most $`1/m`$ in absolute value, and do not increase along either upward step. For small $`\epsilon>0`$ change $`z_{j,i}`$ to
```math
 z_{j,i}-\epsilon T_{j,i},\qquad
 T_{j,i}=\chi_{j,i}^2\min(z_{j,i},d_0)(H-2V_j-z_{j,i})_+ .
```
Leave row $`m`$ alone. This is feasible. Each scalar map is increasing and fixes zero for small $`\epsilon`$. At parent value $`x\ge b`$ the child correction at $`x-b`$ is at most the parent correction at $`x`$, by the cutoff order, $`b\le2r_j`$ and the monotonicity of the minimum factor. For $`x<b`$ the new parent is still below $`b`$.

By maximality $`\sum\lambda_j\Delta z\,\Delta T\ge0`$ summed over all horizontal steps, using the forward difference. Rows $`j<p`$ contribute at most $`O(Hm)`$ in absolute value, since their heights are bounded and the weights of positive-energy rows are bounded by (3). A zero-energy row is constant in space throughout the support by continuity and stationarity.

On a later step let $`l\le u`$ be the heights, $`d=u-l`$, and write $`\chi_l,\chi_u`$ for the corresponding cutoffs. In the core
```math
 \Delta z\,\Delta T\le -d_0 d\, |[l,u]\cap[0,M]| .
```
Outside the core (including crossing steps) any positive contribution is at most
```math
 d_0 H^2 |\chi_u-\chi_l|^2 .
```
Indeed it must have $`u<H-2V_j`$ and $`\chi_u>\chi_l`$, and after division by $`d_0`$ the term is bounded by $`2dH\chi_u|\chi_u-\chi_l|-d^2\chi_u^2`$. There are $`O(m^2)`$ steps with a nonzero cutoff. Since $`H=O_A(m)`$ we have proved
```math
 \sum_{j=p}^{m-1}\lambda_j
 \sum_{[i,i+1]\subset I} d\,|[l,u]\cap[0,M]|=O_A(m^2). \tag{5}
```
Every bound is uniform in the sample and position of the core.

### Testing high caps

On an interval of length $`O(m)`$ mark any fixed set of $`N`$ sites in row $`s`$ with cap $`\ge M`$. At each marked site raise the value to $`M/2`$ with independent probability $`1/2`$, otherwise leave it alone. For large $`m`$ this raises the old value whenever selected, since row $`s`$ is bounded. Propagate the necessary increases upwards by replacing each child by the maximum of its old value and its two parent requests minus the respective costs. The top is unchanged by the cap condition. This is an admissible operation for all inputs in an open cylinder about the sample, using the same marked positions, since the caps exceed $`M/2`$ strictly. Only an $`O(m)`$ length interval of columns is touched. Include one extra column at each end when choosing $`I`$ in (5).

The expected new sum of half squared differences in row $`s`$ on affected edges is at least the sum of variances of the marked values, by independence and counting both incident edges. This is $`\ge N M^2/64`$ for large $`m`$. All old energies through row $`p-1`$ in that interval have total weight $`O(m)`$. On later rows the changes only increase heights and only raise them as far as $`M/2`$. On a step with old values $`l\le u`$, the loss of half squared difference is at most $`d\, |[l,u]\cap[0,M]|`$, as in §5 of the lift note. By (5) all weighted losses are $`O_A(m^2)`$. With the lower bound for $`\lambda_s`$, maximality gives $`N M^2=O_A(m^2)`$. This proves (4).
## 4. Transferring large heights to earlier caps

Suppose (1) fails. Along infinitely many $`m`$ at least a fixed positive fraction of the first $`m`$ steps have $`r_j\ge\epsilon`$ for some fixed $`\epsilon>0`$. By $`V_m\le Km`$, discarding $`r_j>R`$ for a sufficiently large fixed $`R`$ leaves a positive fraction. By passing to a subsequence and if necessary reflecting the horizontal index we may choose $`d>0`$ such that for each such $`m`$ there are at least $`dm`$ steps with
```math
 \epsilon\le r_j\le R,\qquad \sigma_j=+1.
```
Call these the chosen steps. Fix any $`0<\tau<d/(10+1/\epsilon)`$ and write $`j=\lfloor\tau m\rfloor`$. All paths from row $`s`$ with cost $`<j`$ have more than $`5j`$ unused chosen steps **after** row $`j`$, since at most $`j`$ are earlier and at most $`j/(2\epsilon)`$ taken. Unused here means going straight when the alternative was a step to the right. Thus any such suffix displacement may be increased by any integer $`t`$ between zero and $`5j`$ at an added cost of at most $`2Rt`$.

First we have the uniform bound, for all sufficiently large $`m`$ on this subsequence,
```math
 z_{j,x}\le A_0 j,\qquad A_0=3+8R.\tag{6}
```
Indeed, suppose it fails at some $`x`$. For every $`i\in[x+2j,x+3j]`$ and path of cost $`<j`$ from $`(s,i)`$, the column $`y`$ reached at $`j`$ satisfies $`j\le y-x\le4j`$. Copy the suffix, starting instead at $`(j,x)`$, increasing displacement by $`y-x`$. The terminal site has height at least $`z_{j,x}-j-8Rj\ge j`$. Hence $`C_{s,i}\ge j`$ for all these columns, contrary to (4) with $`A=\tau/2`$. This proves (6), uniformly in $`x`$ and throughout the support. The threshold on $`m`$ may depend on $`\tau`$, while $`A_0`$ does not.

By (2) and (6) there are fixed $`c_2,\delta>0`$, independent of $`\tau`$, such that
```math
 \mathbb P(z_{j,0}\ge c_2j)\ge\delta \tag{7}
```
for all large $`m`$ in this subsequence. For example use $`c_2=c_0/2`$, $`\delta=\min(1/2,c_0^2/(2A_0^2))`$. Refer to entries satisfying this threshold as high. Consider
```math
 f=\lim_{\alpha\downarrow0}\limsup_m
 \frac1m\#\{k\le m:r_k\le\alpha\}
```
with the limsup taken on the same subsequence.

**If $`f=0`$**, fix an allowed $`\tau`$ and $`0<\beta<1/2`$ so small that $`10R\beta<c_2/2`$. Choose $`\alpha>0`$ such that fewer than $`\beta j`$ steps through $`m`$ have $`r_k\le\alpha`$, for every sufficiently large $`m`$ on the subsequence. Fix $`0<\gamma<\min(1,\alpha\beta,c_2/4)`$. In an array with one high entry at $`(j,x)`$ use all starting columns
```math
 x+2\beta j\le i\le x+3\beta j
```
in row $`s`$. Any path with cost $`<\gamma j`$ from such a column displaces by at most $`\beta j+\gamma j/(2\alpha)\le1.5\beta j`$ in absolute value through row $`j`$. Hence $`0\le y-x\le5\beta j`$. Copying the suffix as before gives a terminal height $`\ge c_2j-\gamma j-10R\beta j\ge\gamma j`$. Thus all these caps are $`\ge\gamma j`$, contradicting (4) with $`A=\gamma\tau/2`$.

**If $`f>0`$**, put $`B=\lceil20/\delta\rceil`$. Choose $`\tau`$ still as above and so small that $`(1+4B)\tau<f/2`$. Choose $`\alpha>0`$ with $`2B\alpha<c_2/2`$. On an infinite further subsequence at least $`fm/2`$ steps through $`m`$ have $`r_k\le\alpha`$. Thus after row $`j`$ at least $`2Bj`$ such steps share one sign. By (7) the expected count of high entries in $`[0,Bj]`$ is at least $`20j`$. On some array there are high entries at $`x<x'`$ separated by at least $`4j`$ and at most $`Bj`$.

For $`x+j\le i\le x'-j`$ take any path from row $`s`$ of cost $`<\gamma j`$, where $`\gamma=c_2/4`$. Its column $`y`$ at $`j`$ lies in $`[x,x']`$. Among the $`2Bj`$ selected cheap steps of like sign along the suffix at least $`Bj`$ go straight or at least $`Bj`$ turn. Accordingly the suffix displacement can be changed either by every integer from 0 through $`Bj`$, or by every integer from $`-Bj`$ through 0, for added cost $`\le 2B\alpha j`$. In the former case start at $`x`$ and add $`y-x`$ to the displacement, in the latter start at $`x'`$ and add $`y-x'`$. Thus the terminal height is $`\ge c_2j-\gamma j-2B\alpha j\ge\gamma j`$. Again (4) is violated.

This exhausts the cases and proves (1).

## 5. What concentration would still be necessary

In fact the last argument gives a further restriction when (1) holds. For every fixed $`c_2>0`$ and $`B\ge5`$, two high entries in row $`j`$ at distance between $`4j`$ and $`Bj`$ are impossible on the support for all large $`j`$. Take $`m=\lceil (4B+4)j\rceil`$. By (1) there are enough steps of like sign with $`r_k\le\alpha`$ after $`j`$ for any fixed $`\alpha>0`$. Apply the same path argument with these two entries and (4). Since $`B`$ is arbitrary, stationarity implies
```math
 z_{j,0}/j\longrightarrow0 \quad\text{in probability}.
```
Indeed the number of high entries in $`[0,Bj]`$ is then at most $`4j+1`$. In view of (2), for any fixed $`A>0`$,
```math
 \liminf_j\mathbb E\left[(z_{j,0}/j)^2\,\mathbf 1_{z_{j,0}>Aj}\right]\ge c_0^2.
```
This allows exceptionally tall, sparsely located groups. Excluding those, and dealing with the absence of a positive minimum in assumption 1, need additional arguments.
