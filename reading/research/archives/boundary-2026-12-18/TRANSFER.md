> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/TRANSFER.md) · source SHA-256 `8d6811c4a3beeeab967fbbc1238cc139e8a14d5982a8a842afca4a49d5554fd9`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A shifted full row forces the entire half-lattice above it

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Unlike the count in [SUPPORTS.md](SUPPORTS.md), the argument here moves the wall itself. No estimate on the minimum slack is needed.

## Setting and statement

Consider the local flat limits of the globally minimizing polygons with strict interior of [PROOF.md](PROOF.md). In the limit the wall is $`P_i=(i,0)`$ for $`i\in\mathbb Z`$, with the packing above it. All interior sites in the limit have height at least $`a=\sqrt3/2`$.

**Theorem.** Suppose that for some $`0\le u<1/2`$ the limiting interior set contains the row
```math
 X_{1,i}=(i-u,h),\qquad h=\sqrt{1-u^2},\qquad i\in\mathbb Z .
```
Then the limiting interior set is exactly
```math
 X_{j,i}=(i-u-(j-1)/2,\ h+(j-1)a),
 \qquad i\in\mathbb Z,\quad j\ge1. \tag{1}
```
The reflected assertion also holds. This excludes a single defect at any fixed depth above an infinite straight row with an offset strictly different from the equilateral positions. It does not exclude the resulting half-lattice or apply at $`u=1/2`$.

**Finite replacement principle.** It suffices to move finitely many sites in the limit, including at least one wall site, strictly above the wall, making every distance involving at least one moved site strictly greater than one. Indeed all relevant pairs lie in a fixed bounded window. Transfer the final positions to the approximating polygons in the local frame. Their depth is strictly positive by convergence on that window. They lie in the old convex hull, so all upper distance bounds hold. In the actual finite configuration every old distance involving an unmoved interior point and an unmoved site is strict on the lower side. The only remaining contacts are on paths of consecutive unmoved polygon vertices. Open them from their endpoints inside the old hull and contract, as in [PROOF.md](PROOF.md). No intermediate positions of the replacement need be feasible.

## Construction

Suppose rows 1 through $`m`$ of (1) occur. All other interior sites have height at least $`h+ma`$. Indeed horizontal distance at most $`1/2`$ to the nearest site of each full row requires vertical distance at least $`a`$, and below the first row this would violate height at least $`a`$. If some site of the next row is missing, translate the indices so that it is $`X_{m+1,0}`$.

Write
```math
 b=1/2-u>0,\quad H=h-a>0,\quad
 g(t)=\sqrt{1-t^2},\quad
 M(s)=g(1/2-s)-a,\quad R(s)=H-M(s)\qquad(0\le s\le b).
```
Thus $`R(s)>0`$ for $`s<b`$ and $`R(b)=0`$. Moving a top site $`X_{m,i}`$ by $`(-s,-w)`$ strictly clears all fixed sites above the rows if $`w>M(s)`$. To see this, write $`x`$ for a fixed site's horizontal offset from that top site before the change and $`y`$ for its relative height. Then $`y\ge a`$ and $`x^2+y^2\ge1`$. For $`x\le-1/2`$, the new absolute horizontal separation is at least $`1/2-s`$. For $`x\ge0`$ the distance increases. For $`-1/2<x<0`$, the extra height required is at most $`g(x+s)-g(x)`$, strictly smaller than $`M(s)`$ for $`s>0`$ by strict concavity. In particular at $`s=b`$, $`w=H`$, the only possible equality is $`(x,y)=(-1/2,a)`$. At $`i=0`$ this site is missing, so one can use $`w=H-\gamma`$ with a fixed $`0<\gamma<H/4`$ at this last top site. This follows by finiteness of the nearby set. We can always decrease $`\gamma`$ further.

We will move a finite portion of each row. Wall movements are $`(b-s_i,v_i)`$ and movements in row $`j`$ are $`(-s_i,-w_{j,i})`$. At the last index zero use
```math
 s_0=b,\qquad
 w_{j,0}=H-\gamma j/m,\qquad
 v_0=\gamma/(2m).
```
The last wall point therefore moves vertically.

