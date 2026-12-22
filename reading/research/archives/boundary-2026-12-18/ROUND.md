> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/ROUND.md) · source SHA-256 `0f6022d319d31e03ef1659aa1d51d91a26bd79b56027efee108159410ea3f17f`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Rounding heights on a curved patch

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This removes the within-row accuracy requirement of [OFFSET.md](OFFSET.md) at the cost of a longer arc. The scaled sideways displacement may vary along the arc. There is no assumed rate of convergence of its local limits. Arbitrarily small strict gaps are allowed throughout.

## Result

In the strict polygon setting of [PROOF.md](PROOF.md) write $`q=D^{-1/2}`$. Suppose an arc of at least $`c_0/q`$ consecutive sides has turns $`cq^2\le\delta_i\le C q^2`$, with $`c_0,c,C>0`$ fixed. Suppose there are distinct interior sites in every fixed number of layers on these arcs for all sufficiently large members, written
```math
 x_{j,i}=p_i+(j/2+2a q u_{j,i})e_i+(ja+q h_{j,i})J e_i,\quad
 |h_{j,i}|\le B_j,\qquad u_{0,i}=0 .
```
All $`B_j`$ are finite with no restriction on their growth. Assume
```math
 \sup_i |u_{1,i}|=o(1),\qquad
 \limsup_{D\to\infty}\max_i \sum_{j=1}^m |u_{j,i}-u_{j-1,i}|\le V<\infty
 \quad\text{for each fixed }m. \tag{1}
```
The same $`V`$ is used for all $`m`$.

**Theorem.** These hypotheses are impossible in a sequence of global diameter minimizers. On a full cycle the first condition in (1) is automatic under the other hypotheses. It can also be dropped if the arc length divided by $`1/q`$ tends to infinity.

The proof has two parts. A long arc supplies a stationary limit with some very high sites. In such a limit, coordinated rounding increases horizontal spacing. A small change of the original tangential positions then opens a gap at the wall.

## Obtaining high sites

By §2 of [DRIFT.md](DRIFT.md), after possibly trimming the ends we have
```math
 2a q u_{1,i}=O(q^2)
```
on an arc still of length at least $`c_1/q`$ with $`c_1>0`$. Indeed every wall vertex has to be blocked by one of the two incident first-row sites. Between unused sites the tangential offsets of used sites increase by at least $`ac q^2/2`$ per step. At either end of such a run beside an unused site they are $`O(q^2)`$, by the signs forced by the two wall contacts there and the $`O(q^2)`$ bound for downward increments. Any open end run has length $`o(1/q)`$ under the first condition of (1), and $`O(1/q)`$ otherwise. On a cycle all sites cannot be used because of the increase. These arguments use only that $`q h_1=O(q)`$ and that the first-row offsets are $`O(q)`$, which follows from (1).

Write $`t_{j,i}=2a q u_{j,i}`$. For a fixed row $`j`$ the steps in its local frames have components
```math
 1+\Delta t_{j,i}-ja\delta_{i+1}+O_j(q^3),\qquad
 q\,\Delta h_{j,i}+O_j(q^2),
```
where $`\Delta`$ denotes forward difference. In row 1 this implies that in every $`L_0`$ consecutive positions there is a height at least $`2d_0>0`$, with $`L_0,d_0`$ fixed. Indeed sum the horizontal squared-distance inequalities as in (4) of the offset note. Endpoint terms are bounded after division by $`q^2`$, while the curvature cost is at least $`ac`$ per step after division. Heights are nonnegative in row 1.

