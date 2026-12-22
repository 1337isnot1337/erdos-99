> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/PHASE.md) · source SHA-256 `c44a1e7addb6ec82562be3aedc8200ce2d7b47d627ee3791dd5a507dca4a910d`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Position-dependent sums on directed edges

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Here the cost of a directed edge can depend on its starting point modulo a triangular lattice. This extends the position-independent test in [ANGULAR.md](ANGULAR.md). All statements in this note are local. A global proof would have to control the cost of varying the lattice frame around a curved boundary.

## What the rhombi require

Let $`a=\sqrt3/2`$, $`R`$ be rotation by $`\pi/3`$, $`J`$ rotation by $`\pi/2`$, $`e=(1,0)`$ and $`\Lambda=\mathbb Z e+\mathbb Z Re`$. Let $`F(z,v)`$ be continuous for $`z\in\mathbb R^2`$ and $`|v|=1`$, periodic in $`z`$ by $`\Lambda`$, with $`F(z+v,-v)=-F(z,v)`$. On oriented polygons write $`\oint F`$ for the sum over their edges in traversal order. Assume

* $`\oint F=0`$ on every unit equilateral triangle in any position or orientation.
* $`\oint F\le C(|Q|-a)`$ on every counterclockwise unit rhombus $`Q`$ whose angles lie between $`60^\circ`$ and $`120^\circ`$, with $`C>0`$.

Here and below unit means that every side has length one. These conditions follow for any antisymmetric edge estimate bounding the sum on each admissible counterclockwise triangle by $`C(|T|-a/2)`$. For the first, a triangular patch with fixed orientation has both senses of triangle within it. In the periodic setting take one triangle of each type to make a rhombus. The integral of its boundary sum over all translates is zero by opposite sides, while the individual triangle sums are nonpositive. Continuity then gives equality everywhere. For the second, split the rhombus on its shorter diagonal. The two resulting triangles are admissible.

Write $`\langle F(v)\rangle`$ for the mean over translates of the initial point. The following limits the additional contribution available from position.

**Theorem.** For every $`z`$,
```math
 F(z,e)-\langle F(e)\rangle\le\frac{8C}{15\sqrt3}.
 \tag{1}
```
When $`F`$ depends on $`z`$ only through the vertical coordinate, the stronger bound $`(\pi/3-a)C`$ holds.

In particular, phase dependence of mean zero alone still has a ceiling below the benchmark $`(1/2-0.082)a`$. One cannot use (1) as a bound on the full value when the mean is nonzero.

### First reduction

Divide by $`C`$. Smooth by convolution on the position torus and take a limit at the end. This preserves the inequalities. Write $`H_u(z)=F(z,u)-\langle F(u)\rangle`$ for the six lattice unit vectors. Since they are periods, triangle equality gives
```math
 H_u(z)=G(z)\cdot u,\qquad G\text{ periodic with zero mean}.
```
Indeed $`H_{Re}=H_e+H_{R^2e}`$ and reversal gives the other three values. In particular two independent directions determine $`G`$.

In fact $`\operatorname{div}G=0`$. For $`u,v`$ two adjacent lattice directions rotate them both through $`t`$ to $`u_t,v_t`$. The equilateral rhombus identity reads
```math
 F(z+u_t,v_t)-F(z,v_t)=F(z+v_t,u_t)-F(z,u_t).
```
Use periodicity to subtract $`u,v`$ from the respective shifts. Divide by $`t`$ and take $`t\to0`$. Smoothness in position and continuity in direction give
```math
 (Ju\cdot\nabla)(G\cdot v)=(Jv\cdot\nabla)(G\cdot u).
```
The difference of the two sides equals $`\det(u,v)\operatorname{div}G`$. There is therefore a smooth periodic real function $`f`$ with $`G=-J\nabla f`$. For instance the form $`JG\cdot dz`$ is closed and its periods vanish by the mean-zero condition.

For $`n=Ju`$, $`w=su+\sqrt{1-s^2}\,n`$, $`|s|\le1/2`$, the rhombus based on $`u,w`$ gives
```math
 H_u(z)-H_u(z+w)\le w\cdot n-a.
 \tag{2}
```
Its other two sides cancel by periodicity. Write $`\Phi(z)=|z|^2/2+f(z)`$ and $`P_n=\partial_n\Phi=z\cdot n+H_u(z)`$. Thus $`P_n(z+w)-P_n(z)\ge a`$. Pass to the one-sided limits at $`s=\pm1/2`$, subtracting the lattice shifts $`\pm u/2+a n`$. This gives
```math
 (\partial_n\pm\sqrt3\,\partial_u)P_n\ge0 .
```
For $`n`$ and its rotations by $`60^\circ`$ and $`120^\circ`$ these include
```math
 \Phi_{nn}\ge0,\qquad 3\Phi_{uu}-\Phi_{nn}\ge0.       \tag{3}
```
For the latter, apply the two tilted inequalities to the rotated pairs and expand, or note that the vectors $`n\pm\sqrt3\,u`$ point along the other two normal lines. It follows that (2) also holds for $`w=su+t n`$ with $`|s|\le1/2`$, $`t\ge\sqrt{1-s^2}`$ by monotonicity of $`P_n`$ along $`n`$.