The earlier indices end at $`-1`$ with $`s_{-1}=b-\epsilon`$ for a sufficiently small $`\epsilon>0`$. Start at a negative index $`l`$ with $`s_i=0`$ on a buffer of at least $`m+2`$ sites. After the buffer increase $`s_i`$ from zero to $`b-\epsilon`$ in as many equal steps as necessary. Write $`\delta`$ for the step size. Move the wall from $`l`$ through zero. Move row $`j`$ from $`l+j-1`$ through zero. At every moved index before zero set
```math
 v_i=\alpha_i R(s_i),\qquad
 w_{j,i}=M(s_i)+\beta_{j,i}R(s_i).
```
Choose $`\alpha_i`$ to alternate between $`1/10`$ and $`1/5`$ with index parity. Choose two distinct alternating values of each $`\beta_{j,i}`$ in $`(1/4,1/2)`$ so that **both** values in row $`j`$ exceed **both** in row $`j+1`$. There are only $`m`$ rows. All moved wall heights are positive, and all moved interior sites have height at least $`a`$.

## Distance checks

First check all steps where the moved indices precede zero.

* Along a moved row, including the wall, the horizontal step is $`1-(s_i-s_{i-1})`$. At equal parameters the two possible vertical displacements differ by a fixed positive multiple of $`R(s_i)`$. Since $`R`$ has positive minimum on $`[0,b-\epsilon]`$, all these steps have length greater than one for sufficiently small $`\delta`$, by uniform continuity. At the entry to a row, the horizontal step is one for an interior row and $`1+b`$ for the wall. Interior entry steps gain a nonzero vertical difference.
* An interior site at index $`i`$ has two possible close neighbours in the row below, at indices $`i,i-1`$. For rows $`j\ge2`$ both are moved by the choice of the starting indices. At equal parameters the horizontal gaps have absolute value $`1/2`$ and both vertical gaps are strictly above $`a`$ by the ordering of the coefficients. Between the wall and row 1, the same horizontal gaps occur since $`u+b=1/2`$. The vertical gap at equal parameters is at least $`a+(1-1/2-1/5)R(s_i)>a`$. When the first moved site of row 1 sees the preceding unmoved wall site, the horizontal gap is $`1-u\ge1/2`$ and the vertical gap exceeds $`a`$. Again all strict inequalities persist for sufficiently small $`\delta`$. At the left end any moved lower site with an unmoved upper neighbour is in the zero-parameter buffer. The lower interior site moves down, increasing the separation. A moved wall site in that buffer cannot have an unmoved close upper site except possibly to its left beyond the first index, where the horizontal distance exceeds one.
* Moved sites of row $`m`$ clear the fixed sites above by the estimate for $`M`$. All other moved rows are too low to affect those sites, since $`2a>1`$ and the wall stays at height at most $`H`$.

At index zero take the limit $`\epsilon\downarrow0`$ in the positions at $`-1`$. There $`v_{-1}\to0`$ and $`w_{j,-1}\to H`$. Thus all horizontal steps from $`-1`$ to zero have limiting horizontal component one and a nonzero vertical difference. The two bottom gaps at the site $`X_{1,0}`$ in its new position tend to horizontal magnitude $`1/2`$ and vertical lengths at least $`a+\gamma/(2m)`$. The two lower neighbours of each other moved site at zero have limiting horizontal gap $`1/2`$ and vertical lengths at least $`a+\gamma/m`$. The top site clears the fixed sites by the choice of $`\gamma`$. This justifies first choosing $`\epsilon`$ sufficiently small and then choosing the number of earlier steps.

At the exit, each moved interior row gains $`b`$ in the horizontal step to its next unmoved site. The wall step from zero to one has horizontal component one and nonzero vertical difference. From the last moved interior sites to upper neighbours at index one, downward motion and leftward motion only help. From the last wall site to $`X_{1,1}`$ the horizontal gap is $`1-u>1/2`$ and the vertical gap exceeds $`a`$.

