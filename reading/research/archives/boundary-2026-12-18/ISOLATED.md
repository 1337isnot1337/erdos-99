> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/ISOLATED.md) · source SHA-256 `6835d7881687c4081e1b067c6ef136339b70ea88bc012fc2920d97c328f03aff`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Two rows with isolated missing positions

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This result uses only complete saturation of a local limit in the half-plane with its original wall and strict transfer to the finite polygons. It rules out a straight offset second row even if **both** the first and second row can have a positive density of isolated vacancies.

## 1. Statement

Take a local limit of the strictly filled global optimizers in [PROOF.md](PROOF.md) that is completely saturated in the closed half-plane with its original wall. This holds almost surely by [SATURATION.md](SATURATION.md). Use the frame
```math
 W_i=(i+1/2,-a),\quad X_i=(i,0),\quad Y_i=(i-u,h),\quad
 a=\sqrt3/2,\quad h=\sqrt{1-u^2},\quad |u|<1/2,\quad i\in\mathbb Z.
```
All $`W_i`$ are present. A missing index in a specified row means that the exact displayed position is absent, irrespective of other points in its vicinity.

**Claim.** It is impossible that both lists $`X`$ and $`Y`$ have no two consecutive missing indices.

In particular suppose the first list has isolated missing indices, every occupied $`X_i`$ touches some site above it with the same relative horizontal offset, and that offset is strictly between the two equilateral values. This is impossible. Even for a first row consisting just of alternating occupied and missing tips, the exclusive upper contacts of [GAPS.md](GAPS.md) cannot all have a common offset. The claim does not assume periodicity of any list of missing indices.

## 2. A repair rule

Suppose $`P_i=(i,0)`$ are all present with no sites just above them below height $`a`$. Consider proposed positions $`Q_i=(i-u,h)`$, $`|u|\le1/2`$, $`h=\sqrt{1-u^2}`$. For this rule we take all upper sites to have height at least $`a`$, with any additional sites below the $`P_i`$ at height at most $`-a`$. Suppose there are no consecutive vacancies in $`Q`$ and the packing is completely saturated in a domain containing all the $`Q_i`$.

At every missing $`Q_i`$ there is a unique site in its open unit disk. Among all sites in the **closed** disk, the only others are $`Q_{i\pm1}`$ and possible contacts in the row $`P`$. To verify this, some site must be strictly within the disk by saturation, and no point at or below zero can be such a site. In coordinates about $`Q_i`$, an upper candidate $`(x,y)`$ in the closed disk other than $`Q_{i\pm1}`$ satisfies
```math
 0<r^2=x^2+y^2\le1,\qquad 2|x|\le r^2
```
by the two neighbours. The minimum allowed height above the $`P`$ row is a periodic function with Lipschitz constant $`1/\sqrt3`$, as in [WEDGES.md](WEDGES.md). Hence $`y\ge-|x|/\sqrt3`$. For $`y\le0`$ this would give $`2|x|\le(4/3)x^2`$, impossible since $`|x|\le1/2`$ and $`r>0`$. Thus $`y>0`$. The angle from vertical has sine at most $`r/2`$. Two such sites with one radius strictly below one have distance strictly below one, because for radii $`r,s\in(0,1]`$ and angle at most $`\pi/3`$ the squared distance is at most $`r^2+s^2-rs<1`$ unless $`r=s=1`$. This proves the assertions.

Each substitute has $`|x|<1/2`$ and $`0<y<1`$. Substitutes in distinct open disks are different since the disks have centres separated by at least two. Replace them all by the proposed positions, omitting no other point. This preserves separation, by the open-disk count and the prescribed spacings. Any finite family of repairs preserves complete saturation since it has zero net count. So does the simultaneous infinite repair, since only finitely many changes need be made to implement a putative finite improvement and fix its entire one-neighbourhood.

After repair every remaining upper site outside the new row has height at least $`h+a`$. Indeed projection within a half unit of a new site requires vertical difference at least $`a`$, and height below $`h-a`$ is impossible. At each formerly missing index, the new point is strictly farther than one from every higher site. This uses uniqueness in the closed disk before repair. The repair itself is weak and has not been claimed to carry to the finite polygons.

## 3. Applying the rule twice

By reflection we may take $`0\le u<1/2`$. First use the rule with bottom row $`W`$ and proposed positions $`X`$, at equilateral offset. All original non-wall sites have height at least zero. Neither an occupied $`Y_i`$ nor any other point of that list can be the substitute of an $`X`$ slot because its distance to every proposed $`X_j`$ is at least one. Indeed if $`X_i`$ is missing, $`Y_i`$ must also be missing by strictness to higher sites after repair at $`i`$. Now the rule with bottom $`X`$ applies to $`Y`$. Write $`M`$ for its set of missing indices. The two repairs give the full $`X`$ and $`Y`$ rows, and above them a fixed set $`Z`$ of sites at height at least $`h+a`$. For $`i\in M`$ these sites are all at distance greater than one from $`Y_i`$. Outside $`M`$, the $`X_i`$ and $`Y_i`$ positions were both present originally.

If $`M`$ is empty the offset row exclusion with one lower layer of [TRANSFER.md](TRANSFER.md) applies immediately. Otherwise take a missing index as zero. The position $`(-1/2-u,h+a)`$ cannot belong to $`Z`$, since it would touch $`Y_0`$. This is exactly the missing upper position required for the end construction in that note, with $`r=m=1`$.

## 4. Transfer of the endpoint

Apply the end construction of the transfer note to the repaired rows, taking $`b=1/2-u`$ and $`H=h-a`$. Its leftmost index $`l<0`$ may be taken arbitrarily negative subject to a sufficiently long ramp. Choose $`l`$ so that $`l-1\notin M`$. Increasing the zero-parameter buffer if needed suffices. Also $`1\notin M`$. In the notation here the construction repositions $`X_i,Y_i`$ for $`l\le i\le0`$, and $`W_i`$ for $`l\le i\le-1`$. Each changed site in the resulting endpoint is strictly separated from every other site. In particular $`X_0`$ has positive vertical deviation and $`Y_0`$ finishes at $`(-1/2,a+\gamma)`$ with $`\gamma>0`$ small. The top gap at that position follows from the missing site of §3. All $`W_i`$ that move rise strictly above the original wall.

For the actual limit, implement only the repairs with indices in $`[l,0]`$ as part of this one replacement, sending those sites directly to the just constructed endpoint. Counts balance in each row and there is no overlap of the substituted labels by §3. To check interference from outside, the immediate indices $`l-1`$ and $`1`$ are original positions in both rows. Any more distant first-row substitute is within a horizontal half unit of its index. A second-row substitute is within a horizontal half unit of its index minus $`u`$. The changed positions in these rows have abscissas in $`[l-1/2,1/2]`$. On the left the outside substitutes at indices $`\le l-2`$ have abscissas strictly below $`l-3/2`$. On the right those at indices $`\ge2`$ have abscissas strictly above $`3/2-u`$, which by itself requires one extra check. The rightmost changed second-row site has abscissa $`-1/2`$. The rightmost changed first-row site has abscissa zero since its tangential deviation vanishes at zero. The rightmost changed wall site has abscissa less than zero (its terminal tangential shift is zero). Every relevant horizontal gap is therefore strictly above one. For the same check on the left, the moved wall abscissas are at least $`l+1/2`$. All unmoved original pairs are allowed to keep their limiting equalities.

Thus the endpoint uses precisely as many sites as it changes in the original limit and opens every affected distance strictly. It transfers by the finite replacement principle of the transfer note, contradicting global optimality. No convergence rate of the wall or interior was used.
