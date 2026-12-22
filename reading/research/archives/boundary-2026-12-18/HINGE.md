> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/HINGE.md) · source SHA-256 `e854b4c58df6cb8f638d5a262042f73ac4bba14ad9add287ce50ebdebb552ac3`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Circular arcs of alternative tangencies in a gap

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This sharpens [WEDGES.md](WEDGES.md). The site that prevents filling a missing equilateral position often has to touch one of the neighbouring tangencies. When there is no such site we get **two other sites at specified positions**, with a unit horizontal distance between them. The argument uses the entire arc of alternatives for a single point. An infinitesimal motion test alone would not give these positions.

## 1. The alternatives

Take a limiting flat wall of strictly filled minimizing polygons as in [PROOF.md](PROOF.md). Put $`a=\sqrt3/2`$, $`l=\pi/3`$ and
```math
 c(t)=(\sin(t-l/2),\cos(t-l/2)),\qquad h=(1,0).
```
Write $`P_i=(i+1/2,0)`$ and $`T_j=(j,a)=P_j+c(0)=P_{j-1}+c(l)`$. Suppose $`T_0,T_m`$ are consecutive occupied tips, $`m\ge2`$. As in the wedge note the tangencies to $`P_0,\ldots,P_{m-1}`$ are
```math
 X_i=P_i+c(d_i),\qquad 0=d_0\le d_1\le\ldots\le d_{m-1}=l
```
with all intermediate angles strictly between zero and $`l`$. Each of these wall sites has just one tangent. Indeed two unit neighbours above a given wall vertex in the permitted angle interval of width $`l`$ would occupy both tips flanking it. Conversely the reflection test supplies at least one. A decrease in the horizontal component of $`c`$ by $`s>0`$ on a step would give squared distance at most $`(1-s)^2+s^2/3<1`$ by the slope bound on the arc.

Fix $`1\le j<m`$ and put
```math
 A=d_{j-1},\qquad B=d_j.
```
A candidate is a nontangent site in the closed unit disk about $`T_j`$. By §3 of the wedge note there is at most one. If it exists it has the form $`U=T_j+\rho c(t)`$ with $`0<\rho\le1`$, $`A\le t\le B`$, and the last two inequalities are strict if $`\rho<1`$. That geometric result does not require complete saturation in the typical-limit case. In particular $`U`$ projects between $`X_{j-1}`$ and $`X_j`$ and is higher than both.

Here are conclusions valid in **any such local limit**.

1. If $`0<A<B<l`$ and there is no candidate of radius **strictly** below one, there is no candidate even on the unit circle. Both
```math
   Z_- = P_{j-1}+c(A)+c(B),\qquad Z_+=P_j+c(A)+c(B) \tag{1}
```
   are present. They are one horizontal unit apart. They touch $`X_{j-1},X_j`$, respectively. Conversely (1) precludes every candidate.
2. If $`A=0`$ and $`0<B<l`$, a candidate exists. If it is on the circle, it equals $`P_j+c(0)+c(B)`$ and touches $`X_j`$. The reversed assertion holds at the other end.
3. For every candidate at a positive jump $`A<B`$, if $`B\le l/2`$, then $`|U-X_j|=1`$. If $`A\ge l/2`$, then $`|U-X_{j-1}|=1`$. Consequently at most one jump in a gap can have a candidate touching neither flanking site.
4. For $`0<A=B<l`$ any candidate equals $`T_j+c(A)`$ and touches both flanking sites. There need be no candidate for this assertion.

## 2. An arc which must be covered

Assume $`A<B<l`$. Replace $`X_j`$ by $`P_j+c(s)`$ for $`A<s<B`$. Apart from its own wall vertex all wall sites have strict clearance. All other tangent sites have strict clearance too. In fact the horizontal distance to the one on the left is strictly greater than one and the same holds on the right. More distant tangencies in this gap are farther still. Those outside the gap have projections no closer than the endpoints, by their half-unit ranges about the corresponding wall vertices.

If all nontangencies had strict clearance, we could move this trial point a little away from $`P_j`$ as well. It would have strict clearance to every remaining site, and $`P_j`$ would lose its only limiting blocker. This change transfers in a fixed window to the original strict polygons and contradicts the reflection test. Thus the closed unit disks about nontangencies must cover this whole arc, endpoints included by local finiteness. Equivalently, for $`\alpha\le\beta`$ the site
```math
 Z=P_j+c(\alpha)+c(\beta),\qquad \beta-\alpha<2l,
```
covers $`[\alpha,\beta]`$ in the angular coordinate. This follows from the midpoint direction of the sum and its length $`2\cos((\beta-\alpha)/2)`$. Conversely every covering nontangency has this form since its distance to $`P_j`$ is strictly greater than one and at most two. Use the unique lift of the covered interval meeting $`[A,B]`$. No such interval can have right endpoint greater than $`B`$ if it meets $`[A,B)`$, since $`X_j`$ must have distance at least one. No interval meeting $`[A,B)`$ starts at or below zero unless its site is a candidate, since $`P_j+c(0)=T_j`$.

