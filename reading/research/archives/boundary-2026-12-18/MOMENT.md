> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/MOMENT.md) · source SHA-256 `202b361a26823c6df615120627c941ff1e45c19730a04f7386313375ffd15b1b`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A moment test at an extreme outgoing direction

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Work on the typical event of [FAN.md](FAN.md), [COLUMNS.md](COLUMNS.md) and [EXIT.md](EXIT.md). In particular the lattice at infinity $`\mathcal L`$ has no horizontal unit vector. Use the highest full horizontal unit row as wall, with origin translated if necessary. Use a loading as in the fan note, with a finite positive total wall reaction and a uniform bound on flux across straight lines. There is no bounded strip assumption on its support.

## 1. Results

Let $`s`$ be the largest slope with positive fan coefficient, $`d`$ the corresponding unit direction, and use $`X=x-sy`$. Write $`F_p`$ for the reaction at a wall site, $`h_p=F_{p,y}`$ and $`M=\sum_p h_p`$. Suppose
```math
 \sum_{p\text{ on wall}}(p_x)_+ h_p<\infty. \tag{1}
```
A column in direction $`d`$ from the exit theorem is called persistent if its limiting vertical force is positive. There is at least one such column. The following dichotomy holds.

* Every persistent column has $`X\to-\infty`$.
* Every persistent column has $`X`$ converging to an intercept of $`\mathcal L`$. The sites on it approach an actual ray of the lattice with the correct labels. On every such column with edges $`e`$ in increasing height, write $`s_e`$ for their slopes and $`y_e`$ for the heights of their lower endpoints. Omitting a finite initial portion,
```math
 \sum_e |s_e-s|+\sum_e y_e |s_{e+1}-s_e|<\infty. \tag{2}
```
In particular $`s_e-s=o(1/y_e)`$. On each fixed bounded range of $`X`$, at heights tending to infinity the sites and $`\mathcal L`$ match uniformly in both directions.

There is a reflected statement for the least slope with positive coefficient. Consequently if the outgoing fan is a **single** direction and
```math
 \sum_p |p_x| h_p<\infty,\tag{3}
```
then only the convergence alternative is possible, with (2) for all persistent columns. This applies to infinitely supported loads and gives a rate on changes of direction which does not follow merely from the finite variation in the exit note. For a single direction we also obtain a constraint on the limiting distribution of the forces in §5.

## 2. Tilted half-line moments

On a horizontal level $`y>0`$ let $`\mu_y`$ put mass $`\lambda_e\Delta y_e`$ at the value of $`X`$ of each upward crossing of the level, using $`\Delta y_e>0`$ for the difference in heights on this edge. Start at $`\mu_0=\sum_p h_p\delta_{p_x}`$. We can omit the countably many levels containing vertices. Every measure has total mass $`M`$ by the line identity of the fan note. For generic $`b`$ missing the sites in its projected coordinate let
```math
 K_b(y)=\sum_{p_x>b}(F_{p,x}-s F_{p,y})+
 \sum_{\substack{e\text{ crossing }X=b\\\text{at height below }y}}
 \lambda_e|\Delta X_e|.
```
Here the first sum is on the wall, and horizontal edges count also in the second sum. Applying the same identity with normal proportional to $`(1,-s)`$ shows
```math
 K_b(y)=-\sum_{\substack{e\text{ crossing }X=b\\\text{at height at least }y}}
 \lambda_e|\Delta X_e|\ \le0. \tag{4}
```
The limiting fan contributes zero because of the extremal choice of $`s`$. In particular $`K_b`$ increases to zero as $`y`$ tends to infinity and is bounded in absolute value by $`C_s\sum_{p_x>b}h_p`$, using the angle bound at the wall.

