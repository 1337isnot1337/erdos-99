> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/POLY.md) · source SHA-256 `6e2f5f131b58dccef2a784532b269dfac0f2b39a977acea8fb69619f22e993cf`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A superlinear range for the variation of the phases

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

The purpose of the numerical exponents below is to give a strict range, without optimizing its endpoint. All decimals in the exponents denote exact rational numbers.

**Claim.** The arc exclusion in [STOP.md](STOP.md) still holds if the growth hypothesis on the common phases is replaced by
```math
 S_m=\sum_{j\le m}p_j=O(m^{1+\alpha}),\qquad
 p_j=2|u_j-u_{j-1}|,\qquad \alpha=0.003 .\tag{1}
```
All other hypotheses of that theorem, including the uniform convergence and the bounded scaled normal displacements in each fixed row, are retained. The arguments of [ARC.md](ARC.md), [CYCLIC.md](CYCLIC.md), [SPARSE.md](SPARSE.md), [SWITCH.md](SWITCH.md) and [WINDOW.md](WINDOW.md) will be used in the particular places indicated below.

The proof first treats the case of a positive minimum of the residuals. In the other case we give a quantitative version of the argument with a fixed amount of additional height. In that calculation it suffices to bound the cumulative weights along a subsequence. This avoids needing a positive limiting arithmetic mean of the weights.

## 1. A positive minimum

The arguments of §2 of the arc note through the first-row height condition are unchanged. If $`\liminf p_j=0`$ we have a uniform positive minimum at a fixed level and obtain the law with the comparison in §1 of the window note. The lower bound for the energies here is $`E_j\ge Aj`$ with fixed $`A>0`$. In the column convention of that note write $`z_{j,i}\ge0`$ for the residual, nondecreasing with $`j`$, and use
```math
 z_{j,i+\sigma_j}\ge z_{j-1,i}-p_j,\qquad \sigma_j\in\{-1,1\}.
```
Here $`E_j=\mathbb E|\Delta z_j|^2/2`$, $`Q_j=\mathbb E z_{j,0}^2`$. The product estimate of that note gives
```math
 Q_j+S_j\sqrt{Q_j}\ge A j(j+1)/2,\qquad Q_j\gtrsim j^{1.994}. \tag{2}
```

Use every finite separating horizon as in the sparse note. Its normalization and individual weight bound (3) of the window note do not use the growth assumption. The localized test (1) in the sparse note holds with $`H=1+M+S_m`$ and $`W_m`$ the sum of later weights below $`m`$. Indeed the cutoff proof (5) of the window note before using $`H=O(m)`$ gives exactly that estimate. Hence the cap test on **every** array in the support, in an interval of length $`O(m)`$, gives
```math
 N M^2\lesssim m^{2.006}\qquad(1\ll M\le m),\tag{3}
```
if $`N`$ is the number of caps to row $`m`$ at least $`M`$ from the distinguished earlier row $`s`$. Use a separating horizon at least $`m`$. The normalized $`s`$ may depend on the horizon but is in a fixed finite list, and the cap arguments work simultaneously for all of them.

We show that all but $`o(m)`$ prices through $`m`$ are at most $`m^{-0.05}`$. Otherwise there are infinitely many $`m`$ with at least $`m^{0.97}`$ prices in $`[m^{-0.05},m^{0.005}]`$ since at most $`O(m^{0.998})=o(m)`$ exceed the upper threshold. Reflect if necessary to choose at least half of these with positive sign. Take the two earlier levels
```math
 j=\lfloor m^{0.91}\rfloor,\qquad j'=\lfloor m^{0.81}\rfloor .
```
For either $`l=j,j'`$ the maximum of $`z_l`$ on the support is at most $`10l m^{0.005}`$ for all large such $`m`$. Otherwise if the larger value occurs at $`x`$, all starts from $`x+2l`$ to $`x+3l`$ have caps at least $`l`$. Indeed a path costing less than $`l`$ uses at most $`l m^{0.05}`$ of the chosen turns, and at most $`l`$ steps occur before or at level $`l`$. Thus more than $`4l`$ chosen steps remain unused above level $`l`$. The path reaches some $`y\in[x+l,x+4l]`$ at that level. From $`x`$ copy its suffix adding $`y-x`$ positive turns at cost at most $`4l m^{0.005}`$. Its endpoint has height at least $`l`$. This contradicts (3), since $`l^3\gg m^{2.006}`$ with a strictly larger power.

