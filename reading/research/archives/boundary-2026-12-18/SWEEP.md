> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/SWEEP.md) · source SHA-256 `49a250de7465684eb82cd2bbfa47cd90dcba3fe7dc2b889e7982313656a56fb9`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Moving the wall between opposite tangential shifts

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This test uses a curved arc of order $`\sqrt D`$ and changes a finite number of rows including the wall. It allows zero residual heights on individual sites. It uses the total height at the top relative to its **net** sideways displacement.

## 1. A necessary bound

Let $`P`$ be a strictly filled minimizing polygon as in [PROOF.md](PROOF.md). Write $`q=D^{-1/2}`$, $`a=\sqrt3/2`$, $`e_i=p_{i+1}-p_i`$, $`n_i=Je_i`$. Fix an integer $`m\ge1`$ and constants $`T,C>0`$. Suppose on arcs with $`L\sim T/q`$ steps and fixed index buffers of $`3m+20`$ there are distinct sites
```math
 x_{j,i}=p_i+(j/2+2a q u^{(D)}_{j,i})e_i+(ja+q h^{(D)}_{j,i})n_i,
 \qquad 0\le j\le m+1. \tag{1}
```
Row zero is the wall, with both errors zero. Assume turns at most $`Cq^2`$ there, $`u^{(D)}_{j,i}=u_j+o(1)`$ uniformly for finite constants $`u_j`$, and $`q h^{(D)}_{j,i}=o(1)`$ uniformly. No uniform upper bound on $`h^{(D)}`$ is required. Suppose the scaled height at the top is bounded below by $`F-o(1)`$ throughout. Put
```math
 K=\tfrac12(F-|u_{m+1}|)_+ .
```
Then global optimality requires
```math
 \boxed{ K^2\le (m+2)(amC+4a K/T) . } \tag{2}
```
In particular if the top changes sideways by a great deal and comes back, this can obstruct optimality even if some ancestral paths have zero residual height. More precisely, let
```math
 P_j=\sum_{s=1}^j(u_s-u_{s-1})_+,\qquad
 N_j=\sum_{s=1}^j(u_{s-1}-u_s)_+,\qquad V_j=P_j+N_j .
```
We always have $`h^{(D)}_{j,i}\ge V_j-o(1)`$ away from the ends by $`O(m)`$ steps. Taking $`F=V_{m+1}`$ yields $`K=\min(P_{m+1},N_{m+1})`$.

For this lower bound, the two parent-child separations give
```math
 h^{(D)}_{j,i}\ge h^{(D)}_{j-1,i}-(u_j-u_{j-1})-o(1),\qquad
 h^{(D)}_{j,i}\ge h^{(D)}_{j-1,i+1}+(u_j-u_{j-1})-o(1).
 \tag{3}
```
Indeed use the positive square root for the vertical gap as a function of the horizontal one, at the two horizontal projections $`\pm1/2`$. Changing the frame by one step costs $`O_m(q^2)`$ before division by $`q`$ since all unscaled coordinates are bounded. Thus (3) holds also for diverging scaled heights. Iterate either parent as needed from the zero wall.

## 2. Endpoint profiles

Assume (2) fails. Increase $`F`$ to $`V_{m+1}`$ if necessary, using (3) on the arc. Thus $`F=V_{m+1}+E`$ for $`E\ge0`$. Increasing $`K`$ cannot restore (2) once violated, since the positive root is the largest allowed value. Write
```math
 P_*=P_{m+1},\quad N_*=N_{m+1},\quad A=\min(P_*,N_*),
 \quad K=A+E/2 .
```
Take $`\delta>0`$ arbitrarily close to $`E/2`$ (strictly positive even for $`E=0`$), and let $`\lambda_+=A/P_*`$ and $`\lambda_-=A/N_*`$, with zero for $`0/0`$. For $`0\le j\le m`$ use the phases
```math
 l_j=u_j+\lambda_+(P_*-P_j)+\delta,\qquad
 r_j=u_j-\lambda_-(N_*-N_j)-\delta .
```
At the left each tangential displacement increases by a strictly positive scaled amount. At the right it decreases. For phases $`f=(f_j)_{j=0}^m`$ let $`W_j(f)=\sum_{s=1}^j|f_s-f_{s-1}|`$ with $`W_0(f)=0`$, measured relative to the moving wall.

Positive steps of $`u`$ have been reduced in $`l`$, negative ones in $`r`$. Hence
```math
 \begin{aligned}
 W_j(l)-l_j&=V_j-u_j-A-\delta,\\
 W_j(r)+r_j&=V_j+u_j-A-\delta,\\
 W_m(f)+|u_{m+1}-f_m|&\le V_{m+1}-A+\delta\quad(f=l,r).
 \end{aligned} \tag{4}
```
For the last inequality first set $`\delta=0`$ and extend the filtered profiles to the top where they both end at $`u_{m+1}`$. Reintroducing $`\delta`$ changes only the last absolute difference. Finally $`0<l_j-r_j\le 2(A+\delta)`$.