For each generic $`b`$ define
```math
 \Phi_b(y)=\int (X-b)_+\,d\mu_y(X).
```
Then for all the stated levels
```math
 \boxed{\quad
 \Phi_b(y)=\Phi_b(0)+\int_0^y K_b(v)\,dv,\qquad
 \sum_{e\text{ crossing }X=b} y_{e,b}\lambda_e|\Delta X_e|
 \le\Phi_b(0),\quad} \tag{5}
```
with $`y_{e,b}`$ the height of that crossing. For the first assertion truncate the integrand at $`R-b`$ with generic $`R>b`$. The resulting integral is $`\int_b^R\mu_y((r,\infty))\,dr`$. Its difference from the value at zero is $`\int_0^y (K_b-K_R)(v)\,dv`$. To verify the identity, the finite sum of $`\lambda_e\Delta X_e`$ on a level between $`b`$ and $`R`$ equals $`K_b-K_R`$ by equilibrium in that finite parallelogram projected onto $`(1,-s)`$. This sum is also the derivative of the truncated integral. Continuity of the integral at the vertices follows from vertical balance. To justify the constant part outside the parallelogram in this computation, subtract the constant $`R-b`$ times $`M`$ and use the moving cut formula (1) of §2 of the exit note for the mass to one side. More explicitly, on any fixed finite range of heights there are only finitely many sites meeting the two sides and their unit neighbourhoods. Differences of the mass on the side $`X>R`$ are given exactly by vertical force across that side, using the distant vertical endpoints of §2 of the exit note with forces tending to zero. The interior and exterior terms then match continuously across each side crossing. This also justifies the derivative formula without a moment assumption on the left tail.

Take $`R\to\infty`$ using monotone convergence on the left, (1) at the wall and the uniform bound on $`K_R`$. Thus the first moment in (5) is finite and nonincreasing. Integrating the nonnegative tail in (4) proves the second assertion by Tonelli. In particular the limiting first moments exist. Since all the functions of $`b`$ are $`M`$-Lipschitz, convergence of the first moments extends to every $`b`$.


## 3. Possible limits in the transverse coordinate

The measures $`\mu_y`$ converge vaguely on the line as $`y\to\infty`$. Indeed on smooth compactly supported tests integrate the second derivative of the test against $`\Phi_b(y)`$ in $`b`$. This gives exactly the integral of the test against $`\mu_y`$. Local boundedness of the first moments gives convergence, and the total mass bound suffices to extend it to continuous compactly supported tests. Denote the limit by $`\mu_\infty`$. It is supported on the discrete set
```math
 \mathcal B=\{q_x-s q_y:q\in\mathcal L\},
```
with spacing $`a/d_y`$ where $`a=\sqrt3/2`$. To see this, for any bounded interval $`I`$ integrate the straight-cut bound in the $`X`$ coordinate over its enlargement by $`2(1+|s|)`$. This proves
```math
 \sum_{e\text{ meeting }X\in I}\lambda_e|\Delta X_e|^2<\infty .\tag{6}
```
Every edge meeting the indicated interval has its entire $`X`$ range in the enlargement. Hence at large heights edges with $`|\Delta X_e|`$ bounded below contribute vanishing mass on that interval. By [PHASESTRIP.md](PHASESTRIP.md) there are arbitrarily high levels where all sites within a fixed enlargement are arbitrarily close to $`\mathcal L`$, using levels well inside a good slab. At those levels crossings with $`|\Delta X_e|`$ small are close in $`X`$ to $`\mathcal B`$. This proves the support assertion by taking limits first on such levels, then in the tolerance on $`|\Delta X_e|`$.

On a persistent column the continuous piecewise linear function $`X(y)`$ is bounded above by the estimate on $`\Phi_0`$ since its mass at every sufficiently high generic level is bounded below. Any finite cluster value of $`X(y)`$ must be in $`\mathcal B`$ by vague convergence and the same lower bound. Nongeneric levels can be approximated by generic ones. A continuous function on a half-line with this property and bounded above either tends to minus infinity or has a limit in $`\mathcal B`$, by intermediate values. All the columns of the exit theorem in this direction stay at bounded distance from one another by the corridor property of the column note. Thus the alternative is common to every persistent column.

Suppose a persistent column has a finite limit. The times $`t=d\cdot p`$ on it are $`n+\gamma+o(1)`$ in the notation of the column note. The label $`\gamma`$ must be the correct residue on the very column of $`\mathcal L`$ just identified, by the good slabs used above, which contain vertices of the persistent column. The intercept and time together imply convergence of the actual sites to these lattice sites. The positions of all sites and lattice points match uniformly at large heights in every fixed bounded range of $`X`$. Indeed consider any putative failing sequence and recenter at a nearby site on this column, subtracting its lattice label. It stays at bounded distance from the test sequence. All side errors and angles on fixed windows there tend to zero by the strip estimates of [RAYS.md](RAYS.md). A local limit is a triangulation by equilateral triangles with the specified orientation containing a vertex at zero. Its sites are exactly the translated lattice. This can be seen by taking subsequences of the finitely many triangles on each fixed window and propagating across edges, as in §3 of [BEAM.md](BEAM.md). This contradicts failure in either matching direction.