It follows from (2) and the maximum bound that at either of these levels
```math
 \Pr(z_{l,0}\ge l m^{-0.005})\gtrsim m^{-0.016}. \tag{4}
```
The portion below this threshold has second moment at most $`l^2 m^{-0.01}`$, negligible in (2).

If fewer than $`m^{0.88}`$ steps through $`j`$ have $`p_t\le m^{-0.06}`$, use one high entry of (4) at $`x`$ in row $`j`$. On any path of cost less than $`m^{0.81}`$ the horizontal displacement through $`j`$ is at most $`m^{0.88}+m^{0.87}`$. For $`x+2m^{0.89}\le i\le x+3m^{0.89}`$ we may copy the suffix from $`x`$ by adding at most $`4m^{0.89}`$ further chosen positive turns. They are available as above and cost at most $`4m^{0.895}`$, negligible compared with $`j m^{-0.005}`$. Thus all these caps are at least $`m^{0.81}`$, contradicting (3).

In the other case, after row $`j'`$ there are at least $`m^{0.88}/3`$ turns of one sign with price at most $`m^{-0.06}`$. By (4) and stationarity some sample has two high entries of row $`j'`$ at separation $`4j'\le L\le j'm^{0.025}`$, by counting on an interval of that length. All starts between them at distance at least $`j'`$ from each end have cap at least $`m^{0.78}`$. Indeed one can adjust the suffix displacement from one of the high entries by the needed amount up to $`L`$ for added cost at most $`m^{0.775}`$. There are enough turns of the indicated price and sign to ensure at least $`L`$ taken or at least $`L`$ skipped, so one of the two entries works. The resulting terminal height exceeds $`m^{0.78}`$. This too contradicts (3). This proves the assertion on the prices.

Take two entries of height at least $`T`$ at separation $`L\ge4j`$ in row $`j`$. For large $`j`$ we must have
```math
 L>T^{1.05}. \tag{5}
```
Indeed, otherwise use the same two-entry argument with $`m=\lceil20L\rceil`$ and $`M=\min(T,m)/4`$. More than $`2L`$ of the steps after $`j`$ have the same sign and price at most $`m^{-0.05}`$. The extra cost $`L m^{-0.05}=O(T^{0.9975})`$ is $`o(T)`$. Thus at least $`L/2`$ starts have caps at least $`M`$, contrary to (3), since $`1+2/1.05>2.006`$.

For any stationary law on the support we now have
```math
 \Pr(z_{j,0}\ge T)\lesssim j T^{-1.05}\quad(T\ge j^{0.99}),
 \qquad \mathbb E z_{j,0}=O(j^{0.99}).
```
Use (5) on an interval of length $`\lfloor T^{1.05}/2\rfloor`$ and integrate. If $`B_j^*`$ is the maximum residual in row $`j`$, integration for the original law gives
```math
 j^{1.994}\lesssim Q_j\le j^{1.98}+O(j(B_j^*)^{0.95}),
 \qquad B_j^*\gtrsim j^{0.994/0.95}.
```
The exponent on the right exceeds $`1.04`$. Apply §3 of the sparse note with $`M=t^{1.04}`$. This exceeds $`S_{t+1}`$ for large $`t`$, and row $`\lfloor t/2\rfloor`$ has a site of height at least $`2M`$. The boundary columns of the test have heights below $`M`$ by (5). The localized estimate with $`H=O(M)`$ thus gives
```math
 \lambda_t\lesssim M^{-1}+W_{t+1}/t^2 .
```
First $`W_{t+1}=O(t)`$ yields $`\lambda_t=O(1/t)`$ and then $`\lambda_t=O(t^{-1.04})`$. For any stationary law on the support the total expected absolute horizontal variation through $`l`$ is $`O(l^{1.003})`$, by the preceding first moment bound and the parent maximum estimate in §4 of the sparse note. Dyadic summation gives its uniform bound (7) after weighting. The final comparison there now applies unchanged. In particular the many arbitrarily cheap turns needed for it follow from the assertion on prices above. This contradiction proves $`\liminf p_j>0`$ in our arc problem.