For dependence on the vertical coordinate $`y`$ alone, divergence zero and the zero mean give $`G=(g(y),0)`$ with $`g`$ of period $`a`$. Take $`u=Re`$ and $`w=(-\sqrt{1-t^2},t)`$ for $`0\le t\le a`$. Equation (2) becomes
```math
 g(y)-g(y+t)\le t-\sqrt3(1-\sqrt{1-t^2}).
```
Averaging over $`t`$ gives $`g(y)\le\pi/3-a`$.

### A finite grid for (1)

Fix $`N=15`$, $`\lambda=\sqrt3 N`$ and write
```math
 B(i,j)=(\sqrt3\,i/2,j-i/2),\qquad
 V(i,j)=\lambda^2 f(B(i,j)/\lambda).
```
By translating $`f`$ take the target point to be zero. The periods in the grid include $`(2N,N)`$ and $`(N,2N)`$, hence also $`(3N,0)`$. We use the following inequalities at every grid translate and after applying the rotation $`(i,j)\mapsto(i-j,i)`$ zero, one or two times to all offsets.
```math
 \begin{aligned}
 V(0,0)+V(0,1)-V(1,1)-V(-1,0)&\le 1/2,\\
 V(0,1)+V(i,j)-V(0,0)-V(i,j+1)&\le j-i/2-3N/2,
 \end{aligned}                                      \tag{4}
```
where $`-N<i<N`$ and $`j=\lceil i/2+\sqrt{3N^2-3i^2/4}\rceil`$ in the second inequality. Indeed for $`\Phi`$ the first difference with the opposite sign is the integral of $`(3\Phi_{uu}-\Phi_{nn})/4`$ on the parameter square spanned by $`B(1,1)`$ and $`B(1,0)`$ in scaled coordinates, hence nonnegative. The pure quadratic contributes $`1/2`$ to that opposite difference. For the second inequality integrate (2) along the edge from $`0`$ to $`B(0,1)/\lambda`$, using $`w=B(i,j)/\lambda`$ and the extended range of (2). The rotated versions have the same proofs.

The integer weights in [phase-weights.txt](../../../../research/archives/boundary-2026-12-18/phase-weights.txt) combine 302 rows of (4) to give
```math
 V(0,1)-V(0,0)\le 15/2 .
```
Each record gives the number of rotations, row index (zero for the first, otherwise $`i+N`$), two coordinates of the translate and a positive numerator over $`1008855`$. Run
~~~
python3 -I [phase_check.py](phase_check.py)
~~~
The checker forms the sum including all coefficients and costs in integers. Finally $`\partial_y\Phi`$ is nondecreasing on the vertical interval, so
```math
 H_e(0)\le (V(0,1)-V(0,0)+1/2)/\lambda\le 8/(15\sqrt3).
```
This proves (1).

## Why a nonconstant term is possible

For a nonzero dual lattice frequency $`k`$ (so $`k\cdot\Lambda\subseteq\mathbb Z`$) write $`u=(\cos\theta,\sin\theta)`$. For $`\theta\notin(\pi/3)\mathbb Z`$ set
```math
 F_k(z,u)=\frac{3\cot(3\theta)}{2\pi i}
 \left(\exp(2\pi i k\cdot(z+u))-\exp(2\pi i k\cdot z)\right).
```
At an exceptional direction there is a smooth continuation with value
$`(k\cdot Ju)\exp(2\pi i k\cdot z)`$. This is antisymmetric on edges. It telescopes exactly around any unit equilateral triangle since all its directions have the same multiplier. It has zero mean and a nonzero real value at $`(0,e)`$ when $`k`$ has nonzero vertical component. The real part satisfies a rhombus bound with some finite constant by smoothness, compactness and equality at the extreme angles. This construction explains why averaging the phase away before estimating a row can lose information.

Numerical experiments with these modes and finite polygons are exploratory. No coefficient sufficient for Erdős 99 was obtained.