For completeness, among neighbouring interior rows, gaps to any indices other than $`i,i-1`$ have horizontal magnitude at least $`3/2-b\ge1`$ and positive vertical separation. Against the wall the next possible pair to the right has gap at least $`1+u`$ since the upper row moves left and the wall right. On the left a gap has magnitude at least $`2-u-2b=1+u`$. The vertical separation is positive in either case. Remaining same-row distances span at least $`2-b>1`$ horizontally. Rows separated by two or more layers are vertically separated by more than one since $`2a-H>1`$ and $`h+a-2H>1`$. This checks all pairs involving moved sites.

The finite replacement principle gives a contradiction. Induction forces (1), and the absence of additional sites follows from the same vertical-distance test used at the start of the proof.

## A straight offset row is in fact impossible

**Corollary.** Under the same global hypotheses no local limit can contain the row of the theorem with $`0\le u<1/2`$, or its mirror image.

Apply the theorem first. We now have an infinite triangular lattice in the upper half-plane above its lowest row of height $`h=a+H`$. There is a way to gain a point by a finite change in this lattice if an arbitrarily small fixed downward allowance is available. Here we can obtain such an allowance by moving a long segment of the wall sideways, paying for two end positions. We use the five triangles in §2.1 of G. Kuperberg, K. Kuperberg and W. Kuperberg, *Lattice packings with gap defects are not completely saturated*, https://arxiv.org/abs/math/0303366. Their hypothesis of a gap is essential to that step. The wall change and the preceding theorem supply it here. The following details include a coordinate check and the transfer to strict finite configurations.

Use lattice coordinates
```math
 (i,j)\longmapsto(i+j/2-u,h+ja),\qquad j\ge0.
```
In these coordinates the same rows as (1) are obtained by relabelling their integer indices. Set
```math
 d=H/20,\qquad t=d^2/10,\qquad f=t^2/10.
```
For any integer $`n\ge3`$, in rows $`0\le j\le n-1`$ take five blocks as in the table. Empty intervals contribute no points. The listed vectors are in Cartesian coordinates.

| Block | Inclusive interval of $`i`$ | Translation |
| --- | --- | --- |
| $`A`$ | $`0,\ldots,n-j-1`$ | $`(0,-d)`$ |
| $`B`$ | $`n-j,\ldots,n`$ | $`(-at,-t/2)`$ |
| $`C`$ | $`n+1,\ldots,2n-1-j`$ | $`(0,f)`$ |
| $`D`$ | $`2n-j,\ldots,2n`$ | $`(at,-t/2)`$ |
| $`E`$ | $`2n+1,\ldots,3n-j`$ | $`(0,-d)`$ |

Within this one step, any original distance of at least $`\sqrt3`$ stays greater than one. Each unit edge across two different translations becomes strictly longer than one. Here is an explicit check. On the left use $`e=(1,0),\ p=(1/2,a),\ q=(-1/2,a)`$. Write $`O`$ for the fixed exterior of the trapezoid in the upper lattice.

* From $`A`$ to $`B`$ the directions are $`e,p`$. The horizontal edge gains $`-2at+a^2t^2+(d-t/2)^2>0`$ in squared length, and the scalar product on $`p`$ with the relative translation is $`a(d-t)>0`$.
* From $`B`$ to $`C`$ the directions are $`e,-q`$. The horizontal edge length increases. The other squared length gains $`-2af+a^2t^2+(t/2+f)^2>0`$.
* From $`A`$ to $`O`$ the directions are $`-e,q`$ and, at its top, possibly $`p`$. The downward translation of $`A`$ gives strict increase on all. From $`B`$ to $`O`$ the possible directions are $`p,q`$ at the top. The relative scalar products are nonnegative, with strict increase by the squared step. $`C`$ has no edge to $`O`$.
* Reflection verifies the right half. The two inverted blocks $`B,D`$ also meet near their tops. Horizontal separation increases by $`2at`$ across their interface, and any unit edge between them has positive horizontal projection from left to right. There are no other interfaces, by the index ranges.