Use linear interpolation $`f_j(x)=(1-x)l_j+x r_j`$, $`0\le x\le1`$. All increments $`f_j-f_{j-1}`$ have the original weak sign. Thus $`W_j(f(x))`$ is affine, and the last inequality of (4) holds throughout by convexity. Choose $`H>0`$ and $`\eta>0`$ such that
```math
 H+(m+1)\eta<\min(A+\delta,A+E-\delta),\qquad
 \frac{H^2}{m+2}>amC+\frac{4a(A+\delta)}{T}. \tag{5}
```
This is possible by strict failure of (2), taking $`\delta`$ sufficiently close to $`E/2`$.

## 3. A pattern in a finite arc

Number the steps so the moved indices in row $`j`$ are $`0\le i\le L-j`$, $`0\le j\le m`$. Round $`L`$ to an integer with $`qL\to T`$ and use the supplied buffers. Keep the rest of the packing fixed. Put $`B=m+2`$ and use the $`B`$-periodic indicator
```math
 I_{j,i}=1\quad\Longleftrightarrow\quad i\bmod B\in\{-j,-j+1,\ldots,0\}\bmod B .
```
Each child in the moved array has indicator at least those of both of its parents. Each row has exactly two changes of indicator in a period. Choose periodic bounded real offsets $`v_{j,i}`$ by
```math
 v_{j,0}=0,\qquad
 v_{j,i+1}-v_{j,i}=\frac{H^2}{B}-\frac{H^2}2(I_{j,i+1}-I_{j,i})^2 .
```
The right side sums to zero. In (1) for moved sites replace the tangential error $`2a q u^{(D)}_{j,i}`$ and the normal error $`q h^{(D)}_{j,i}`$ respectively by
```math
 2a q f_j(i/L)+q^2 v_{j,i},\qquad
 q\,[W_j(f(i/L))+(j+1)\eta+H I_{j,i}] . \tag{6}
```
The wall is included, so its normal displacement into the polygon is at least $`q\eta`$.

Two adjacent moved sites in the same row have squared separation minus one, divided by $`2q^2`$, equal to
```math
 \frac{H^2}{B}-ja\frac{\delta_{i+1}}{q^2}
   +\frac{2a(r_j-l_j)}{qL}+o(1)
```
where $`\delta_{i+1}`$ is the actual turn. Indeed in the side frame the horizontal step is $`1+\Delta t-ja\delta_{i+1}+O_m(q^3)`$ for the new tangential error $`t`$, the vertical step is $`qH\Delta I+O_m(q^2)`$, and $`\Delta t=O_m(q^2)`$. The error constants may depend on the fixed profiles and $`T`$. Thus the squared separation is strictly greater than one by (5). The step from an unchanged site at the left or to one at the right has an increased horizontal gap of order $`q`$ by the endpoint phase signs. Unbounded old scaled heights cost only $`O_m(q^2)`$ in this horizontal component.

For diagonals within the moved array, the two parents of each moved child in rows $`1,\ldots,m`$ are moved. The scaled normal step exceeds the absolute scaled phase step by at least $`\eta-o(1)`$ by the variation increments and indicator inheritance. The $`o(1)`$ includes the change of interpolation parameter between adjacent columns. This strictly clears both diagonals by the expansion giving (3). At the fixed top row the last inequality in (4) and the first in (5) give strictness with uniform margin in scaled units.

## 4. Joining to the unchanged sites

For $`0\le j<m`$ at the left end, a moved parent $`(j,0)`$ has the fixed upper-left child $`(j+1,-1)`$. The expression $`h-u`$ of that child must exceed $`h-u`$ of the parent in the scaled units of (3). The old child has value at least $`V_{j+1}-u_{j+1}-o(1)\ge V_j-u_j-o(1)`$. The new parent has value at most $`V_j-u_j-A-\delta+H+(m+1)\eta+o(1)`$ by (4). This leaves a fixed positive gap by (5). At the right end, a moved parent $`(j,L-j)`$ has the fixed upper-right child $`(j+1,L-j)`$. The corresponding comparison uses $`h+u`$. The old child is at least $`V_j+u_j-o(1)`$, and the new parent at most $`V_j+u_j-A-\delta+H+(m+1)\eta+o(1)`$. This accounts for all diagonals along the two ends. The stepped right endpoint ensures that no moved child has a fixed parent.

There is no interference from unlisted sites. In each fixed local window about a moved site the old and new arrays approach the same triangular positions. At a site off the wall its six lattice neighbours are accounted for, including the top and the fixed sides when needed. An additional site of limiting distance one would be within $`2\sin(\pi/12)<1`$ of one of those neighbours. At the wall the possible interior contacts on the unit arc are already excluded by the two first-row positions there. Other wall vertices cannot approach except the two adjacent ones. These local arguments apply uniformly by subsequences, since bounded physical distances between boundary projections imply bounded index differences.

All newly placed sites are in the polygon. For the wall sites, a failing support inequality would require initial slack $`O(q)`$ at the old site. Such a normal approaches the outward normal of the local frame uniformly by the disk limit. The displacement has a strictly inward term at least $`q\eta`$ and a tangential term $`O(q)`$. This proves strict inclusion. For the other rows use fixed positive depth in the local limit. All lower distances involving the newly placed wall sites are now strict. The remaining wall contacts are paths. Open them at their ends inside the hull and contract as in the proof note. This contradicts global optimality, proving (2).