## 2. A fixed supply of height and a bound on the first moment

We now assume $`p_j\ge p_*>0`$ eventually, and (1). Consider the same failure of early and late targets for arbitrarily large horizons as in §4 of the arc note or §2 of the stopping note. The first $`B`$ prices are set to zero in the test, with $`B`$ fixed. Use a fixed spare height $`\delta>0`$ in the top comparison and a fixed common early target $`F`$. The conclusions below concern **the failure of these particular tests**. They do not assume that failure of a test with only one sign of the phase jumps is necessary for global optimality.

Normalize the sum of the early weights to one as in §4 of the arc note, and take the common limiting law and weights of §1 of the switch note. This part uses neither the growth assumption there nor the signs. There is a fixed $`s<B`$ with $`\lambda_s\ge1/B`$. The later $`\lambda_j`$ are uniformly bounded. With expectation in this law, $`E_j\ge A j`$ and, at every horizon $`m>B`$, for proposals satisfying the test prices with top $`z_m+\delta`$,
```math
 \sum_{0\le j<m}\lambda_j E_j(Z)\le F+A\sum_{B\le j<m} j\lambda_j .\tag{6}
```
In particular relative to zero before $`B`$ and $`z_j+\delta`$ from $`B`$ onward the total extra expected weighted energy is at most $`F`$. The inequality for every shorter horizon follows by retaining the baseline above it. The weights in rows $`j\ge B`$ have cumulative sum $`L_m=\sum_{B\le j\le m}\lambda_j`$.

Let $`D_j=|\Delta z_{j,0}|`$ and $`l_j,u_j^*`$ the smaller and larger endpoints. The expansion rule and early cap test in §2 of the switch note, with $`H=M+S_m`$, give
```math
 \begin{split}
 \sum_{B\le j<m}\lambda_j\mathbb E
      [D_j |[l_j,u_j^*]\cap[0,M]|]&\lesssim M+m^{1.003},\\
 \Pr(C_{s,0}^{(m)}\ge M)&\lesssim (M+m^{1.003})/M^2 .
 \end{split}\tag{7}
```
Here caps use the test prices, the original terminal residual and no added $`\delta`$. The single early row can be row zero.

We use two forms of the comparison of high sites to caps. **First**, for $`j\ge B`$ and $`T`$ large put $`m=\lceil 20(j+T)\rceil`$. At least $`m/4`$ steps after row $`j`$ have the same sign and price at most $`C m^\alpha`$, with fixed $`C`$ by (1). At a high entry $`z_{j,x}\ge T`$, a cap at least $`\gamma T/m^\alpha`$ occurs a deterministic distance in that direction from $`x`$, when $`T/m^\alpha`$ is sufficiently large. Indeed choose a start shifted by about $`2\eta T/m^\alpha`$, with $`\eta>0`$ small depending on $`C`$. A path of cost below $`\gamma T/m^\alpha`$ has displacement through row $`j`$ at most a fixed constant plus $`\gamma T/(p_*m^\alpha)`$. Choose $`\gamma`$ sufficiently small. As in §1 we can copy the suffix with at most $`4\eta T/m^\alpha`$ extra turns of the indicated sign for cost below $`T/2`$, and obtain a terminal height at least $`\gamma T/m^\alpha`$. Using stationarity for the shift, or the trivial estimate when $`T/m^\alpha`$ is bounded, gives
```math
 \Pr(z_{j,0}\ge T)\lesssim (j+T)^{1.009}/T^2 .\tag{8}
```
In particular if $`Q_j=O(j^2)`$ then $`\mathbb E z_{j,0}=O(j^{0.505})`$. Integrate below $`j`$ and use Cauchy–Schwarz above it. Thus (2) with the sharper $`S_j\mathbb E z_{j,0}`$ in place of $`S_j\sqrt{Q_j}`$ gives $`Q_j\gtrsim j^2`$ in all cases, by separating off $`Q_j>j^2`$. Choosing independent marks of value $`z_j`$ with probability one half on row $`j`$, setting earlier rows zero and returning to the baseline above, is feasible. Variance gives
```math
 \lambda_j Q_j/4\le F+A j L_j,\qquad
 \lambda_j\lesssim (1+j L_j)/j^2 \quad (j\ge B). \tag{9}
```

