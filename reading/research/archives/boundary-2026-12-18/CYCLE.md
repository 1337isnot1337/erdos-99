> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/CYCLE.md) · source SHA-256 `75295512fb2705e9e5f817e4e0f66292ae0742336f54b07fb22bbe4f85d60c84`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Following an entire upper row around the polygon

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

We can dispense with the phase bounds of [SWEEP.md](SWEEP.md) and [RAMPS.md](RAMPS.md) on a cycle. A large accumulated shift in one direction does not prevent a simultaneous change of the wall and all intervening sites. The main estimate bounds the minimum height of the top row in terms of its local oscillations. There is also a version detecting a rapid drop of its tangential shift.

## 1. Oscillation bound

Use a sequence of globally minimizing polygons with strict filling as in [PROOF.md](PROOF.md). Put $`a=\sqrt3/2`$, $`e_i=p_{i+1}-p_i`$, $`n_i=Je_i`$, and $`\delta_i`$ the turn from $`e_{i-1}`$ to $`e_i`$. Fix $`b\ge1`$. Suppose all $`k`$ cyclic indices have distinct sites
```math
 x_{j,i}=p_i+(j/2+t_{j,i})e_i+(ja+d_{j,i})n_i,
 \qquad 0\le j\le b,
```
where row zero is the wall, $`t_{0,i}=d_{0,i}=0`$, and $`\max_{j,i}(|t_{j,i}|+|d_{j,i}|)=o(1)`$. There need be no rows above this array. Set $`t_i=t_{b,i}`$, $`d_i=d_{b,i}`$,
```math
 G=\min_i d_i,\qquad \kappa=\max_i\delta_i,\qquad
 \rho=\min_i\delta_i,\qquad L=\max_i |d_{i+1}-d_i|.
```
On any subsequence with $`G>0`$ and $`\kappa=o(G)`$ one has
```math
 \boxed{\quad G^2\le \sum_{j=0}^{b-1} C_j+C_{b-1}+o_b(G^2),\qquad
 C_j=\left(\tfrac12 L^2-(b-j)a\rho\right)_+.\quad} \tag{1}
```
In particular $`G\le (\sqrt{(b+1)/2}+o_b(1))L`$. A fixed local mean can replace the maximum squared difference in (1). Precisely for each fixed integer $`R\ge1`$ one may instead put
```math
 L_R^2=\max_i\frac1R\sum_{s=i}^{i+R-1}(d_{s+1}-d_s)^2 .
```
The little-oh may depend on $`R`$. The same proof permits $`R`$ varying if $`RG=o(1)`$ and $`R\le k`$.

For example take $`q=D^{-1/2}`$ and $`\kappa=O(q^2)`$. With $`d_{b,i}=q h_{b,i}`$, any $`\liminf \min_i h_{b,i}>0`$ requires some local variation at scale $`q`$. In a family with all fixed rows and
```math
 \limsup\max_i |h_{b,i+1}-h_{b,i}| \le C\sqrt b
```
for one constant $`C`$, the limiting upper bound for the minimum of $`h_{b,i}`$ is at most $`C\sqrt{b(b+1)/2}`$. Thus $`b^{3/2}`$ uniform growth, even when due purely to tangential phase increments of order $`\sqrt b`$, is impossible in this family. The limits in diameter are taken for fixed row first.

## 2. A periodic arrangement

We will need the following elementary pattern. Let $`0\le w_0\le\cdots\le w_{b-1}`$ and
```math
 \sum_{j=0}^{b-1} w_j+w_{b-1}<1 .
```
For every sufficiently large $`k`$ there are cyclic binary arrays $`I_{j,i}`$ such that $`I_{j+1,i}\ge\max(I_{j,i},I_{j,i+1})`$ for $`0\le j<b-1`$, and uniformly in every cyclic interval $`A`$ of consecutive steps
```math
 \sum_{i\in A}\tfrac12(I_{j,i+1}-I_{j,i})^2
 \ge w_j |A|-O_{b,w}(1).\tag{2}
```
Choose a fixed large period $`P`$ and numbers $`m_s=\lceil P(w_s-w_{s-1})\rceil`$ with $`w_{-1}=0`$. They satisfy $`\sum_{s=0}^{b-1}(b-s+1)m_s\le P`$ by summation. Allocate $`m_s`$ disjoint blocks of length $`b-s+1`$ to row $`s`$, over all $`s`$ in one period. In such a block mark no ones in rows $`j<s`$. At $`j\ge s`$ mark a run of $`j-s+1`$ ones ending just before the last position of that block. Fill all other entries by zeros. Thus each active run is separated from the next, and its children in the next row of the array are marked. Use as many whole periods as fit in $`k`$ and a tail of zeros. Each complete period costs exactly $`\sum_{s\le j}m_s`$ in half squared differences, counting the edge into its first position. At most three partial periods and a tail cost a bounded error on each interval. This proves (2). It is the construction from [LAYERS.md](LAYERS.md) with row zero included and arbitrary increasing requested energies.