Trim a further bounded fraction from both ends and take an interval of length $`L\sim c_2/q`$ with $`c_2>0`$. For any fixed $`j`$, horizontal separation gives $`\Delta t_{j,i}\ge-O_j(q^2)`$. As $`|t_{j,i}|\le 2a q(V+o(1))`$, we have
```math
 \sum |\Delta t_{j,i}|=O_j(q),\qquad
 \sum |\Delta t_{j,i}|^2=O_j(q^2).
```
Take a subsequential weak limit of the array seen from a uniform index of the interval, using the compact boxes for each row and padding beyond the available patch. The limiting probability law is shift invariant. For each $`j`$, $`u_{j,i}`$ is almost surely constant in the horizontal index, since the mean absolute difference tends to zero. Denote the constant by $`u_j`$. Almost surely $`u_1=0`$ and $`\sum_{j\ge1}|u_j-u_{j-1}|\le V`$. The diagonal inequalities pass to the limit by the expansion of the offset note. Use
```math
 r_j=|u_j-u_{j-1}|,\qquad V_j=\sum_{s=1}^j r_s,\quad z_{j,i}=h_{j,i}-V_j.
```
For edges to either parent in the preceding row, at indices $`i,i+1`$, we have
```math
 z_{\rm child}\ge z_{\rm parent}-b,\qquad
 b\in\{0,2r_j\}, \tag{2}
```
one of each cost, in the same order throughout the row. Thus $`z\ge0`$. Also $`w_{j,i}=z_{j,i}+2V_j`$ is nondecreasing on every ascending edge.

For each fixed $`j`$ summing the squared horizontal inequalities, dividing by $`2q^2 L`$ and using the two variation bounds gives
```math
 \tfrac12\mathbb E(\Delta z_j)^2
 =\tfrac12\mathbb E(\Delta h_j)^2\ge jac-4a V/c_2. \tag{3}
```
Here and below $`\Delta z_j=z_{j,1}-z_{j,0}`$. The endpoint error bound is independent of $`j`$. In particular for any fixed $`A`$ there is a fixed row with positive probability of $`z_{j,0}>2A+2V`$.

## Choosing a limiting array

All constants used to choose $`A`$ below are independent of the law's ergodic component. We first explain this uniformity. The row-1 peaks of size $`2d_0`$ occur in each $`L_0`$-window. Following the parent of zero cost shows that this remains true of $`z`$ in every row, since this ancestry is just an index shift. Among $`1+\lfloor 2V/d_0\rfloor`$ consecutive disjoint groups of $`L_0`$ transitions, at least one has sum of $`r_j`$ at most $`d_0/2`$. On crossing this group, a site sees at least $`L_0`$ consecutive ancestors, and loses at most $`d_0`$ from any one of them. Therefore
```math
 z_{j,i}\ge d_0\quad(j\ge p),\qquad
 p=1+L_0(1+\lfloor2V/d_0\rfloor).
```
This lower bound persists by the zero-cost parent. Put $`B=\max(1,d_0,B_1,\ldots,B_{p-1})`$ and choose
```math
 A>100 (1+V/d_0)(B+V). \tag{4}
```

By (3) and ergodic decomposition we can now use one ergodic component on which $`z_{j,0}>2A+2V`$ has positive probability for some fixed row $`j`$. The phases are fixed constants in this component. By the ergodic theorem almost every array has such high sites unboundedly far to both sides in this row. Take one array generic for the component, in the support of the original limiting law. Existence follows by applying the ergodic theorem to a countable dense family of continuous functions on the compact array space and using that the original support has full measure in almost every component. Every fixed window of that array is approximated by actual packings with $`D\to\infty`$, because any neighbourhood of the window has positive original limiting probability. Use expectation in this component from now on.

## Realizing finite improvements

Let $`E_j=\tfrac12\mathbb E(\Delta z_j)^2`$. Use exactly the finite-row rules in the realization argument of [OFFSET.md](OFFSET.md), on rows 1 through $`m`$, for $`m\ge p`$. They preserve (2) with zero row and fixed top row $`m+1`$, and are continuous finite-window rules on this component and the chosen array. Finite mixtures and independent bits are allowed. If every expected energy strictly improves, take a long finite sample of the generic array. Independent blocks, descending minima, the two adaptive cuts with an $`\eta\in(0,d_0)`$ avoiding all values of this array, and strict interpolation work as there. The top has the required lower bound $`d_0`$. The resulting finite patch has strictly improved energy in every changed row, including its two end steps, and every affected diagonal is strict in (2).

