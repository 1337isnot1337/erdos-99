> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/SWITCH.md) · source SHA-256 `9cd0652b900dde7690e71409a166b19c31b7fef55b46a5d16fdc8b75b71b4b80`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Reversals of the shifts in a complete cyclic array

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Assume the complete cyclic arrays of §1 of [RESET.md](RESET.md), with the same scale, bounded normalized turns and common leading tangential shift in each row. The curvature bounds need no further restriction on their ratio. Write $`a=\sqrt3/2`$.

The shifts are $`u_0=u_1=0,u_2,\ldots`$ in units of $`2aD^{-1/2}`$. For $`j\ge2`$ put $`p_j=2|u_j-u_{j-1}|`$ and let $`\sigma_j=\pm1`$ be the direction of the step of price $`p_j`$ in the column convention. Thus $`\sigma_j`$ records the sign of $`u_j-u_{j-1}`$ up to a fixed choice of orientation. By [THRESHOLD.md](THRESHOLD.md) and the reset note, for constants $`p_*,K>0`$,
```math
 p_j\ge p_*,\qquad S_m=\sum_{j=2}^m p_j\le Km.
```

**Result.** For any $`\epsilon>0`$ there are $`k<\infty`$ and $`P<\infty`$ such that, outside a set of starts of upper density below $`\epsilon`$, every block of $`k`$ successive steps contains **both signs with price at most $`P`$**. In particular neither sign nor the switches between signs can have lower density zero. This excludes the one-direction case in the full cyclic setting, including the cases with rare large rises studied under additional assumptions in [DEFICITS.md](DEFICITS.md).

We also obtain a description at typical large row numbers. In a limiting time window, the typical spatial increments in a certain stationary comparison law have just two values, the two extremal slopes for that whole limiting price sequence. Both signs must repeat near their least prices with bounded gaps in that limiting sequence. The gap bounds here may depend on the limiting sequence. These conclusions concern a law with a **fixed** change to the first nonzero shift. It need not be the law of [PRICE.md](PRICE.md).

## 1. Keeping a fixed amount of height available

Choose $`0<d<\min(1,p_2/8)`$. Make the common phase change of §3 of the reset note, keeping $`d`$ fixed however large the number of rows. In residual height coordinates the new price at 2 is $`p_2-2d`$, and all later prices are the same. The fixed top $`n`$ in these coordinates is $`z_n+d`$. The original residuals in column coordinates satisfy
```math
 z_{j,i}\ge z_{j-1,i},\qquad
 z_{j,i+\sigma_j}\ge z_{j-1,i}-p_j,\qquad z_{1,i}\ge0 .
```
Each fixed row has a deterministic finite upper bound. For a horizontally stationary law put $`D_j=|z_{j,1}-z_{j,0}|`$, $`E_j=\mathbb E D_j^2/2`$ and use $`E_j(Z)`$ for the same quantity with a modified array $`Z`$.

For arbitrarily large $`n`$ use the separating law of §3 there with the target $`Aj`$ of §1 of the price note, $`A`$ the limit of $`a`$ times the interval mean of the normalized turns. It lies between two strictly positive constants. The vanishing difference between the mean horizontal increments and the telescoped height energy bound gives $`E_j\ge Aj`$. We only use tests with wall zero and may discard its weight. There must be positive weight somewhere else, since a wall randomly taking values $`0,d`$, followed by rows constantly $`d`$, is feasible and has positive energy there. The weight at 1 must be positive. Indeed the baseline
```math
 Y_0=Y_1=0,\qquad Y_j=z_j+d \quad(2\le j\le n)
```
has energy at least $`Aj`$ on every row from 2 onward. For any chosen row $`2\le t<n`$ replace the added $`d`$ by zero before $`t`$ and by independent uniform choices of $`0,d`$ there. The gain is $`d^2/4`$ in that row with no other losses from the baseline. Hence we can normalize at 1, and
```math
 \lambda_1=1,\quad 0\le\lambda_t\le4A/d^2\ (t\ge2),\qquad
 \sum_{j<n}\lambda_j E_j(Z)\le W_n:=A\sum_{j<n}j\lambda_j . \tag{1}
```
Only $`t<n`$ is involved. The weights, law and $`A`$ may depend on $`n`$.

