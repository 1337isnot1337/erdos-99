> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/EXIT.md) · source SHA-256 `c0caf9eb3608196312afe1358f52dcd7242babcf6a01aaf55bbff107a905fe61`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Positive limiting force on individual columns

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

The main assertion concerns a single force system of finite total reaction. Its wall support can be infinite. We use the notation of [FAN.md](FAN.md) and the paths just proved in [COLUMNS.md](COLUMNS.md).

## 1. Result

Work on the typical event of those notes, with no horizontal unit direction for $`\mathcal L`$. Use the highest full horizontal unit row as wall. Consider any equilibrium, nonnegative on the contacts off this wall, with the finite total and uniform straight line bound of the fan note. The three upward directions $`d_i`$ are indexed by increasing slope $`s_i=d_{i,x}/d_{i,y}`$. Write
```math
 A_i=a_i d_{i,y}
```
for the limiting vertical forces from that note. Assume some reaction is nonzero.

**Theorem.** For each direction $`d_i`$ there are countably many Delaunay columns in the sense of the column note, counting two eventually coincident tails only once. On each, with missing contact weights put equal to zero, the vertical force along the successive axial edges converges to a finite nonnegative number. The sum of these limits is exactly $`A_i`$. In particular when $`A_i>0`$ at least one of the columns consists, from a finite height on, of **consecutive exact unit contacts** carrying forces bounded below by a positive constant. This conclusion needs neither a rate of convergence to the lattice nor a bounded strip hypothesis on the forces.

The columns here are those between all pairs of original surviving paths, including those paths themselves. They are available for any fixed sufficiently small slope tolerance in that note. We also prove that the total contact weight in the other two directions at sufficiently large heights in every one of these corridors is finite.

## 2. Flux to the right of a cut

Use $`s=s_i`$. A moving cut $`x=c(y)`$ as in the last section of the column note avoids sites and crosses only edges with
```math
 |s_e-s|\ge\eta,\quad s_e=\Delta x/\Delta y,\qquad \Delta y\ge\eta>0 ,
```
where we orient the edge upwards. It crosses from left to right if $`s_e>s`$ and right to left if $`s_e<s`$. We can start at any sufficiently high fixed height, and we have $`c(y)=s y+o(y)`$.

For a horizontal level $`y`$ avoiding sites and cut coincidences we consider the resultant $`\mathbf J(y)`$ through the portion $`x>c(y)`$ on that level. Its vertical component $`M(y)`$ is the sum of $`\lambda_e\Delta y`$ over upward crossings of this portion. It is bounded by $`\sum_j A_j`$, since the total over the level is exactly that value by the fan note. Define the horizontal component $`P(y)`$ using large right endpoints as follows. For any finite abscissa $`c`$ avoiding sites the answer is
```math
 P(y;c)=\sum_{p\in W:\ p_x>c} F_{p,x}
       +\sum_{\substack{e\ {\rm crossing}\ x=c\\
                         {\rm at\ height}<y}}\lambda_e|\Delta x|.
 \tag{1}
```
Take $`P(y)=P(y;c(y))`$, with a nearby abscissa if necessary that does not change the list of level crossings to its right.

To verify (1), sum horizontal equilibrium over a rectangle from the wall to the level, between $`c`$ and $`B`$. One can clip the stress segments to the rectangle or sum the constant edge vectors entering and leaving each vertex. The wall loads contribute the first term restricted to that interval and the two vertical cuts give opposite signs for the second term. All corner coincidences can be avoided. There are arbitrarily far right abscissas $`B`$ for which the sum at the outer cut tends to zero, simultaneously for each bounded height interval. Indeed on a positive density of columns for each fixed integer height, all weights touching the column up to that height are bounded in sum by a fixed constant times the wall reactions in a fixed width enlargement. This is the downward-set estimate of §2 of [CURRENTS.md](CURRENTS.md), also used in §4 of the fan note. There are no further full rows. The reactions are summable, so take a diagonal sequence and avoid the countable set of site abscissas. Passing to this sequence proves (1), and independence of the nearby abscissa follows from the same rectangle sum. We need no absolute summability of all horizontal components on an infinite horizontal level. The uniform line bound and (1) bound $`P`$ uniformly.

With this definition one may sum across a moving cut on any finite height interval using the same outer endpoints and taking limits. The vector $`\mathbf J=(P,M)`$ is constant except at crossings where it adds $`\lambda_e(\Delta x,\Delta y)`$ for a left-to-right crossing and subtracts that vector for the opposite crossing. The assertion follows from equilibrium on the part between levels, with the left edge of the region following the moving cut. Only finitely many crossings occur in each compact interval. Consequently
```math
 K(y)=P(y)-s M(y)
 \quad\text{increases by}\quad \lambda_e\Delta y\, |s_e-s|
 \quad\text{at every crossing}. \tag{2}
```
It has a finite limit, the total weight crossing on the entire remaining cut is finite and $`M`$ has a limit as well. In particular
```math
 |M(\infty)-M(y)|\le\eta^{-1}(K(\infty)-K(y)). \tag{3}
```
This works for the middle direction too, even though crossings may be in both directions.

## 3. Identification by averaging on large height intervals

We show that for each such cut
```math
 K(\infty)=K_*:=\sum_{s_j>s} (s_j-s)A_j,\qquad
 B_*:=\sum_{s_j>s} A_j \ \le M(\infty)\le B_*+A_i . \tag{4}
```
We will use $`\mathbf J`$ on levels $`T<y<2T`$, integrating against nonnegative continuous weights in $`y/T`$ compactly supported in $`(1,2)`$ and normalized to have integral one. All averages include division by $`T`$.

