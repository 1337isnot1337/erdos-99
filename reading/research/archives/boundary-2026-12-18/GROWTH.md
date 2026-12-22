> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/GROWTH.md) · source SHA-256 `50c7bceccaa85707d6c471461b1fc913144abda896de89db57a41b13bf6608d8`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Long runs of sideways drift below a shallow site

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

The obstruction here does not bound phase variation **between** rows. It allows an error larger than the square-root scale in both coordinates and needs no rate of decay for the height errors. A low site in a deep layer forces long runs with nearly the full tangential drift of its curvature in many preceding layers. This rules out, in particular, full layers with deviation from a common phase in each row smaller than a constant times $`j^{3/2}/D`$ in the sense of §4, even if the common phases vary arbitrarily.

## 1. The local estimate

Let $`P`$ be a unit-sided convex polygon in a packing as in [PROOF.md](PROOF.md), $`D\to\infty`$, $`q=D^{-1/2}`$, $`c q^2\le\delta_i\le C q^2`$ on the indicated steps, where $`c,C>0`$. Write $`a=\sqrt3/2`$, $`e_i=p_{i+1}-p_i`$, $`n_i=Je_i`$, and use distinct sites
```math
 x_{j,i}=p_i+(j/2+t_{j,i})e_i+(ja+d_{j,i})n_i ,
 \qquad 0\le j\le b,\quad 0\le i\le b-j ,
```
where $`x_{0,i}=p_i`$. Take $`b`$ fixed and use $`\max(|t_{j,i}|+|d_{j,i}|)=o(1)`$. This is the entire triangle of parents of $`x_{b,0}`$. Assume only
```math
 \max_{j,i}(t_{j,i+1}-t_{j,i})_+=o(q) \tag{1}
```
over the available steps. Fix $`0<\eta<1`$. For any integer $`1\le L\le b/2`$ call a row $`\lceil b/2\rceil\le j\le b-L`$ a row with a run if it contains $`L`$ consecutive steps all satisfying
```math
 t_{j,i+1}-t_{j,i}\ \ge\ (1-\eta)ja\delta_{i+1}. \tag{2}
```
After restricting to a subsequence we can take the set $`\mathcal B`$ of rows **without** a run to be fixed, since there are only finitely many. Then
```math
 \boxed{\qquad \liminf d_{b,0}/q\ \ge\
 \frac{\sqrt{\eta ac b}}{2L}|\mathcal B|.\qquad} \tag{3}
```
The assertion applies to any location translated to index zero and uses no global optimality.

If $`d_{b,0}/q`$ is bounded above, all $`|t|+|d|`$ on this triangle are $`O_b(q)`$. Indeed otherwise divide by their maximum $`R\gg q`$ (ratio tending to infinity along a subsequence). The horizontal step has components
```math
 1+\Delta t-ja\delta_{i+1}+o_b(\delta_{i+1}),\qquad
 \Delta d+O_b(\delta_{i+1}).
```
The positive square root in the separation test gives $`\Delta t\ge-O_b(R^2+q^2)`$, so the scaled sideways limits are constant within each row by (1). Put $`u_j=\lim t_{j,i}/(2aR)`$, $`h_{j,i}=\lim d_{j,i}/R`$ on a convergent subsequence. A child $`(j,i)`$ has parents $`(j-1,i)`$ and $`(j-1,i+1)`$. Expansion of the squared diagonal lengths gives
```math
 h_{j,i}\ge h_{j-1,i}-(u_j-u_{j-1}),\qquad
 h_{j,i}\ge h_{j-1,i+1}+(u_j-u_{j-1}). \tag{4}
```
In fact the unscaled horizontal projections start at $`1/2,-1/2`$, respectively, and the vertical projections start at $`a`$, with corrections given by the error differences and an $`O_b(q^2)`$ frame term. Thus $`M_j=\min_i h_{j,i}`$ satisfies
```math
 M_j\ge M_{j-1}+|u_j-u_{j-1}|. \tag{5}
```
But $`M_b\le0`$ by choice of the top, $`M_0=0`$. All $`u_j`$ vanish, and (4) then bounds all heights between zero and zero by ancestry. This contradicts normalization.

For (3) we may choose any subsequence attaining a finite or negative infinite lower limit. By the preceding argument the scaled variables are bounded with $`R`$ replaced by $`q`$, so the lower limit is finite. Take limits and use (4)–(5) again. For each row $`j\in\mathcal B`$, choose an index realizing $`M_{j+L}`$ in row $`j+L`$. Consider its $`L+1`$ ancestors on row $`j`$. By (4)–(5) their heights lie in
```math
 [M_j,\ M_{j+L}+\textstyle\sum_{s=j+1}^{j+L}|u_s-u_{s-1}|]
 \subset [M_j,\ 2M_{j+L}-M_j].
```
By definition some step there fails (2), and we may take this step constant along a further subsequence. As the heights are bounded at scale $`q`$, its $`\Delta t`$ is bounded below by $`-O_b(q^2)`$ and above by $`O_b(q^2)`$ by failure of (2). Horizontal separation gives
```math
 \tfrac12(\Delta h)^2\ge\eta j ac,\qquad
 2(M_{j+L}-M_j)\ge\sqrt{\eta b ac}.
```
Summing over these rows counts each nonnegative increment of $`M`$ at most $`L`$ times. This proves (3).