Pass to a subsequential limit of these data for all fixed rows. Then (1) holds for every finite horizon $`m`$ in place of $`n`$, with top $`z_m+d`$. In fact one can retain the baseline above $`m`$ and discard gains there. Continuous finite-window proposals are projected to admissibility by descending minima against both children with their prices after nonnegative truncation. This preserves the proposal at the limit. We may use periodic placements with a uniformly random origin and independent random choices. We may also make measurable tests of a finite input window by continuous approximation, using bounded convergence after the projection. For example, for a finite list of flags specified by scalar threshold comparisons one can approximate the indicators by continuous ramps on the appropriate sides of the thresholds, use independent uniform random variables and average over finitely many flag lists. Equivalently bounded measurable proposals can be approximated in measure for the relevant finite input law, by regularity on compact metric spaces. Projection and passage to the limit then recover the original feasible proposals. There is no local maximality assertion on individual arrays at fixed $`d`$.

In particular whenever we leave row 1 zero and compare with $`Y`$, the **total gain from row 2 onward** is at most $`A`$. The gain bound is independent of the horizon.


## 2. Bounds on the comparison law

With $`l_j,u_j^{\rm hi}`$ the two ordered endpoints of the measured step, use $`H=M+S_m`$ and take
```math
 Z_j=z_j+d-d(H-S_j-z_j)_+/H\quad(2\le j<m)
```
in (1), keeping row 1 zero. The added term is nondecreasing on both steps and lies in $`[0,d]`$. Expansion of the square shows that
```math
 \sum_{2\le j<m}\lambda_j\mathbb E\big[D_j |[l_j,u_j^{\rm hi}]\cap[0,M]|\big]
 \le A(M+S_m)/d . \tag{2}
```

The estimates in §§2–3 of the price note now apply with fixed constants. We give the details relevant to the early height loss. The cap $`C_i^{(m)}`$ is the minimum, over paths from $`(1,i)`$ to row $`m`$, of terminal $`z_m`$ plus the **new** path cost. Put independent marks with probability one half on row 1 at sites with $`C_i^{(m)}\ge M`$ and give each marked site height $`M`$. Start the later rows from $`Y`$ and propagate the requests upwards by maxima with the appropriate prices. The weighted energy on row 1 is at least $`M^2\mathbb P(C_0^{(m)}\ge M)/4`$ by variance. Any loss above it is bounded by (2), since only increases to values at most $`M`$ are made, and subtracting the common $`d`$ leaves the original endpoints. Thus
```math
 \mathbb P(C_0^{(m)}\ge M)\le C(M+m)/M^2\qquad(M\ge1).
```
Here and below constants can depend on $`d`$. For $`z_{j,x}\ge T`$ and $`m=\lceil 10(j+T)\rceil`$, (6) of the price note gives caps at least $`\gamma T`$ on a fixed positive multiple of $`T`$ consecutive row-1 sites within distance $`T`$ of $`x`$, for all sufficiently large $`T`$. The decrease in one price changes the caps by at most $`2d`$, absorbed by halving $`\gamma`$. Stationarity and counting therefore give
```math
 \mathbb P\left(\max_{|i|\le F T}z_{j,i}\ge T\right)\le C_F(T+j)/T^2 \tag{3}
```
for fixed $`F`$. In particular the notation $`Q_j=\mathbb E z_{j,0}^2`$, $`\mu_j=\mathbb E z_{j,0}`$ gives $`\mu_j=O(\sqrt j)`$ whenever $`Q_j=O(j^2)`$ with fixed implied constant. Integrate (3) between $`\sqrt j`$ and $`j`$ and use Cauchy–Schwarz on the upper tail. Also
```math
 Q_j\ge \sum_{t\le j} E_t-S_j\mu_j,\qquad
 \mathbb E (z_{j,0}-M)_+^2\ge A j(j+1)/2-O_B(j^{3/2})\quad(0\le M\le Bj).
 \tag{4}
```
The first inequality follows by summing the product bound $`x(y+p_t)\ge v^2`$ for the two children of a parent $`v`$, $`x`$ the straight child, and using nondecreasing means. For the second, subtract at most $`2M\mu_j`$ if $`Q_j\le C_B j^2`$, and otherwise take $`\sqrt{C_B}>B+\sqrt A+1`$ and apply the triangle inequality in $`L^2`$.