Here is the estimate for two intervals. If
```math
 \alpha\le\gamma\le\beta\le\zeta,\qquad \zeta-\alpha<l,
```
then
```math
 |c(\zeta)+c(\gamma)-c(\beta)-c(\alpha)|
 \le |c(\zeta)-c(\alpha)|<1 .\tag{2}
```
Indeed the inner chord $`c(\beta)-c(\gamma)`$ has length at most that of the outer chord and the angle between the chords is at most $`(\zeta-\alpha)/2`$ if both are nonzero. Subtracting the inner chord does not increase the length. Two different sites with such overlapping intervals are impossible.

## 3. The two specified positions

Suppose first there is a candidate on the unit circle and $`A<B<l`$. Its interval is $`[0,t]`$. If $`t<B`$, choose a covering interval continuing to the right of $`t`$, with left endpoint at most $`t`$ and right endpoint at most $`B`$. It exists by the finite cover of $`[A,B]`$ and $`t\ge A`$. Its left endpoint must be positive by candidate uniqueness. This contradicts (2) since $`B<l`$. Hence $`t=B`$. For $`A>0`$ reflect the picture, replacing $`(A,B,t)`$ by $`(l-B,l-A,l-t)`$. We also obtain $`t=A`$, a contradiction. In the end case $`A=0`$, the cover at zero gives a candidate and we have the asserted position on the circle. At an equal pair of angles the wedge estimate alone gives the position and both contacts, since $`T_j=P_j+c(0)=P_{j-1}+c(l)`$.

Now let $`0<A<B<l`$ and suppose there is no candidate. Among intervals covering $`A`$ choose one with maximal right endpoint. It must end at $`B`$. Otherwise another interval extends past that endpoint and starts between $`A`$ and the endpoint, with both intervals contained in $`(0,B]`$. This is impossible by (2). Thus we have sites
```math
 P_j+c(B)+c(b),\qquad P_{j-1}+c(A)+c(b'),\qquad
 0<b\le A<B\le b'<l,
```
where the second uses the same argument from the other end. Their difference is
```math
 h-(c(A)-c(b))-(c(b')-c(B)).
```
If the summed horizontal decrement is $`r`$, then $`0\le r<1`$ by the two disjoint intervals in $`[0,l]`$, and the absolute vertical component is at most $`r/\sqrt3`$. The sites are distinct by the positive horizontal component. This forces $`r=0`$, giving (1).

Conversely suppose (1) holds and let $`u,v`$ be the horizontal components of $`c(A),c(B)`$, respectively. We use $`T_j`$ as horizontal origin. Any candidate has abscissa in $`[\min(0,u),\max(0,v)]`$, hence within one of $`u+v`$. It is horizontally within $`1/2`$ of one of $`Z_\pm`$. Their common height is $`g(u)+g(v)`$ where $`g(s)=\sqrt{1-s^2}`$. With $`s=v-u<1`$, by the height estimate of the wedge note,
```math
 (Z_\pm)_y-U_y\le\max(g(u),g(v))-g((1+s)/2)<a .
```
Indeed $`\max(g(u),g(v))\le a+(1-s)/\sqrt3`$ by the endpoint slopes, and $`g((1+s)/2)\ge a(1-s)`$ by concavity. In the opposite order $`U_y-(Z_\pm)_y\le1-a<a`$. These sites cannot themselves be candidates, since their covering intervals about $`P_j`$ and $`P_{j-1}`$ exclude the corresponding tip directions $`0`$ and $`l`$, respectively. Thus the distance less than one just established is impossible.

## 4. A forced contact up to the middle of the arc

Take $`A<B\le l/2`$. Only the case of a strict candidate remains. Its interval $`[\alpha,\beta]`$ has $`\alpha<0<\beta\le B`$. Also $`\beta\ge A`$. Indeed
```math
 |U-(P_j+c(A))|
 \le \max\{|c(0)-c(A)|,\ |c(0)+c(t)-c(A)|\}\le1.
```
The second quantity is at most one since $`0\le A\le t`$ lies in the angle interval covered by $`c(0)+c(t)`$.