## 4. Weighted changes of slope

In the convergence alternative fix a persistent column, with limiting intercept $`b_0`$. Choose two generic cuts $`b_-<b_0<b_+`$ on either side at distances strictly less than one lattice spacing in $`\mathcal B`$. At sufficiently large heights all edges incident to sites of the column, except the two axial neighbours, cross one of these lines. Indeed the actual positions approach the labelled column and any other contact has a direction approaching one of the four nonaxial lattice directions. There are precisely the two axial contacts on the persistent column at these heights. The magnitudes of the transverse steps of other contacts are bounded below by half the lattice spacing. Thus (5) gives finiteness of the sum of height times weight over all nonaxial incident contacts of this tail.

At consecutive axial contacts, the difference in their vector forces oriented upwards is bounded by the sum of the nonaxial weights at the common site, by equilibrium. Their vertical components have a common positive lower bound eventually and the slopes are bounded. The difference of the ratios defining their slopes is consequently bounded by a constant times the same sum. This proves the second series in (2). Since the slopes tend to $`s`$,
```math
 y_e|s_e-s|\le\sum_{j\ge e} y_j |s_{j+1}-s_j|\to0.
```
The number of preceding edges through height $`y`$ is $`O(1+y)`$ since vertical increments tend to $`d_y>0`$. Summing the unweighted tail bound proves the first series. In particular all the transverse steps are absolutely summable.

## 5. A single outgoing direction

For a single direction with (3), the reflected inequality gives a lower bound on the intercept of each persistent column too. Hence every such column converges. Now $`\mu_\infty`$ has total mass $`M`$ and is exactly the sum of the limiting masses of the persistent columns at their limiting intercepts. Indeed each such mass occurs there by vague convergence, or one can take finitely many simultaneously before shrinking the neighbourhoods of their limits. These masses already sum to $`M`$ by the exit theorem. The first moments are uniformly integrable by applying (5) at large positive $`b`$ and its reflection at large negative $`b`$. Thus
```math
 \sum_j m_j (b_j-b)_+\le \sum_{p\text{ on wall}} h_p(p_x-b)_+ ,
 \qquad
 \sum_j m_j b_j=\sum_{p\text{ on wall}} h_p p_x .
```
Here $`m_j`$ and $`b_j`$ are the limiting mass and intercept of each persistent column. For the equality of means, the right and left first moments about the same cut have identical derivatives by (4) and its reflection, since the full resultant is parallel to $`d`$. Their difference is constant. In particular the final mass distribution is below the wall distribution in convex order. The loss for each positive-part function at a generic $`b`$ is exactly the series in (5), by integration of (4).

These conclusions require the moment hypotheses as indicated. Finite total load allows infinite first moments. Even when (2) holds, convergence to a lattice point sequence is weaker than eventual coincidence with it.


## 6. A local cost at the limiting intercepts

Keep the hypotheses of §5. Put $`D(b)=\Phi_b(0)-\lim_{y\to\infty}\Phi_b(y)`$. On an interval $`[i,i+1]`$ of consecutive wall abscissas $`\Phi_b(0)`$ is affine in $`b`$. Subtract from $`D`$ the linear interpolation of its two endpoint values. By the formula for $`\mu_\infty`$ the difference at $`b=i+x`$, $`0\le x\le1`$, is
```math
 \sum_{j:\ i<b_j<i+1} m_j\big(\min(x,t_j)-x t_j\big),\qquad t_j=b_j-i.
```
The subtracted interpolation is nonnegative. Integrate in $`x`$ and then sum in $`i`$. Integrating the series in (5) in the projected coordinate of each edge gives
```math
 \sum_e \lambda_e |\Delta X_e|^2\,\frac{y_{e,0}+y_{e,1}}2
 \ \ge\ \frac12\sum_j m_j\,\{b_j\}(1-\{b_j\}). \tag{7}
```
On the left the two heights are those of the endpoints. On the right braces mean fractional part in the coordinates of the integer wall, with contribution zero for an integer. The statement does not require second moments. If $`\sum_p p_x^2 h_p<\infty`$, twice the left side equals $`\sum_p p_x^2 h_p-\sum_j m_j b_j^2`$ by integrating the two positive-part tests from zero in both directions. The second moment of the limit is finite by these same tests.