Here is the change needed for horizontal positions. No limit of $`t/q^2`$ is required. In each moved interval with fixed neighbouring indices $`l,r`$, let
```math
 \gamma_j=\frac1{2(r-l)}
 \sum_{i=l}^{r-1}\left((\Delta Z_{j,i})^2-(\Delta z_{j,i})^2\right)>0 ,
```
using final residual heights $`Z`$ in place of $`z`$. Starting at $`l`$ define a correction $`v`$ by $`v_l=0`$ and
```math
 v_{i+1}-v_i=\gamma_j+\tfrac12
 \left((\Delta z_{j,i})^2-(\Delta Z_{j,i})^2\right).
```
It ends at $`v_r=0`$. Along an approximating sequence use $`t_{j,i}+q^2 v_i`$ in place of the actual tangential offset, and height $`V_j+Z_{j,i}`$ at changed sites in scaled coordinates. The new squared length of each step exceeds the old by $`2q^2\gamma_j+o(q^2)`$ from the horizontal expansion. In particular there is no need to assume small errors after dividing the *old* offsets by $`q^2`$. The new diagonal margins are strictly positive of order $`q`$ by (2). The hexagon and reflection tests at the end of the offset note's realization argument give a contradiction.

## Weights and a uniform bound

If there is no such improvement, separation and passage to a subsequence as in the offset note give nonnegative bounded weights with
```math
 \sum_{j<p}\lambda_j E_j=1,\qquad
 \sum_j\lambda_j(E_j(Z)-E_j)\le0 \tag{5}
```
for every finite-row rule. For precision two small adjustments to normalization are needed. For any $`j\ge p`$ subtract $`d_0`$ with truncation from the lower rows, and subtract either 0 or $`d_0`$ by independent fair bits in row $`j`$. This bounds $`\lambda_j d_0^2/4`$ by $`\sum_{s<p}\lambda_s E_s`$ for every finite separating vector. To see the normalizations are bounded even if some $`E_s=0`$, set all rows below $`s<p`$ to zero and replace $`z_{s,i}`$ by $`\xi_i z_{s,i}`$ with independent fair bits. This preserves (2), and for $`E_s=0`$ its gain in row $`s`$ is $`\mathbb E z_{s,0}^2/4>0`$ by the syndetic peaks. So each coefficient with zero energy is bounded by a constant times the same normalizing sum. The others are bounded by division by their positive energies. Thus the sum is nonzero and the limit in (5) exists along a subsequence.

For a step in residual height let $`l,u`$ now denote its lower and upper endpoints and put $`d=u-l`$. For $`H\ge d_0`$ define
```math
 Q(H)=\sum_j\lambda_j\mathbb E\left[d\,|[l,u]\cap[0,H]|\right].
```
The bars inside mean interval length. We claim
```math
 Q(H)\le2+2(H+2V)/d_0. \tag{6}
```
Use the change on rows 1 through $`J`$
```math
 z\mapsto z-\epsilon T_j(z),\qquad
 T_j(z)=\min(z,d_0)\left(1-\frac{z+2V_j}{H+2V}\right)_+ .
```
For $`0<\epsilon<1/2`$ the maps are increasing and nonnegative. At parent value $`x\ge b`$ the child correction $`T_j(x-b)`$ is at most $`T_{j-1}(x)`$ by $`b\le2r_j`$. For $`x<b`$ feasibility follows from the downward change and nonnegativity. Leaving the top fixed is allowed since the change is downward. By expansion, (5) implies $`\sum_{j\le J}\lambda_j\mathbb E[\Delta z_j\Delta T_j]\ge0`$. The slope of $`T_j`$ is at most 1 on $`[0,d_0]`$, is $`-d_0/(H+2V)`$ on $`[d_0,H]`$ and is nonpositive above $`H`$. Only rows below $`p`$ can meet the first open range. They contribute at most 2 to the integral of $`d`$ times the length of intersection with this range by (5). Integrate the slopes across each step and pass to $`J\to\infty`$ to obtain (6).

## A common random threshold