**Second**, put
```math
 R(T)=\lfloor c_0 T^{1-\alpha}\rfloor,\qquad m(T)=\lceil20T\rceil
```
for $`c_0>0`$ sufficiently small. A site $`z_{R(T),x}\ge T`$ gives caps at least $`\gamma_0 T`$ to row $`m(T)`$ on at least $`R(T)`$ consecutive sites within $`3R(T)+1`$ of $`x`$ in row $`s`$. Use shifts from $`2R(T)`$ to $`3R(T)`$ toward the chosen cheap sign in the suffix. Take $`\gamma_0`$ small enough that a path of cost below $`\gamma_0 T`$ uses fewer than half the selected steps. This time its displacement before reaching row $`R(T)`$ is bounded by the row number alone. The extra turns cost at most $`4R(T) C m(T)^\alpha<T/2`$. This proves the comparison, and by counting the resulting caps and using (7),
```math
 \Pr\!\left(\max_{|x|\le 10R(T)} z_{R(T),x}\ge T\right)
       \lesssim T^{-1+\alpha}.\tag{10}
```

## 3. A subsequence of large weight

We prove
```math
 L_m\ge m^{0.99}\quad\text{for arbitrarily large }m. \tag{11}
```
Otherwise $`\lambda_j=O(j^{-0.01})`$ by (9). Let $`X_i`$ be the largest dyadic $`T\ge T_0`$ such that the witness in (10) occurs about $`i`$ instead of zero, or zero if none. Each $`X_i`$ is finite almost surely by (10). However,
```math
 \mathbb E X_0^2=\infty . \tag{12}
```
In fact put $`\gamma=1/(1-\alpha)`$. For $`z_{j,0}\ge C' j^\gamma`$ with sufficiently large $`C'`$, the largest dyadic $`T\le z_{j,0}`$ has $`R(T)\ge j`$. Thus $`X_0\ge z_{j,0}/2`$ for large $`j`$ by column monotonicity. By (8) the second moment truncated at $`C' j^\gamma`$ is $`O(j^{1.009\gamma}\log j)=o(j^2)`$. Use $`Q_j\gtrsim j^2`$.

For a candidate $`(i,T)`$ require the witness, and the bounds
```math
 \max_{|x-i|\le 20R(T)} z_{R(T),x}<4T,\qquad
 \max_{|x-i|\le 40T}z_{m(T),x}\le C''T^\gamma. \tag{13}
```
Here $`C''`$ is a sufficiently large fixed constant. Every nonzero $`X_i`$ qualifies. For the first bound take the excluded dyadic $`4T`$ in the definition of $`X_i`$. For the second take an excluded dyadic scale at which $`R`$ first exceeds $`21T`$. This scale is at most a constant times $`T^\gamma`$.

