> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/LIFT.md) · source SHA-256 `5c546786be8b3910a3bb2d43d5ea8208c9fe7b5f010a6bcd563aa5bbe7a36f5b`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A finite test for many shifted rows

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

The spacing test below improves the unbounded-variation condition of [OFFSET.md](OFFSET.md). It only uses a finite number of limiting rows at once. The common lift after one random row is useful because its gain in that row is quadratic in the lifted height.

## 1. Setting

Take the minimizing polygons of [PROOF.md](PROOF.md), $`q=D^{-1/2}`$. On any desired finite window of a limiting horizontal array suppose we have approximations along a sequence of these polygons, with turns $`O(q^2)`$ there and sites
```math
 x_{j,i}=p_i+(j/2+t_{j,i})e_i+(ja+q h_{j,i}^{(D)})J e_i ,
 \quad t_{j,i}/(2aq)\to u_j,\quad h_{j,i}^{(D)}\to h_{j,i},\quad
 a=\sqrt3/2 .
```
Rows $`0,\ldots,m+1`$ suffice, $`m\ge1`$. All sites are distinct, row zero is the wall with zero deviations, and the limits are bounded in each fixed row, with $`u_j`$ constant in $`i`$. One may use the deterministic empirical limits of the offset note or the generic arrays of [ROUND.md](ROUND.md). More generally take a horizontally stationary law on this finite collection of bounded rows with the same phases. We require a generic array in its support with the stated finite-window approximations. Generic here only means that empirical averages on growing intervals converge for the continuous finite-window functions used below. This includes a stationary ergodic law under the corresponding support hypothesis. No uniform rate of convergence on growing windows is assumed.

Write
```math
 r_j=|u_j-u_{j-1}|,\qquad V_j=\sum_{s=1}^j r_s,\qquad
 z_{j,i}=h_{j,i}-V_j,\qquad w_{j,i}=z_{j,i}+2V_j .
```
The diagonal inequalities are
```math
 z_{\rm child}\ge z_{\rm parent}-b,\qquad b\in\{0,2r_j\}. \tag{1}
```
For a child $`(j,i)`$ the two parents are $`(j-1,i),(j-1,i+1)`$ in a fixed order determined by the sign of $`u_j-u_{j-1}`$, with either order at zero. In particular $`z\ge0`$, and $`w`$ is nondecreasing on all ascending edges. Define the horizontal energies $`E_j=\frac12\mathbb E(z_{j,1}-z_{j,0})^2`$.

Assume for some $`p\in[1,m+1]`$ and $`d_0>0`$ that $`z_{p,i}\ge d_0`$ throughout the support. This persists through the top by the zero-cost parent. Define
```math
 C_{j,i}=\min_{\text{paths from }(j,i)\text{ to row }m+1}
 \left(z_{\rm end}+\sum_{\rm path} b\right)\quad (1\le j\le m+1).
```
The trivial path is allowed at the top. Thus $`C\ge z`$, and $`C`$ satisfies (1).

## 2. Estimate

For $`M\ge d_0`$ set
```math
 U_M=\bigcup_{j=1}^m[2V_j,2V_j+M],\qquad
 B_s(M)=\mathbb E\min(C_{s,0},M)^2 .
```
Then global optimality requires
```math
 \boxed{\quad
 1\ \le\ 4\left(3+2|U_M|/d_0\right)
       \sum_{\substack{1\le s<p\\ E_s>0}}\frac{E_s}{B_s(M)} .
 \quad} \tag{2}
```
Here $`|U_M|`$ is union length, and each denominator used is positive since $`C\ge z\ge0`$. In particular $`p=1`$ is impossible. If $`z_{m+1,i}\ge M`$ throughout the support then
```math
 \boxed{\quad M^2\ \le\
 4\left(3+2|U_M|/d_0\right)\sum_{1\le s<p}E_s . \quad} \tag{3}
```
One may use the bound
```math
 |U_M|\le M+\sum_{j=2}^m \min(M,2r_j)\le M+2V_m . \tag{4}
```
No estimate on variation above the tested rows enters the result.

## 3. Separation on finitely many rows

Allow joint changes of $`z`$ in rows $`1,\ldots,m`$ satisfying (1), keeping the wall and top fixed. Use bounded continuous finite-window rules, independent fair bits and finite mixtures. As in the finite realization in [OFFSET.md](OFFSET.md), there cannot be a strict improvement in every expected horizontal energy.