Put $`w_m=W_m/(A m(m-1)/2)`$. For $`k=O(\sqrt m)`$ start at $`m-k\ge2`$ with marks at one uniform residue modulo $`k+1`$, of heights $`(z_{m-k,i}-S_m)_+`$, zero elsewhere and earlier. Propagate each height at unchanged value on all descendants through $`m-1`$. The top allows these heights by the original path costs. The separated intervals give that height squared per mark in each such row in the spatial average. By (1) and (4)
```math
 \sum_{t=m-k}^{m-1}\lambda_t
 \le(k+1)(1+O(m^{-1/2}))w_m. \tag{5}
```
This proves existence of $`w=\lim_m w_m`$ by the argument at successive squares in §3 of the price note. Explicitly the contribution $`W_m-W_{m-k}`$ for $`m=(r+1)^2,m-k=r^2`$ is at most $`(A(m(m-1)-(m-k)(m-k-1))/2+O(m))w_m`$. Thus $`w_{(r+1)^2}\le(1+O(r^{-2}))w_{r^2}`$ and all intermediate values are squeezed by monotonicity of $`W_m`$. The ordinary arithmetic means of the weights tend to $`w`$ by summation by parts.

## 3. Why the mean weight stays positive despite the fixed loss

If $`w=0`$, (5) gives $`\lambda_j\to0`$. At column $`i`$ let $`X_i`$ be the largest dyadic integer $`T\ge T_0`$ with $`\max_{|x-i|\le T} z_{T,x}\ge T`$, or zero if none. Here $`T_0`$ may be arbitrarily large. By (3) this is finite almost surely. But
```math
 \mathbb E X_0^2=\infty. \tag{6}
```
Indeed $`z_{j,0}\ge 2j`$ for $`j\ge T_0`$ implies $`X_0\ge z_{j,0}/2`$ by monotonicity, taking the greatest dyadic integer at most $`z_{j,0}`$. The second moments on that tail are unbounded by (4) with $`M=2j`$.

Flag as candidates all $`(i,T)`$ with the indicated witness and with $`\max_{|x-i|\le64T} z_{64T,x}<64T`$. Every nonzero $`X_i`$ is a candidate scale. For a candidate the row-1 caps to row $`20T`$ permit marking at least $`cT`$ consecutive sites within distance $`2T`$ of $`i`$ at height $`\gamma T/2`$. Mark all these eligible sites independently with probability one half. This gains at least $`c'T^3`$ in expected total energy on row 1 by variance. Propagate the requests from the baseline, exiting to $`Y`$ by row $`20T`$. No changed site or incident step exceeds distance $`30T`$ from $`i`$. The original unweighted energy in this box through row $`20T`$ is $`O(T^3)`$ with a uniform constant. In fact sum the product bound in (4) on an interval of length $`60T+O(1)`$. On each row the difference of the two sums of squares telescopes with the next row up to an endpoint error $`O(T^2)`$, with cost $`O(p_j T^2)`$ from the price. All these heights are at most $`64T`$. Hence the total weighted loss above row 1 is $`o(T^3)`$ by $`\lambda_j\to0`$ and the uniform bounds on each fixed initial row. Fix $`T_0`$ sufficiently large that the net gain over $`Y`$ is at least $`c'T^3/2`$.


Tile the line in intervals of large integer length $`L`$ with uniform starting offset. Keep candidate scales up to a fixed dyadic $`T_*`$ and require the intervals of radius $`70T`$ about their centres to be contained in their tiles. Select disjoint such intervals greedily in decreasing order of scale, breaking ties by the smaller centre. The changes do not interact, so (1) with horizon $`64T_*+1`$ bounds the expected sum of the selected $`T^3`$ in a tile by $`C L`$. This uses the normalized energy at most $`A`$ above baseline. Every interior column with $`0<X_i\le T_*`$ and distance at least $`71T_*`$ to the tile ends is within $`140T`$ of a selected centre of scale $`T\ge X_i`$. Consequently the sum of those $`X_i^2`$ is at most $`281`$ times the selected sum of cubes. Take expectations, let $`L\to\infty`$, then $`T_*\to\infty`$ to contradict (6). This proves $`w>0`$.