The second comparison of §2 permits marking an interval of $`R=R(T)`$ sites near the witness at height $`\gamma_0T/2`$ independently with probability one half on row $`s`$. Propagate these marks by maxima against the baseline. The expected weighted gain at $`s`$ is at least $`c R T^2`$ by variance. We estimate the costs for the proposal of just this candidate. All changes stop by row $`m(T)`$.
* Through row $`R`$ the affected steps lie within $`20R`$ of $`i`$. The total unweighted original energy there is $`O(R T^2)`$. Use the product inequality in the fixed spatial interval and telescope. The terminal sum of squares is $`O(R T^2)`$, endpoint errors are $`O(T^2)`$ per row, and the price cost is $`O(R T S_R)`$, with $`S_R=O(T)`$ by $`1.003(1-\alpha)<1`$. All entries in the box obey (13) by monotonicity. It follows that the weighted loss is $`o(R T^2)`$, since the weights vanish and every fixed number of early rows has uniformly bounded heights.
* From $`R`$ through $`m(T)`$ the affected steps lie within $`40T`$. The same estimate with the other bound in (13) gives total unweighted original energy $`O(T^{1+2\gamma}+T^{2+\alpha+\gamma})=O(T^{1+2\gamma})`$. The weights are $`O(T^{-0.01(1-\alpha)})`$. This again costs $`o(R T^2)`$, since
```math
 1+2\gamma-0.01(1-\alpha)<3-\alpha .
```

For clarity, for a spatial interval the telescoping estimate used here follows by writing the half squared difference of the children as half the sum of their squares less their product. The product is at least the parent square less $`p_j`$ times the straight child. Including or deleting one endpoint on a row changes a sum by at most the squared height bound. The sum of positive losses is at most the sum of the old energies on the affected steps.

Select candidates on randomly offset long tiles in descending order of $`T`$, restricting first to $`T\le T_*`$ as in §3 of the switch note. Impose disjointness only of the intervals of radius $`20R(T)`$ about the selected centres, keeping all boxes of radius $`40T`$ inside the tiles. The expected gains at the common early row still add. The later boxes may overlap. For the simultaneous proposal take the pointwise maximum of the raised values, which is feasible. Any step losing energy belongs to a box where a value is raised, so its loss is covered at least once by the preceding bounds. Thus for all large $`T_0`$ the total expected gain conditional on a selection is at least $`c'\sum R(T)T^2`$ per tile. The proposal uses only a bounded window for fixed tile and cutoff sizes. The candidate conditions are finite comparisons, allowed by the projection argument of §1 of the switch note. Use (6) at a common horizon larger than $`m(T_*)`$ to bound the expected sum by a constant times tile length. Every $`i`$ with $`0<X_i\le T_*`$ away from the tile ends by $`50T_*`$ is within $`40R(T)`$ of a selected candidate with $`T\ge X_i`$. This bounds the expected truncated second moment uniformly, first sending tile length to infinity. It contradicts (12), proving (11).



## 4. Counting changes of sign

For a block $`I=[r,t]`$ of successive late rows write $`K_I=\sum_{j\in I}\lambda_j`$. A cut at zero is free in this block if on every turning step between columns 0 and 1 on levels $`r<j\le t`$ the slack is at least $`e=\min(\delta,p_*/2)`$, where the slack is the child height minus the parent height plus $`p_j`$. Then
```math
 K_I\Pr(\text{free})\le 4F/e^2. \tag{14}
```
This is the fair binary test of §4 of the switch note. In the block vary the entire column by $`0`$ or $`e`$ with independent increments modulo two at the free cuts, constant across every other cut. Take the original residual up to the block starting at $`B`$, zero earlier, and the original residual plus $`\delta`$ above the block. The increase at a free cut is $`e^2/4`$ in conditional mean at each row, so (6) gives (14), with the spatial buffer limit of that test.

Use the arbitrarily large $`m`$ of (11). Put
```math
 k=m^{0.015},\quad M=m^{0.55},\qquad b_{j,i}=\min(z_{j,i},M).
```
Start late enough that all prices are at least $`p_*`$. Divide the rows through $`m`$ into runs of the same sign. Greedily take disjoint successive blocks in each run with $`k\le K_I\le k+C`$ using the uniform upper bound for the weights. Discard a remainder of weight less than $`k`$ at the end of each run.