Fix $`A\le M\le 2A`$ and $`0<U<M`$. Apply in all rows the same rule
```math
 R_{j,i}=\max(z_{j,i},M)\ \mathbf 1_{\{w_{j,i}\ge U\}} . \tag{7}
```
Here $`w=z+2V_j`$. Values at least $`M`$ are unchanged. Row zero stays zero. Since $`w`$ is nondecreasing along ascending edges, when a parent is rounded up the child is also at least $`M`$. The map $`x\mapsto\max(x,M)`$ is nondecreasing and 1-Lipschitz. These facts prove (2). For $`U`$ uniform on $`(0,M)`$ the zeros and the high values in a row are coupled, which matters for the horizontal distances.

We justify the use of (5) with (7). First cut off at row $`J`$, with $`J\ge p`$. Make the same requests (7) in rows 1 through $`J`$ but apply the descending minima against the fixed top $`J+1`$ and the costs in (2). Equivalently at each site take the smaller of its request and the minimum, over paths to the fixed top, of the value at the end plus the path cost. This latter minimum is at least the original value by (2). Continuous approximations to the indicator from the left on $`[U-\delta,U]`$, with $`0<\delta<U`$, give admissible continuous finite rules. Indeed the multiplier is in $`[0,1]`$ and cannot decrease along an ascending edge. Bounded convergence for the fixed rows gives (5) for the truncated rule.

For almost every array, and each fixed site, the truncation eventually does nothing. In the high row from the component choice there are points higher than $`2A+2V`$ arbitrarily far in both directions. Choose one sufficiently far on either side. Their descendant intervals, each expanding one position per row to the left, eventually overlap and cover the entire interval of top descendants of the fixed site. Each of these top values exceeds $`2A`$ by the cumulative bound $`2V`$ on the loss. A request above $`2A`$ equals the original and is never clipped.

The negative parts of the changes of squared differences have an integrable majorant after weighting. Both heights above $`M`$ give no change. If both are at most $`2A`$ the loss is at most $`d^2`$. If $`u>2A`$ and $`l\le 2A`$ the upper endpoint stays fixed and the lower can increase by at most $`2A-l`$, so the loss is at most $`2d(2A-l)`$. The sum of both bounds is controlled by $`2Q(2A)`$. Fatou's lemma therefore gives (5) for (7), also on averaging over $`M,U`$ by using the same argument on the product probability space.

## The gain

Take $`M`$ uniform on $`[A,2A]`$ and then $`U`$ uniform on $`(0,M)`$. We use squared differences without the factor $`1/2`$.

* In each row $`j<p`$ the two endpoints are below $`M-2V_j`$, and the conditional expectation of the new squared difference is $`M d`$, since the interval between the two thresholds has length $`d`$. Its gain over $`d^2`$ is at least $`(A/B-1)d^2`$.
* If $`u\le M`$, the new expected squared difference conditional on $`M`$ is
```math
 M\, |[l,u]\cap[0,M-2V_j]|.
```
Since $`d\le M`$, the loss is at most $`d\, |[l,u]\cap[M-2V,M]|`$. Averaging this bound on the event $`u\le M`$ costs at most $`(2V/A)d\,|[l,u]\cap[0,2A]|`$, by integrating over the possible heights inside that interval.
* If $`l\le M<u`$, the upper endpoint stays fixed. The mean lower endpoint is $`\min(l+2V_j,M)`$, at most $`2V`$ above its old value. By convexity the loss conditional on $`M`$ is at most $`4Vd`$. The probability of this crossing is at most $`|[l,u]\cap[0,2A]|/A`$.
* If $`l>M`$ there is no change.

Use the first bound on rows below $`p`$ and the other bounds on the remaining rows. By (5) and (6), total expected weighted gain is at least
```math
 2(A/B-1) -\frac{6V}{A}\left(2+\frac{4A+4V}{d_0}\right)>0
```
by (4). This contradicts (5). The strict positive gain is used to disprove the existence of separating weights. The actual geometric movement requires only finitely many rows and finitely many columns. This proves the theorem.

The remaining hypotheses are substantial. The proof needs the arc length, the first-row control, a site at each specified position through each fixed depth, and a uniform bound on total scaled sideways variation across the rows in (1). Global optimality alone has not been shown to imply them.