We now have
```math
 Q_m\sim A m^2/2,\qquad \mu_m=O(\sqrt m). \tag{7}
```
Indeed on $`[m,(1+\delta)m]`$ the arithmetic means tend to $`w`$ for any fixed $`\delta>0`$. Some subblock of length $`\lfloor\sqrt m\rfloor`$ has mean at least $`w-o(1)`$. Use the delayed start of (5) on this block, with starting row $`t`$ and top $`t+k`$. Its expected truncated square is at most $`(1+o(1))A(t+k)^2/2`$ by (1). The triangle inequality gives $`Q_t=O(t^2)`$, so $`\mu_t=O(\sqrt t)`$ by (3), and truncation lost only $`O(t^{3/2})`$. Let $`\delta\downarrow0`$ and use (4) and monotonicity.

## 4. Independent changes between cuts

Consider a block $`I=[s,t]`$ of rows with $`2\le s\le t`$. For the cut between columns $`i`$ and $`i+1`$ call it free if for every $`s<j\le t`$ the turning step crossing it has slack at least $`d`$. The slack is
```math
 \begin{cases}
 z_{j,i+1}-z_{j-1,i}+p_j &\sigma_j=+1,\\
 z_{j,i}-z_{j-1,i+1}+p_j &\sigma_j=-1 .
 \end{cases}
```
Then
```math
 \boxed{\qquad
 \left(\sum_{j\in I}\lambda_j\right)
 \mathbb P(\text{cut 0 free throughout }I)\le 4A/d^2 .
 \qquad} \tag{8}
```
Take row 1 zero, use $`z_j`$ up to but excluding $`s`$ from row 2 onward, and $`z_j+d`$ after $`t`$. In the block add either $`0`$ or $`d`$ to each site of $`z`$. Use a fair initial binary choice and independent fair increments modulo two across every free cut, using increment zero across all other cuts. This field, constant in time throughout the block, is feasible because only a free cut can lose any slack, and at most $`d`$ there. Each column has marginal probability one half for each value. Conditional on the array, each horizontal energy in a row of the block gains exactly $`d^2/4`$ per free cut in expectation. The conditional law on every fixed spatial interval can be sampled by the initial bit and the increments there. To implement by finite-window rules, take a long periodic partition with a uniform offset, sample within each piece and enforce boundary conditions by descending minima at the seams against the two children. The altered columns have fraction $`O_t(1/L)`$ for piece length $`L`$, and all heights are bounded for this fixed horizon. Equivalently put zeros in end buffers of width $`t+2`$ before projection, so all operations are internal to a piece. Let $`L\to\infty`$ in (1) with top $`t+1`$. This proves (8).

## 5. Typical late rows

Choose a uniform time $`J`$ from $`2,\ldots,m`$, independently of the sample from the fixed law. Observe the two-sided time sequences of
```math
 (\lambda_{J+r},\sigma_{J+r},p_{J+r})\qquad(r\in\mathbb Z),
```
and the horizontal increments $`B_{r,i}=z_{J+r,i+1}-z_{J+r,i}`$. Use any fixed bounded filler for missing entries. Take a subsequential joint limit as $`m\to\infty`$. The time sequences in the limit are denoted by $`(L_r,s_r,P_r)`$, and their joint value by $`\omega`$. They form a stationary process with $`P_r\ge p_*`$ finite almost surely since $`S_m=O(m)`$. The spatial law is horizontally stationary even conditionally on the sequences. By (7) and nondecreasing columns the expected increments in height over any fixed number of rows at a uniform time tend to zero. This also gives tightness of $`B_{r,i}`$ once we check it at times sampled with weights $`L_r`$.

Here are details justifying the limit, including the mean-zero property needed below. One can first compactify all increments by the two infinities. They agree at consecutive times almost surely by the preceding vanishing mean estimate, so are $`B_i`$ independent of $`r`$ in the limit. For every interval of $`k`$ consecutive time indices, (5) gives almost surely
```math
 (k-1)w\le\sum_{r\in I} L_r\le(k+1)w. \tag{9}
```
For the lower bound put $`a_r=L_r-w`$ and $`v_r=\sup_{l\ge0}\sum_{j=r-l}^{r-1}a_j`$. The upper bound gives $`0\le v_r\le w`$, and $`v_{r+1}\ge v_r+a_r`$. Both sides have the same expectation because the mean of $`L_r`$ is $`w`$. Hence equality holds simultaneously, proving the lower bound.