This gives a step with a central upward shift $`f`$ on a triangle with $`n-1`$ base points. Repeat within that triangle. In each repetition use a smaller trapezoid with the same bottom row, contained in the preceding $`C`$ with distance greater than 4 from its complement in the current lattice half-plane. This is possible for any prescribed finite number of steps by choosing the sizes backwards, because the central triangle can be arbitrarily large. More explicitly, for a smaller size $`s`$ take the preceding size $`n>3s+40`$ and place the smaller base starting at $`n+12`$. At every height of the smaller trapezoid there are then more than ten spare positions on either side in the larger triangle, with similar clearance to the top. These margins ensure that all points within distance two of the next moving group are in the uniformly translated lattice. Indeed the positions outside the immediately preceding triangle were displaced, at their last shared level, by at most $`d`$ from their positions at that stage. There is an even larger buffer to each earlier level. Alternatively, take $`J=\lceil 2/f\rceil`$ steps, so the total upward movement anywhere never exceeds $`2+f`$, and compare directly to the original coordinates. A site only moves down or sideways at its last step. Thus the same interface check applies at every level.

After $`J`$ steps a central triangle has moved up at least two. Choose its size large enough to contain a point of the original lowest row more than 5 away from the complement of that triangle in the original upper lattice. One extra site fits at that original position, with strict separation. The triangle has moved up, all old sites further away move by at most $`2+f+d`$, and every bottom site of the inserted lattice remains at height at least $`h-d`$. Use two disjoint such constructions separated by more than ten, inserting two points in all. Every horizontal displacement in the upper lattice has magnitude at most $`at`$.

Remove the old wall vertices with indices $`-L`$ through $`L`$, with both constructions well inside this interval and more than ten units from either end. Reinsert the $`2L-1`$ positions $`i+b`$, $`-L+1\le i\le L-1`$, just above the wall, at first ignoring strictness between them. Before the small upward shift their horizontal distances from the nearest original lowest row are $`1/2`$. Thus the distance from any rebuilt wall point to any site of the new upper configuration is at least
```math
 \sqrt{(1/2-at)^2+(h-d)^2}>1
```
before the upward shift, using $`H>0`$ and the definitions of $`d,t`$. There is also room at both ends since the smaller gap to the fixed wall is $`2-b\ge3/2`$. Move the new wall points a sufficiently small positive amount upwards and increase their horizontal spacing by a sufficiently small amount, retaining the strict separations. All moved or added points are now above the wall. The two new interior sites exactly compensate the two lost wall positions.

To transfer this construction, keep the original interior labels, applying the stated translations to the corresponding sites in the approximating polygons. Pairs moved by a common translation preserve their original strict separation. Every other affected pair has strict distance in the limiting endpoint. In fact at each stage the sites that will change at the next stage are well inside a uniformly translated part of the lattice. A unit pair that was split at one stage cannot be affected again. Pairs first separated by a later move obey the same strict interface check, and non-neighbours in that local step were separated by at least $`\sqrt3`$ before the move. Pairs involving added sites have strict margins as well. This proves the required lower bounds without treating any of the limiting equalities as strict. The finitely many changed points all lie in the old polygon for sufficiently large members. Now open the remaining paths of wall contacts as in the finite replacement principle. This is impossible at a global minimum.

## Consequence for arbitrary strings of blockers

For every fixed $`\epsilon>0`$ there is an integer $`L_\epsilon`$ such that every interval of $`L_\epsilon`$ consecutive wall vertices in all sufficiently large strict optimizers of this form has at least one selected blocker within $`\epsilon`$ of one of the two equilateral tips incident to its vertex. Here select one blocker at every vertex, arbitrarily. Indeed if there were arbitrarily long failing intervals we could take a two-sided flat limit with $`x_i=(i+v_i,g(v_i))`$, $`|v_i|\le1/2-\eta(\epsilon)`$ for some positive $`\eta`$. The selected blockers of adjacent wall vertices cannot coincide away from the tips. Separation implies $`v_{i+1}\ge v_i`$ by the slope bound for $`g`$ on $`[-1/2,1/2]`$. The offsets therefore have a limit as $`i\to+\infty`$. Recenter on vertices tending to $`+\infty`$ in this limit and take a further local limit. It is attainable as a limit of actual polygons by a diagonal subsequence. It contains a straight offset row with $`|v|<1/2`$, contrary to the corollary. There is no effective estimate of $`L_\epsilon`$ in this argument.