Here are the points needed when the convergence of $`t/(2aq)`$ is arbitrarily slow. Use a long fixed interval of the generic array. To implement a mixture sample rules on independent long fixed blocks with independent bits. At block boundaries restore (1) by taking minima against the children plus costs from the top down. At most a bounded number of sites per cut change, for fixed $`m`$. Expected gains give simultaneous actual gains by the block variance bound, first choosing blocks long and then the interval much longer. For the two ends choose $`0<\eta<d_0`$ avoiding the countable list of original $`z`$ values. Above a moved interval $`[l,r]`$ use $`[l,r-1]`$ and include $`l-1,r`$ when the corresponding $`z`$ is below $`\eta`$. Thus a changed site with a fixed parent above the wall has $`z<\eta`$, and a fixed child of a changed site has $`z>\eta`$. Raise requests against lower bounds from fixed ancestors and impose upper bounds from fixed descendants by descending minima. The feasibility of the original sites ensures compatibility, and this modifies only $`O_m(1)`$ sites at each end. Interpolate a small fraction toward constants increasing strictly by row, all positive and just below $`\eta`$, to strictify all changed diagonals. This preserves the energy gains.

In each moved row use the actual tangential offsets plus $`q^2 v_i`$. Start and finish with $`v=0`$ at the two adjacent fixed sites. On each step prescribe
```math
 v_{i+1}-v_i=\gamma+\tfrac12\left[(\Delta z_i)^2-(\Delta Z_i)^2\right],
```
where $`Z`$ denotes the new values and $`\gamma>0`$ is the gain in half squared difference averaged over the intervening steps. The new normal deviations in scaled units are $`V_j+Z_i`$. Each squared horizontal distance gains $`2q^2\gamma+o(q^2)`$. Indeed the changes of the normal displacements projected onto a side frame's tangent through a turn $`O(q^2)`$ are $`O(q^3)`$, the old horizontal component is $`1+o(1)`$ and the old and new vertical components are $`q\Delta z_i+o(q)`$ and $`q\Delta Z_i+o(q)`$. All changed diagonal margins are strict at order $`q`$. The limiting hexagons forbid other interference, and the two changed first-row sites at an interior wall vertex leave an order-$`q`$ margin for its order-$`q^2`$ reflection. This gives the contradiction by the opening argument of the proof note.

Consequently there are nonnegative weights $`\lambda_1,\ldots,\lambda_m`$, not all zero, such that
```math
 \sum_j\lambda_j(E_j(Z)-E_j)\le0 \tag{5}
```
for every such rule. This is finite-dimensional separation from the open positive orthant, with equality at the original array.

## 4. The downward comparison

Put $`L=\sum_{j<p}\lambda_jE_j`$ and, on a horizontal step, write $`l\le u`$ for its two endpoint values of $`z`$ and $`d=u-l`$. We claim
```math
 Q(M)=\sum_{j=1}^m\lambda_j\mathbb E\left[d\,|[l,u]\cap[0,M]|\right]
 \ \le 2L(1+|U_M|/d_0). \tag{6}
```
Define the nonincreasing Lipschitz function
```math
 \psi(x)=|U_M\cap[x,\infty)|/|U_M| .
```
Apply the downward rule $`z\mapsto z-\epsilon T_j(z)`$ through row $`m`$, where
```math
 T_j(z)=\min(z,d_0)\psi(z+2V_j),\qquad 0<\epsilon<1/2 .
```
It is nonnegative after the change and increasing in the original value. At a parent value $`x\ge b`$ the child correction $`T_j(x-b)`$ is at most $`T_{j-1}(x)`$ since $`b\le 2r_j`$. For $`x<b`$ the parent's decreased value gives no constraint beyond nonnegativity. Leaving the top alone works since all changes are downward.

By (5), expansion gives $`\sum_j\lambda_j\mathbb E[\Delta z_j\,\Delta T_j]\ge0`$. The positive slope of $`T_j`$ is at most one and occurs only below $`d_0`$, so contributes at most $`2L`$ to this sum. On $`[d_0,M]`$ the slope is $`-d_0/|U_M|`$ almost everywhere, because the whole shifted interval belongs to $`U_M`$. Above $`M`$ it is nonpositive. Integrate the slope across each step, and allow at most $`2L`$ also for the portion of $`Q(M)`$ below $`d_0`$. This proves (6).