Call an event exceptional for $`I`$ if the cut is free, or either of the two entries at time $`m`$ is at least $`M`$. The probability is $`O(1/k)`$ by (14) and (8), since $`1.009-1.1<-0.015`$. Otherwise on some internal step in $`I`$ the signed difference at the parent time satisfies
```math
 \sigma_I(b_{j-1,1}-b_{j-1,0})\le -p_*/2
```
by column monotonicity, where $`\sigma_I`$ is the sign on the block. For all $`l\in I`$, on this same event,
```math
 \sigma_I(b_{l,1}-b_{l,0})\le -p_*/2
     +(b_{t,0}-b_{r,0})+(b_{t,1}-b_{r,1}).
```
The mean left hand side on the full space is zero. Sum the resulting expectations with weights $`\lambda_l`$ over all retained blocks of total weight $`L'`$. The positive temporal errors sum to at most $`2(k+C)M`$. The exceptional contributions are bounded by Cauchy–Schwarz, since by (7) with horizon $`m+1`$,
```math
 \sum_{j=B}^m\lambda_j\mathbb E (b_{j,1}-b_{j,0})^2
 \lesssim M+(m+1)^{1.003}.
```
Thus
```math
 (p_*/2)(1-O(1/k))L'\le 2(k+C)M+O\big(\sqrt{m^{1.003}L_m/k}\big)=o(L_m),
```
using $`1.003-0.015<0.99`$. The discarded weight is therefore at least $`L_m/2`$. There are at least $`c m^{0.975}`$ runs, and thus at least $`c' m^{0.975}`$ strict local minima and as many strict local maxima of the phase sequence among the late rows through $`m-2`$.

In particular, in the monotone case the hypothesized failure of simultaneous target tests along unbounded horizons is impossible. This proves exactly the input of §2 of the stopping note. Its remaining proof at fixed horizons applies without (1), ruling out that case. With both signs present, use the two early jumps and the choices of $`B,F,\delta`$ in §§3–4 of the arc note. The comparisons above apply by failure of that construction at every horizon. We may therefore use the count of extrema on one subsequence, independently of the arcs on which later empirical laws are taken.

## 5. Changes on short and long intervals

Through this section $`m`$ belongs to the subsequence just obtained. In the original arc, leaving fixed buffers, every interval of $`L+1`$ successive sites, with
```math
 L=\lceil m^{-0.93}/q\rceil,
```
has at least a fraction $`c_1m^{-0.228}`$ of sites with
```math
 z_{m,i}\ge m^{0.87}/4. \tag{15}
```
This holds for each sufficiently large fixed $`m`$ and all sufficiently large diameters, with $`c_1>0`$ independent of $`m`$.

Use the phases of §3 of the cyclic note, with $`b`$ less than one quarter of the late lower bound on the jump magnitudes, choosing only the late minima and maxima. In that section (5) now saves $`c_0m^{0.975}`$ by the count above. Both inequalities in (6) there hold with the last term $`-c_0(j+1)`$ replaced by $`-b`$ because each selected extremum shortens the appropriate jumps and the translation alone gives $`b`$. Let
```math
 R_0=c_0m^{0.975}/3,\quad \eta=c_2m^{-0.025},\quad
 J_0=\lceil C_2 m^{0.095}\rceil ,
```
with $`0<c_2<c_0/10`$ and $`C_2`$ sufficiently large. Split the interval as equally as possible into $`J_0`$ pieces. Suppose (15) fails along a sequence at this fixed $`m`$. On every piece, in a limiting law, the expectation
```math
 \mu=\mathbb E\min(z_{m,0},K m^{1.003})
 \le m^{0.87}/4+2K m^{1.003}J_0c_1m^{-0.228}\le m^{0.87}
```
if $`K`$ is fixed large enough for (1) and $`c_1`$ sufficiently small. Shifts by fixed numbers of indices have no effect on these estimates.