## 2. Obtaining a low site on a whole cycle

Assume now strict globally minimizing polygons and complete cyclic rows through $`b`$ as in [CYCLE.md](CYCLE.md) with $`c q^2\le\delta_i\le C q^2`$. Suppose for the top row there are cyclic numbers $`F_i=o(1)`$ with
```math
 \max_i|t_{b,i}-F_i|=o(q),\qquad F_{i+1}-F_i\ge -P_b q^2 \tag{6}
```
where $`P_b\ge0`$ is fixed. This includes a common phase of arbitrary size tending to zero, with $`P_b=0`$. It also permits a slowly varying profile. Then
```math
 \boxed{\qquad \limsup\min_i d_{b,i}/q\le
 B_b:=\sqrt{(b+1)(a(b-1)C+P_b)}.\qquad} \tag{7}
```
For $`b=1`$ the first-row argument in the cycle note is sufficient if $`P_b=0`$ as well. Here are direct details. If the claim fails take constants $`B_b<H<H'`$ with every $`d_{b,i}\ge H'q`$. Choose $`w<1/(b+1)`$ with $`wH^2>a(b-1)C+P_b`$. The cyclic array of §2 of the cycle note supplies indicators $`I_{j,i}`$ and corrections $`v_{j,i}=O_b(q^2)`$ on $`0\le j<b`$ satisfying
```math
 I_{j+1,i}\ge\max(I_{j,i},I_{j,i+1}),\qquad
 \Delta v_{j,i}+\tfrac12 q^2 H^2(\Delta I_{j,i})^2\ge wH^2q^2 .
```
Use the first comparison only when both rows are variable. Replace rows $`0`$ through $`b-1`$, including the wall, by
```math
 t'_{j,i}=F_i+v_{j,i},\qquad d'_{j,i}=q((j+1)\epsilon+H I_{j,i})
```
with $`b\epsilon<H'-H`$, $`\epsilon>0`$. The half squared gains over one on horizontal steps are at least
```math
 q^2(wH^2-jaC-P_b)-o_b(q^2)>0 .
```
This discards the nonnegative horizontal square term, using $`F_i=o(1)`$ in the normal frame error. The two diagonal gaps in height exceed $`a`$ by a fixed positive multiple of $`q`$. The first horizontal projection is $`1/2+o(q)`$ and the second $`-1/2-(F_{i+1}-F_i)+o(q)\le-1/2+o(q)`$, including comparisons with the fixed top. Thus they are strict. The same hexagon and unit-arc check as in §3 of the cycle note excludes other contacts. Inward wall movement $`\ge q\epsilon`$ dominates the sideways error times the turn. The near-circle geometry and the two incident edges put these sites strictly inside, and the changed interior sites stay inside by positive depth. Contract after these strict changes. This contradiction proves (7).

## 3. The two bounds together

Suppose all fixed cyclic rows exist with the local $`o(1)`$ errors uniformly over each row, and (1) uniformly for each fixed row. Let (6) hold at arbitrarily large fixed depths $`b`$ with $`P_b\le C' b`$ for a common $`C'`$. In particular $`B_b\le K b`$ there for $`K=\sqrt{2(aC+C')}`$.

For every $`0<\eta<1`$ and all sufficiently large such $`b`$ take
```math
 L=\left\lfloor\frac{\sqrt{\eta ac b}}{32(K+1)}\right\rfloor .
```
For each fixed $`b`$ and all sufficiently large polygons there is a single triangle of ancestors in which at least $`b/3`$ rows in the range $`\lceil b/2\rceil\le j\le b-L`$ have a run as in (2). Indeed choose the minimum in (7), and if the claim fails take a subsequence fixing the exceptional rows. By (3) at most $`2L K b/\sqrt{\eta ac b}\le b/16`$ rows of this range can lack a run. The range has size $`b/2-O(\sqrt b)`$. This proves the claim.

Each such run forces a total increase at least $`(1-\eta)jac L q^2`$. In particular, on many rows an almost constant phase over the growing interval must fail to the order $`b^{3/2}/D`$. The limits here take diameter to infinity before taking row number to infinity.

## 4. A simple exclusion

In particular if for all fixed rows
```math
 \max_i|t_{j,i}-T_j(D)|\le W_j q^2
```
for any common phases $`T_j(D)`$, then (1) and (6) hold with $`P_b=0`$. The preceding proof shows that there is a constant $`c_1=c_1(c,C)>0`$ such that at every sufficiently large $`b`$ at least $`b/3`$ of the indices $`b/2\le j\le b`$ must satisfy $`W_j\ge c_1 j^{3/2}`$. This excludes $`W_j=o(j^{3/2})`$ without any bound on normal errors other than $`o(1)`$ and with no restriction on accumulated inter-row shifts. The earlier test with bounded phase variation allows arbitrary $`W_j`$ but has different hypotheses.

The result permits much larger within-row drift, and does not prove that the rows have to exist.