Numerical checks in [transfer_check.py](../../../../research/archives/boundary-2026-12-18/transfer_check.py) sample the two ends and the interior of the transfer through up to nine layers, including offsets $`0`$ and $`0.49`$. The test is separate from the argument by strictness and compactness.

## Passing through finitely many aligned layers below the gap

The same exclusion holds when the nominal wall of the theorem has any fixed number $`r`$ of full triangular layers below it. In the translated frame write
```math
 L_{j,i}=(i-j/2,ja),\qquad j=-r,\ldots,0,\qquad i\in\mathbb Z,
```
where row $`-r`$ is the actual polygon wall. Assume the entire row $`L_{1,i}+(b,H)`$ is present for fixed $`b=1/2-u>0`$, $`H=g(u)-a`$. This assumption is impossible. The same conclusion holds with $`H>g(1/2-b)-a`$ if the displayed row is the next one with no intervening sites.

First take equality $`H=g(u)-a`$. It suffices again to force all rows $`1,\ldots,m+1`$ given $`1,\ldots,m`$, in the form $`L_{j,i}+(b,H)`$. Assume the site above index zero is missing as before. The old calculation applies to the upper half of the construction. Use deviations $`(T_{j,i},V_{j,i})`$ from $`L_{j,i}`$ throughout, so an earlier upper movement $`(-s_i,-w_{j,i})`$ means $`T_{j,i}=b-s_i`$ and $`V_{j,i}=H-w_{j,i}`$. We modify the end of the ramp so that its closure works simultaneously in every lower row.

### The end columns

Assume $`r\ge1`$, since $`r=0`$ was already proved. Use columns $`i=0,-1,\ldots,-r`$, moving exactly the rows $`i\le j\le m`$ in column $`i`$. In column zero take $`T_{j,0}=0`$ and $`V_{j,0}=\gamma j/m`$ for $`j\ge1`$, with $`T_{0,0}=0`$, $`V_{0,0}=\gamma/(2m)`$ as before. In each successive column $`i<0`$ take a parameter $`\rho_i>0`$ sufficiently small **after fixing the column to its right**. Put $`c=1/(2a)`$. Use the following deviations:
```math
 \begin{array}{lll}
 1\le j\le m:
 & T_{j,i}=\rho_i^3,
 & V_{j,i}=\dfrac{j}{2m}R(b-\rho_i^3),\\
 i<j\le0:
 &T_{j,i}=(1-j)\rho_i,
 &V_{j,i}=c T_{j,i},\\
 j=i:
 &T_{i,i}=0,
 &V_{i,i}=\rho_i^3 .
 \end{array}
```
All positive horizontal deviations are taken smaller than $`b`$. The first line clears all earlier fixed sites above the array, by $`V_{m,i}<R(b-T_{m,i})`$.

Here are the checks justifying the successive choices. For an upper and a lower site of the same column the original reference vector is $`(-1/2,a)`$. Along the middle line the deviation difference is perpendicular to this vector and nonzero. At the junction with the terminal row $`j=i`$, the gain in squared distance is at least $`\rho_i^2-O_m(\rho_i^3)>0`$ because subtracting $`\rho_i^3`$ in the vertical component costs only that order. At the interface $`j=0,1`$ the squared distance also gains at least $`\rho_i^2-O_m(\rho_i^3)`$. Indeed the middle-line deviation at zero is perpendicular with horizontal magnitude $`\rho_i`$, and the upper deviation is $`O(\rho_i^3)`$. Between positive rows the deviations have equal horizontal part and strictly increasing vertical part. The lowest moved site in the column sees a fixed site directly below to its right at the same index, if such a row exists. The vertical movement opens that diagonal too.