Here are the details of using (2) of the fan note in this calculation. Write $`P_{\rm mat}`$ for the matrix measure there. The integral in $`y`$ of the sum of vertical forces over level crossings inside a region is the $`yy`$ entry of $`P_{\rm mat}`$ on the region, by changing variables on each segment. For horizontal forces use the $`xy`$ entry, first in a bounded region. The corresponding integral of $`K`$ uses the $`xy`$ entry minus $`s`$ times the $`yy`$ entry. In fact any fixed linear combination of the two is controlled in variation by a constant times the trace measure.

No tail term at the right end is needed. Choose $`C`$ so large that all three rays in $`0\le y\le 2T`$ lie in $`|x|<CT/2`$. For the vertical force the full level sum and convergence on this bounded rescaled rectangle show that the average outside $`|x|\le CT`$ tends to zero. For the horizontal force choose a common right endpoint $`b_T\in[CT,2CT]`$. The second term of (1) at $`b_T`$ and level $`2T`$ can be taken to tend to zero, since its integral in $`b_T`$ over the available interval is the $`xx`$ mass in the rectangle, which is $`o(T)`$ by the fan limit. That mass includes no bottom ray. Choose a generic endpoint, using a slightly higher upper level if necessary. This also controls the second term at every lower level, and the wall reaction tail tends to zero.

For a fixed moving cut the rescaled curve tends uniformly to $`x=s y`$ on this height band in rescaled coordinates. Away from that ray apply the fan limit, approximating the restriction to a half-plane by continuous functions. In a shrinking angular neighbourhood of the ray the integral of the absolute value of the $`K`$ integrand tends to zero after division by $`T`$. Indeed its density on a segment is $`\lambda_e(\Delta x-s\Delta y)\Delta y`$, estimated by Cauchy–Schwarz with the two quadratic masses in directions $`(1,-s)`$ and $`(0,1)`$. The former mass on that ray is zero in the limiting measure. One may first use a fixed narrow closed region around the ray avoiding other rays and then shrink it. For $`M`$ the uncertain part is between zero and $`A_i`$ in the limit. This proves (4) by the existence of both limits.


## 4. The full range of limiting forces

Use the family of original paths of §1 of the column note, drawing the cuts immediately to their right. Choose the uniform slope tolerance less than one hundredth of the minimum difference of distinct slopes. For large $`T`$ choose a path whose initial abscissa is near $`-\alpha T`$ with $`\alpha`$ equal to one fourth of that minimum difference. Such paths exist within $`o(T)`$ of that prescription by the two-sided density at the starting level. Their cuts on $`T<y<2T`$ have $`c(y)/y`$ uniformly strictly between $`s-\frac32\alpha`$ and $`s-\alpha/3`$. Use another path started near $`+\alpha T`$ to get the reflected inequalities.

For the first of these cuts the averages of $`M`$ in the preceding section tend to $`B_*+A_i`$ and those of $`K`$ to $`K_*`$. For the second the limits are $`B_*`$ and $`K_*`$. The proof is the same one, now without any uncertain part, since on this band both curves stay in sectors separated by a fixed margin from every ray. Although the cuts vary, they have the same value of $`K(\infty)`$ by (4). Inequality (3) transfers these two limits of averages to the limits at infinity of the chosen cuts.

The limiting $`M`$ is nonincreasing in the original ordering of the cuts, since the instantaneous vertical forces are nonnegative. Thus the limits as one takes the cuts from arbitrarily far left or right are exactly $`B_*+A_i`$ and $`B_*`$, respectively.

## 5. Individual columns

In any corridor between two original paths there are only finitely many columns at sufficiently large heights. The cuts immediately to the right of each of these columns can also be used starting at these heights. With the previous and next original paths included, this gives both bounding cuts around any chosen column. Every sufficiently high diagonal edge incident to the column crosses one of its two bounding cuts. Hence by (2) the sum of its diagonal weights is finite. At a vertex of the column the change in vertical force along its axial edges, counted as zero when missing, is bounded by the sum of incident diagonal weights. This follows from the vertical equilibrium equation. The successive axial forces therefore have a limit $`m\ge0`$.

The difference of the limiting values of $`M`$ at the two cuts is precisely $`m`$. At a generic height between consecutive sites of the column the axial edge, if loaded, contributes its vertical force to this difference. The only other possible contributions are from diagonals, whose sum tends to zero. Equivalently use the local high tiling and the cut at a fixed small distance from the left column. Axial edges in every other column stay outside, and all diagonals of either bordering gap have finite total weight. Sum over each finite corridor and then exhaust all original paths using §4. This proves the theorem.

For a column with $`m>0`$, all sufficiently late edges have positive weight and are unit contacts. In particular, with height along $`d`$ used as time, $`t_n=n+\gamma+\tau_n`$ and
```math
 0\le \tau_n=\sum_{j\ge n}\left(1-\sqrt{1-(X_{j+1}-X_j)^2}\right).
```
The transverse increments tend to zero. Their total variation is finite by equilibrium in both coordinates, the finite total diagonal weight and the eventual lower bound on axial forces. These facts give neither a constant sign nor absolute summability of the transverse increments.

One may use recurrence on the packing alone for the existence of semi-infinite contact paths. For any fixed direction and small angular tolerance, presence of such a path starting in an integral bounded box is measurable by finite branching. If it occurs in a typical sample it occurs starting in integer translates of a common bounded box arbitrarily far on either side. This last observation does not require a stationary choice of the individual loading. It does not by itself make the contact paths straight.