## 5. An independent choice at one row

Choose any $`1\le s\le m`$. Use the following rule with independent fair bits $`\xi_i`$:
```math
 Z_{j,i}=
 \begin{cases}
 0 & j<s,\\
 \xi_i\min(M,C_{j,i}) & j=s,\\
 \max(z_{j,i},\min(M,C_{j,i})) & s<j\le m+1 .
 \end{cases} \tag{7}
```
The top is unchanged. A constant array satisfies (1), as do the maximum and minimum of any two arrays satisfying (1). Therefore the formula for rows above $`s`$ works, and it supplies the required upper neighbours for the smaller requests at $`s`$. The sites below $`s`$ impose only nonnegativity on that row. All functions with bits fixed are continuous finite-window functions.

Conditional on the original array, the expected energy of the step at $`s`$ is at least the sum of the two conditional variances divided by two. Hence the new expected energy there is at least $`B_s(M)/4`$. Below and at $`s`$ the original weighted energies give the cost of discarding the old assignment. Above $`s`$ every value only increases, and values above $`M`$ do not change. For a step $`l\le u`$ the possible decrease of half squared difference is at most
```math
 d\min(d,(M-l)_+)=d\,|[l,u]\cap[0,M]|.
```
This follows by holding the larger endpoint at least at $`u`$ and allowing the smaller to move up as far as $`M`$ if it started lower.

We have $`L>0`$. If $`L=0`$, choose the first $`s`$ with $`\lambda_s>0`$. If $`s<p`$, then $`E_s=0`$ and $`B_s(M)\ge d_0^2`$ since the top is at least $`d_0`$. The upper loss is zero by (6), a contradiction. If $`s\ge p`$, lower all earlier rows by $`d_0`$ with truncation at zero. Replace $`z_{s,i}`$ by $`z_{s,i}-d_0\xi_i`$ and leave all higher rows alone. Truncation preserves (1) and the minimum possible value at $`s`$ is at least zero. The earlier rows have zero weight. The gain in $`s`$ is $`d_0^2/4`$ by independence and constant mean displacement, again impossible.

For $`s<p`$, (5)–(7) now imply
```math
 \lambda_s B_s(M)/4\le L+Q(M)\le(3+2|U_M|/d_0)L .
```
Multiply by $`E_s/B_s(M)`$ and sum over positive-energy rows below $`p`$, then divide by $`L`$. This proves (2) and hence (3).

## 6. Implications

On an infinite bounded-per-row array as in §1 put $`m_j=\inf z_{j,i}`$ over the support. If $`m_p\ge d_0>0`$ once, then throughout the sequence
```math
 m_{j+1}^2=O(1+m_{j+1}+V_j)\qquad(j\ge p),
```
by using $`M=m_{j+1}`$ in (3). Thus $`m_{j+1}=O(1+\sqrt{V_j})`$. In particular a subsequence with $`m_{j+1}\to\infty`$ and $`V_j=o(m_{j+1}^2)`$ suffices for a contradiction. Any eventual inequality $`V_j\le C m_j`$ with fixed $`C`$ and $`m_j\to\infty`$ is covered. The union estimate can be stronger still when some jumps of phase are very large.

This also gives a proof of the bounded-variation conclusion on the longer arcs of the rounding note without using infinite separating weights. On each generic component chosen there, $`p,d_0`$ and a bound for the first $`p-1`$ heights are uniform, and $`V_j\le V`$. Fix $`M`$ so large that
```math
 M^2>8(3+2(M+2V)/d_0)\sum_{s<p}\sup E_s,
```
where any uniform upper bounds for the indicated expectations may be used. Choose a component with some fixed row having positive probability of a height $`z> M+2V`$. Almost surely, high sites in that row occur arbitrarily far in both directions. Their expanding descendant intervals eventually cover the entire set of top descendants of any fixed lower position, since each interval expands to the left at unit speed. On all these descendants the height $`z`$ exceeds $`M`$. Consequently $`B_s(M)\to M^2`$ as the top goes to infinity, by bounded convergence, for each $`s<p`$. This contradicts (2). This last argument uses only the finite test after the high-row component has been found.

The hypotheses do not follow merely from convergence to the triangular lattice at each fixed depth. They require control on the scale $`q`$, and the estimate may be inconclusive when the residual heights stay small along entire ascending paths.