The horizontal edge to the right from each moved site, if its right neighbour is moved, has limiting length strictly greater than one as $`\rho_i\downarrow0`$. The right deviation has nonnegative horizontal and strictly positive vertical component. At the terminal site the right neighbour in that row is fixed, so the vertical step opens it. Every upper-right diagonal to the next column has vector $`(1/2,a)`$ before deviations. From a moved lower site its upper-right neighbour in rows through $`m`$ is moved and has strictly positive vertical deviation. Thus these distances are strict for small enough $`\rho_i`$ as well. Diagonals from fixed lower sites to a moved upper-right site are opened by its nonnegative horizontal and positive vertical deviations. The existing checks at the exit of column zero are unchanged.

### Joining the rest of the ramp

Use the previous ramp through index $`-r-1`$, terminating at $`s=b-\epsilon`$. In all rows $`-r\le j\le m`$ now use deviations
```math
 T_{j,i}=b-s_i,\qquad V_{j,i}=\sigma_{j,i} R(s_i).
```
Give each row two distinct alternating coefficients in $`(0,1)`$, with both in each row strictly smaller than both in the next. Begin all rows $`-r`$ through zero at the same left index $`l`$, and positive rows at $`l+j-1`$ as before. At the left entrance any changed lower row $`j\le0`$ meets the previous fixed same-row site with an increased horizontal gap. A changed site in that group with a fixed lower-left neighbour also increases its horizontal gap, and every upper neighbour through row zero of a changed site below zero is moved. For the two rows meeting the gap and the rows above them, the zero-parameter buffer has the same strict inequalities as before. Wherever both indices lie on the ramp the distance checks are exactly the equal-parameter checks followed by uniform continuity. At the junction with column $`-r`$ take $`\epsilon\downarrow0`$. All ramp deviations at the last index tend to zero, so the already fixed positive vertical and nonnegative horizontal deviations in column $`-r`$ give strictness on horizontal and upper-right edges. This time all sites of that column are moved. Thus one first fixes the end columns, then takes $`\epsilon`$ sufficiently small, then makes the ramp steps sufficiently fine.

All deviations on the rows from $`-r`$ through $`m`$, including those of unchanged sites, can be taken in $`[0,b]\times[0,H]`$. Consequently any other pair in this array has distance at least $`\sqrt3-\sqrt{b^2+H^2}>1`$. All moved wall sites are above the wall. This completes the modified finite replacement.

### Extra points when the upper half-lattice is complete

The earlier triangular-block construction still applies. Remove a long block of positions in all rows $`-r`$ through zero, with the same index interval $`[-L,L]`$ for each. Put back the triangular pattern of those rows at common horizontal shift $`b`$, omitting $`r+4`$ indices at each end in each row. The number lost is the fixed integer $`2(r+4)(r+1)`$. Make that many separated insertions above, choosing $`L`$ sufficiently large to accommodate them with generous end margins. The inserted lower rows have horizontal clearance from unremoved positions on their sides by the omissions. To the upper lattice the same $`1/2-at`$ horizontal gap and $`h-d`$ vertical gap apply at row zero and the other rows are farther. Lift by a sufficiently small positive amount, then expand the finite reinserted lower array by a factor just greater than one, keeping all its other strict inequalities. The unmoved wall vertices form paths and the same finite transfer proves the contradiction.

### Strictly larger gaps

For $`H>g(1/2-b)-a`$ the variable $`H`$ need not be small. Move a single nominal wall site upward a small amount if $`r=0`$. For $`r\ge1`$ one can instead move a whole finite triangle of lower sites, with base in row zero and one site in row $`-r`$. Take consecutive index intervals in the lower rows so that both upper neighbours of every moved site below zero are moved. For example move $`i=0,\ldots,r+j`$ in row $`j`$. All movements are vertically upward, by small strictly positive amounts increasing toward row zero. This strictly opens all affected contacts within and adjacent to the lower rows including the two sides in each row, except that a common vertical translation within a row would leave its horizontal distances unchanged. Use distinct small alternating amounts within each row with the same strict order between rows to open those as well. The complete row $`L_{1,i}+(b,H)`$ prevents any additional site in the interval of heights between the two arrays when $`H<a`$, and every point farther above stays clear. Hence this argument applies when $`H<a`$, which is all that is required for a next row. For larger $`H`$ the same argument requires that the strip between the two arrays is empty of other sites.