For a nonnegative constant $`H`$ and $`w_j`$ as above there are also cyclic corrections $`v_{j,i}=O_{b,w}(H^2)`$ for which
```math
 v_{j,i+1}-v_{j,i}+\tfrac12 H^2(I_{j,i+1}-I_{j,i})^2
 \ge w_j H^2 \tag{3}
```
provided the periodic densities are strictly larger than $`w_j`$. To ensure this, first increase all $`w_j`$ a little in the construction. For a given $`j`$ the cyclic list of required increments on the right after subtraction of the square term has nonpositive sum for large $`k`$ by (2), and sum at most $`O_{b,w}(H^2)`$ over every interval. Take $`v_{j,i}`$ to be the maximum sum on a directed interval ending just before $`i`$, allowing an empty interval and arbitrarily many turns around the cycle. This is finite and has the stated size, since removing a whole turn never decreases a sum. Appending the next step gives (3).

## 3. Using the height of a fixed row

Suppose (1) fails by a fixed positive multiple of $`G^2`$, with $`L_R`$ used for $`L`$. Pass to a subsequence on which
```math
 c_j=\lim C_j/G^2,\qquad \sum c_j+c_{b-1}<1.
```
Here $`L_R^2=O_b(G^2+\rho)`$ since the last $`C_j`$ is bounded by $`G^2`$. In fact
```math
 \rho=O_b(L_R^2),\qquad L_R^2=O_b(G^2) .
```
To see the second statement when $`b\ge2`$, the spacing of the top row gives, with $`E_i=\tfrac12(d_{i+1}-d_i)^2`$,
```math
 t_{i+1}-t_i\ge (ba-o_b(1))\delta_{i+1}-(1+o_b(1))E_i.\tag{4}
```
Indeed in the frame of edge $`i`$ the two components are $`1+\Delta t_i-ba\delta_{i+1}+o_b(\delta_{i+1})`$ and $`\Delta d_i+O_b(\delta_{i+1})`$. Take a positive square root of one minus the squared normal step. The mixed and squared turn errors are $`o_b(\delta_{i+1})`$. Summing (4) around the cycle yields $`L_R^2/2\ge(ba-o_b(1))\rho`$, which proves the bounds for $`b\ge2`$. For $`b=1`$ the assumptions $`G>0`$ and $`\kappa=o(G)`$ already contradict the first-row identity (1) in [PROOF.md](PROOF.md). In fact that identity requires an unused slot, hence also some common chosen blocker of both ends of a side. That site is within $`1+\kappa`$ of both endpoints, so its height above the side is at most $`a+O(\kappa)`$ by using the farther endpoint. The preliminary claims about $`L_R`$ and $`\rho`$ therefore only need to be used for $`b\ge2`$.

For $`b\ge2`$ take a forward moving average of $`E`$ of length $`R`$, denoted $`\bar E_i`$. Put
```math
 S_i=\frac1R\sum_{r=0}^{R-1}\sum_{s=i}^{i+r-1}E_s,\qquad
 F_i=t_i-(1+\epsilon_D) S_i ,
```
where $`\epsilon_D=o(1)`$ is a nonnegative uniform bound on the coefficient error of $`E_i`$ in (4). Then $`S_{i+1}-S_i=\bar E_i-E_i`$ and $`0\le S_i\le R L_R^2/2=o(G)`$. Thus
```math
 |F_i-t_i|=o(G),\qquad F_{i+1}-F_i\ge(ba-o_b(1))\delta_{i+1}-(1+o_b(1))L_R^2/2 . \tag{5}
```
In particular all negative steps are $`O_b(G^2)`$. There is no corresponding bound needed on positive steps.