We claim that $`\alpha>-\beta`$. First, the horizontal gap between $`X_{j-1},X_j`$ is at most $`3/2`$, so the height bound on $`U`$ is $`U_y\ge a+\sqrt7/4>3/2`$. Thus $`c(\alpha)`$ has vertical component $`>1/2`$ and $`\alpha>-l/2`$, using $`\beta-\alpha<2l`$. The distance from $`U`$ to $`T_{j-1}`$ is at least one. In fact $`X_{j-1}`$ is at least as high and to the right of or at $`T_{j-1}`$ and is below and to the left of $`U`$. If $`\alpha\le-\beta`$, increasing it to $`-\beta`$ only increases both coordinates of $`c(\alpha)`$. Yet the resulting site has squared distance to $`T_{j-1}`$ equal to
```math
 |h+(2\cos\beta-1)c(0)|^2=1-z+z^2<1,\qquad z=2\cos\beta-1\in(0,1).
```
This proves the claim.

If $`\beta<B`$, take another interval starting at some $`\gamma\le\beta`$ and ending at $`\zeta\in(\beta,B]`$. As before $`\gamma>0`$ by uniqueness. Now $`\zeta-\alpha<B+\beta\le l`$, contradicting (2). Hence $`\beta=B`$ and $`U`$ touches $`X_j`$. Reflection gives the other assertion.


## 5. A second contact and the case across the centre

We strengthen §4 past the middle angle. At a positive jump $`A<B`$ with $`B<l`$, suppose **also** $`d_{j+1}>B`$. Then any candidate touches $`X_j`$. The reflected assertion holds for $`A>0`$ when $`d_{j-2}<A`$.

Only $`l/2\le B<l`$ needs proof. Use $`T_j=(0,a)`$ as horizontal origin, and set
```math
 X=X_j=(1/2+u,g(u)),\quad 0\le u<1/2,\quad
 O=(-1,a),\quad R=(2,a),\quad Q=(-1/2,2a).
```
Thus $`O=T_{j-1}`$ and $`R=T_{j+2}`$ are comparison positions, whether occupied or empty. By the finite cover from the left in §2, there is a nontangency $`Z=X+c(b)`$ with $`b<B`$, coming from an interval $`[b,B]`$. Similarly the cover to the right using $`d_{j+1}>B`$ gives a nontangency $`C=X+c(f)`$ with $`f>B`$. These sites are higher than $`X`$. Indeed any non-wall site horizontally less than one away from a wall tangency must be higher, by §1 of the wedge note. At horizontal distance one the equality case would be another tangency by periodicity of the wall obstacle and equality of heights. Therefore $`-l<b<B<f<2l`$.

If $`b\le0`$ then $`Z`$ is the candidate. We show that if $`b>0`$ no candidate is possible. The angular separation at $`X`$ gives $`f\ge l+b`$. For the site $`C`$, we have $`C_x<X_{j+1,x}\le2`$ by the strictly increasing offset to the next tangent and $`C_x\ge1`$. Its horizontal distance to $`X_{j+1}`$ is less than one since $`c(f)_x>1/2`$. Thus $`C`$ is higher than $`X_{j+1}`$, giving $`|C-R|\ge1`$. It follows that
```math
 |X+c(l+b)-R|\ge1, \tag{3}
```
since on $`[l,2l]`$ the horizontal component increases and the vertical one decreases and the comparison at $`f`$ already lies to the left and above $`R`$.

We will use these three strict inequalities, proved in §6,
```math
 b<l-B,\qquad |Z-Q|<1,\qquad |X+c(b-l)-O|<1. \tag{4}
```
In particular $`0\le Z_x<1/2`$ and $`Z_y\ge2a`$. We show that every candidate $`U=(x,y)`$ lies at distance strictly less than one from $`Z`$. It is distinct from $`Z`$ since $`Z`$ has interval $`[b,B]`$ excluding zero.

The comparison constraints are
```math
 -1/2\le x\le 1/2,\qquad y>X_y,\qquad
 |U-T_j|\le1,\quad |U-O|\ge1,\quad |U-X|\ge1 .
```
The constraint at $`O`$ follows exactly as in §4. At fixed abscissa we need only check the upper and lower possible heights, by convexity of squared distance. On the upper arc of the unit circle about $`T_j`$ the squared distance to $`Z`$ is convex as a function of $`x`$, by expansion and $`Z_y\ge a`$. At the two endpoints $`x=\pm1/2`$ its larger value is at $`Q`$, already dealt with by (4).

For the lower boundary, the upper semicircles about $`O`$ and $`X`$ intersect at a point $`J`$ with $`-1/2<J_x<0`$. Indeed on $`[-1/2,0]`$ the first descends from $`2a`$ to $`a`$ and the second, where defined, rises to strictly above $`a`$. At the left end $`Q`$ is strictly farther than one from $`X`$. The second arc starts to the left of zero at $`x=X_x-1`$ and there its height is below the first. For this last check, $`|X+c(b-l)-O|<1`$ and $`X+c(b-l)`$ is at least as high as $`X`$ and strictly to the right of $`(X_x-1,X_y)`$, both to the right of $`O_x`$. The first arc gives the lower bound up to $`J`$. After that use the upper arc about $`X`$ through $`x=1/2`$.