Use $`H_j=(z_j-(S_m-S_j))_+`$ as in §3 there. Its children dominate both parents. The additional horizontal requirement from the phase slopes is bounded by $`C_3 m^{0.93}`$. With $`\epsilon=m^{-0.055}`$ the bound (9) there on the sum of deficits through row $`m-1`$ relative to $`Aj+C_3m^{0.93}+1`$ is now
```math
 O(m^{1.945}+m^{1.93}+m+m^{1.003+0.87+0.055})
     =o(m^{1.95})<R_0^2/3.
```
Indeed the truncated energy sum there is at most $`2K m^{1.003}\mu`$ and the comparison costs its product with $`\epsilon^{-1}`$. The same pulse of height $`R_0`$ on a random row supplies all deficits, using the spatial realization in that section.

There is a change needed at the ends. Replace $`(j+1)\eta`$ in the heights by $`(j+1)\eta(x)`$, $`x=i/L`$, where
```math
 \eta(x)=\min\{\eta,\ b/(8m)+K_m\min(x,1-x)\}.
```
The constant $`K_m`$ can be arbitrarily large at fixed $`m`$. The top cost is still at most $`m\eta`$, and the two ends now use at most $`b/8+o(1)`$ in place of the possibly large $`m\eta`$. On every piece the corrected phases can satisfy
```math
 |q w_{j,i}/(2a)|<\eta(x)/8. \tag{16}
```
In fact (3) of the cyclic note gives a bound $`O(m\,m^{-0.93}/J_0)<\eta/16`$ by choice of $`C_2`$. On the first and last piece the corrections also vanish at the ends of the row and have bounded increments in $`w`$ for fixed $`m`$. Their absolute value in (16) is therefore at most $`C_m\min(x,1-x)+o(1)`$. Here $`C_m`$ may be fixed independently of $`K_m`$, since heights are bounded for that depth by the original height bounds plus the pulse, phase variation and $`m\eta`$, and the required energies are fixed independently of $`K_m`$. Choose $`K_m>16C_m`$ and then take $`q`$ sufficiently small. The extra differences of the height term are $`o(1)`$ uniformly and $`\min_x\eta(x)>0`$ for this fixed $`m`$. This verifies all diagonal margins, including the stepped ends and the top. The same horizontal corrections, strict transfer and contraction as there prove (15).

Now set $`n=20m`$ and use §§3 and 5 of the arc note with their fixed early jumps. For each early row $`s<B`$, the first comparison of §2 at $`j=m`$, $`T=m^{0.87}/4`$ works with this $`n`$ as well. There are at least $`n/4`$ turns of one sign at price at most $`C n^\alpha`$ after $`m`$. Thus a site satisfying (15) gives, at a deterministic shift, an auxiliary cap at least
```math
 M'=c_3 m^{0.867}
```
for $`c_3>0`$ sufficiently small. In a finite array the comparison has $`o(1)`$ errors at this fixed depth, absorbed by reducing $`c_3`$. In every long interval of length between $`2(L+1)`$ and $`4(L+1)`$ there is room for the shifted short interval including any fixed buffers for this depth. A fraction at least $`c_4 m^{-0.228}`$ of sites have this cap.

Use independent marks up to the smaller of $`M'`$ and the nonnegative cap as in the arc note. Use probability $`m^{-1.2}`$ for each early rule. The early energy on each long interval in expectation is at least a fixed positive multiple of
```math
 m^{2(0.867)-0.228-1.2}=m^{0.306},
```
which exceeds $`F+3`$ for large $`m`$. The expansion rule with probability one half pays for all losses on every late step because $`H=S_n+M'=O(m^{1.003})`$ and $`B m^{-1.2}=o(1/H)`$. Use the remaining probability for the single-row rules. The positive margins, finite realization on short blocks and choice of the final small shift $`\zeta`$ work as in §5 of the arc note. The early corrections on the long intervals are $`O_{B,F,T_0}(m^{-0.93})`$, with the implicit constant also depending on the fixed length of the chosen patch in units of $`1/q`$. The later corrections are $`o(1)`$ at this fixed $`m`$. Thus the arc can be changed strictly, the desired contradiction.

The general problem does not supply the existence and uniform estimates for these rows. This proof also still uses (1) on a single arc.