Choose $`\eta>0`$ and nondecreasing demands $`w_j`$ as in §2 with $`w_j(1-2\eta)^2>c_j`$ for all $`j`$. Put $`H=(1-2\eta)G`$. Move all sites in rows zero through $`b-1`$ by replacing their offsets with
```math
 t'_{j,i}=F_i+v_{j,i},\qquad
 d'_{j,i}=\eta G(j+1)/b+H I_{j,i}.\tag{6}
```
Here $`v,I`$ come from (2)–(3). The original row $`b`$ stays fixed.

The squared same-row step minus one, divided by two, is bounded below by
```math
 \Delta F_i+\Delta v_{j,i}-ja\delta_{i+1}
 +\tfrac12 H^2(\Delta I_{j,i})^2-o_b(\delta_{i+1}).
```
This uses the expansion preceding (4), now discarding the nonnegative horizontal square after subtracting the unit step. By (3) and (5) this is at least
```math
 w_j H^2+(a(b-j)-o_b(1))\rho-(1+o_b(1))L_R^2/2>0 .
```
The last inequality uses the strictly positive margin at scale $`G^2`$ and $`\rho+L_R^2=O_b(G^2)`$.

For each moved child over its same-index parent the tangential difference is $`O_b(G^2)`$ and its height increment in excess of $`a`$ is at least $`\eta G/b`$. Above the other parent at index $`i+1`$, the tangential projection is $`-1/2-\Delta F_i+O_b(\kappa+G^2)`$ and the height gap is at least $`a+\eta G/b-O_b(\kappa)`$. By (5) both diagonals are strict. For row $`b`$ as child the same estimates have additional errors $`o(G)`$ from $`|t_i-F_i|`$, with height gap at least $`a+\eta G-O_b(\kappa)`$. These checks use $`\kappa=o(G)`$.

All moved interiors are inside $`K`$ by their fixed positive depths. The wall heights are at least $`\eta G/b`$ and the tangential shifts are $`o(1)`$, so they also lie strictly inside by the two side boundary description in §3 of the ramps note. All potential limiting unit neighbours of moved interior positions are listed, by the hexagon argument of §4 of the sweep note. At the wall the upper arc is excluded for any other point by the two listed first positions. Thus all distances involving a moved site are strictly larger than one, and all remaining distances are strict by hypothesis. A small contraction wins at the original cardinality, which is impossible.

## 4. Detecting a rapid descent

Here is a version using just the shift, which need not be close to monotone. Suppose as before $`G>0`$ and $`\kappa=o(G)`$. Fix constants $`\theta,\beta>0`$ satisfying
```math
 2\theta<1,\qquad (b+1)\beta<(1-2\theta)^2 .
```
For all sufficiently large sizes, there is a directed interval of steps $`[i,l)`$ of length between one and $`k`$ such that
```math
 t_i-t_l+\left((b-1)a+\theta\right)\sum_{s=i}^{l-1}\delta_{s+1}
 \ >\ \beta G^2(l-i)+2a\theta G.\tag{7}
```
Here for length $`k`$ the last term on the right must be omitted. Indices are lifted to integers for the formula. Thus when $`\kappa\ll G^2/b`$, the height assumption imposes a drop of order $`G`$ beyond the cost proportional to length. The constants in this interpretation depend on the chosen parameters.

Indeed otherwise find a cyclic $`F`$ with
```math
 |F_i-t_i|\le a\theta G,\qquad
 \Delta F_i\ge ((b-1)a+\theta)\delta_{i+1}-\beta G^2 .
```
Take the supremum of $`t_j-a\theta G`$ plus the sum of the required increments from $`j`$ to $`i`$, over $`j\le i`$. A whole turn has nonpositive sum, and the upper bound is (7) with the weak reverse sign. Now use (6) with $`H=(1-2\theta)G`$, baseline $`\theta G(j+1)/b`$ and constant demands $`w`$ strictly between $`\beta/(1-2\theta)^2`$ and $`1/(b+1)`$. The additional $`\theta\delta`$ absorbs horizontal turn errors. In the top diagonals the largest possible first-order cost is $`(1/2)a\theta G`$ in half squared distance, whereas the height gain gives $`a\theta G`$. All other estimates are unchanged, yielding a contradiction.

One can replace the extra $`\theta`$ in the turn coefficient by any fixed positive constant, independent of the allowance for the tangential errors.