The point $`X+c(b-l)`$ is strictly inside the disk about $`O`$. It is on the rising portion of the upper arc about $`X`$, so its abscissa is strictly smaller than $`J_x`$. Hence from $`J`$ through $`x=1/2`$ the lower points are of the form $`X+c(s)`$ with $`b-l<s\le l/2`$. As $`0<b<l/2`$, they have distance strictly less than one to $`X+c(b)`$. On the remaining lower arc about $`O`$, the squared distance is convex in $`x`$ as for the upper arc. Its endpoints are $`Q,J`$, both verified. This proves the contradiction and thus the strengthened contact statement.

## 6. Exact sign check

Write $`D=l-B`$ and put $`x=\tan(D/2)/\sqrt3`$, $`y=\tan(b/2)/\sqrt3`$ in this subsection only. Then $`0<x\le(2-\sqrt3)/\sqrt3<1/3`$, $`0<y<1/3`$. For the three squared distances in (3), then the last two of (4), subtract one and multiply by $`(1+3x^2)(1+3y^2)/3`$. This gives the quadratics in $`y`$ below, with coefficient lists from constant to leading,
```math
 \begin{array}{c|rrr}
 F &2x+2x^2&-2-8x-6x^2&2+6x+36x^2\\
 G &-2x+2x^2&2-4x-6x^2&6-18x+36x^2\\
 K &-2x+2x^2&4x-12x^2&8-18x+18x^2
 \end{array}
```
For example $`c(D)-c(0)=(3x+3x^2,\sqrt3(x-3x^2))/(1+3x^2)`$ and $`X=(1-(c(D)-c(0))_x,a+(c(D)-c(0))_y)`$.

The distance in (3) as a function of $`b`$ is strictly decreasing for $`0\le b\le l`$. In fact both coordinates of $`X+c(l+b)-R`$ move monotonically towards zero in absolute value, as $`X_x<1`$ and $`X_y\ge a`$. At $`y=x`$ the polynomial $`F`$ has value $`-4x^2(1-9x^2)<0`$. Hence $`F\ge0`$ requires $`y\le y_1<x`$ for the smaller root $`y_1`$ of $`F`$, with $`0<y_1<x<y_2`$. The resultants in $`y`$ are
```math
 \operatorname{Res}(F,G)=-1024x^3(1-3x)(1+3x^2),\qquad
 \operatorname{Res}(F,K)=-64x(1-3x)(1+3x^2)^3.
```
These identities use $`(af-cd)^2-(ae-bd)(bf-ce)`$ for descending coefficient triples $`(a,b,c),(d,e,f)`$. The resultant equals the square of the leading coefficient of $`F`$ times the product of the other polynomial at the two roots. Both other polynomials increase strictly for $`y\ge0`$ in this range of $`x`$. Therefore both are negative at $`y_1`$ and throughout $`[0,y_1]`$. This proves (4).


## 7. Consecutive strict jumps

The indicated positions in §3 have another consequence. Suppose
```math
 d_{j-2}<A<B<d_{j+1}.
```
Then there must be a strict candidate, and it must touch both $`X_{j-1},X_j`$. Indeed otherwise the two sites (1) exist by §3 if there is no strict candidate. For $`B\ge l/2`$, use $`b=A>0`$ in the proof of §5. The other contact $`C`$ exists regardless of candidate presence. Inequality (4) implies $`A+B<l`$. For $`A\le l/2`$, the reflected test at $`X_{j-1}`$ gives $`A+B>l`$. These requirements are inconsistent if the two angles straddle the centre. When both are on one side, the applicable inequality contradicts their ordering relative to the centre. Contact now follows from §§4–5.

In particular, in a gap of length $`m\ge3`$ with strictly increasing angles, **every** missing tip disk has a candidate. Both end candidates touch the neighbouring interior tangent and all the other candidates are strictly inside and touch both their flanks. This applies to *every* gap of length three, without the central-offset restriction of [TRIPLES.md](TRIPLES.md) for this contact conclusion. The count exclusion there still needs its separate estimates.

For a jump flanked by two other strict jumps the candidate position is completely specified. Put $`V=X_j-X_{j-1}`$ and let $`J`$ be positive rotation through $`\pi/2`$. The point is
```math
 \frac{X_j+X_{j-1}}2+\sqrt{|V|^{-2}-1/4}\,JV .
```
This follows from the perpendicular bisector, since the candidate is above both sites. Also if $`0<A<B<l`$ and there is no strict candidate, at least one of $`A,B`$ must occur in a run of equal angles of length at least two.

The argument is entirely at fixed scale in a local limit. The forced contacts can be strictly longer than one in each finite packing. Runs of equal offsets and mixtures of different gap types are not excluded by these results.