The increments at $`J`$ are uniformly integrable with weight $`\lambda_J`$ in the limit. To see this, fix $`C>1`$. On the event $`u_J^{\rm hi}\le Cm`$, the weighted second moment of $`B_{0,i}`$ is $`O(C+1)`$ by (2), using stationarity in $`i`$ and horizon $`m+1`$. On its complement the weighted first absolute moment is $`O(C^{-1/2})`$. Indeed (3) bounds the probability there by $`O(1/(Cm))`$, while the weighted second moment on the whole space is $`O(m)`$ by (1) with the baseline and $`W_{m+1}=O(m^2)`$. First choosing $`C`$ large and then the truncation threshold large proves the uniform integrability assertion. This argument works at any fixed translate $`r`$, with weight $`\lambda_{J+r}`$. Thus the limit almost surely has finite $`B_i`$ wherever $`L_r>0`$. More explicitly the expected value of $`L_r\min(|B_i|,M)`$ is bounded uniformly in $`M`$. Now use (9) with $`k=2`$. This also proves integrability of $`B_i`$ and
```math
 \mathbb E[B_i\mid\omega]=0 .\tag{10}
```
In fact before passage to the limit the increment at every fixed time has mean zero by horizontal stationarity, independently of the deterministic time data. Multiply by the corresponding weight and a bounded continuous function of the time sequences and pass to the limit by truncation, then use (9).


## 6. The only limiting slopes

Define, with infimum of an empty set equal to infinity,
```math
 P=\inf_{r:s_r=+1}P_r,\qquad N=\inf_{r:s_r=-1}P_r.
```
The original inequalities give $`-P\le B_i\le N`$ since fixed time shifts have vanishing effect on heights in probability. For every rational $`0<e\le d`$ the proof of (8) allows the smaller independent displacement $`e`$ and threshold $`e`$ in place of $`d`$. For every finite interval $`I=[l,h]`$ of times we therefore have
```math
 \left(\sum_{r\in I}L_r\right)
 \mathbb P\left(P_r+s_r B_i>e\ \text{for all }l<r\le h\ \middle|\ \omega\right)
 \le 4A/e^2 \quad\text{almost surely}. \tag{11}
```
Indeed the original probabilities at each fixed block start already satisfy this estimate. Multiply the estimate at a random start by any nonnegative bounded continuous function of the time sequences and pass to the limit using the open event with strict comparisons. The original slacks at translated indices differ from the prices plus signed increments by quantities going to zero in probability. This gives the conditional estimate by regularity. Work on one full-measure set for the countable collection of choices.

By (9), on increasing intervals exhausting both time directions and then sending $`e\downarrow0`$, one obtains
```math
 \inf_{r\in\mathbb Z}(P_r+s_r B_i)=0\quad\text{almost surely}.
```
Since $`B_i`$ is finite, this means $`B_i=-P`$ or $`B_i=N`$, allowing only the finite choices. By (10) and $`p_*>0`$, both $`P,N`$ are finite almost surely. More precisely
```math
 \mathbb P(B_i=-P\mid\omega)=\frac{N}{P+N},\qquad
 \mathbb P(B_i=N\mid\omega)=\frac{P}{P+N}. \tag{12}
```
For each $`0<e<\min(d,p_*)`$ rational, (9), (11) and (12) show that throughout this limiting sequence every interval of length greater than
```math
 2+\frac{4A(P+N)}{w e^2 \min(P,N)}
```
has, excluding its first time, a positive sign at price at most $`P+e`$ and a negative sign at price at most $`N+e`$. For example, in the absence of the former the event in (11) would contain all samples with $`B_i=-P`$.

Finally, if the first assertion of the note failed, for some $`\epsilon>0`$ there would be lengths $`k\to\infty`$ and averaging horizons $`m\to\infty`$ for which at least $`\epsilon/2`$ of starts miss one of the two signs at prices below $`k`$ within $`k`$ steps. The same holds for every fixed smaller length and bound eventually. Pass to the typical-time limit on a common subsequence. The event with both signs and prices strictly below that smaller bound is open. Hence in the limit there would be probability at least $`\epsilon/2`$ of missing at least one sign at all finite prices on the positive time half-line, contrary to the bounded-gap assertion. A fixed block containing both signs includes a switch. Counting such blocks gives the positive lower densities claimed in the statement.

The result permits repeated alternation, and the law in (12) is a weak limit at ordinary times. It need not describe the large entries carrying the second moments in (7). The sign restrictions concern the common phase sequence itself, so they can be combined with conclusions reached using a different comparison law on the same arrays.
