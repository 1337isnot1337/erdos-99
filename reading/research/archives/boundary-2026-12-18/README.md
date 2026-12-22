> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/README.md) · source SHA-256 `7fc83c179b20fdbfe71ab9f2f8398387d8b93b2ee7d9f5e36c3f46a9950afdd2`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Boundary rows and forces in the minimum-diameter packing problem

**Archived research · partially reviewed · Level I open.** These notes ask what a boundary row of a large optimal packing would have to look like if the packing contained no unit equilateral triangle. They preserve work from 18 December 2026. The last note ends at a restriction on a lattice direction. The [arithmetic follow-up](RESONANCE.md) explains why that restriction leaves possible directions.

The [original problem](../../../docs/problem/statement.md) quantifies over every sufficiently large cardinality and every global minimizer of the diameter among planar sets of that size with separation at least one. No note here establishes that assertion or gives an infinite family of exact counterexamples. The [theorem state](../../../docs/STATE.md) is unchanged. No statement from this directory is an accepted prerequisite.

## A way through the notes

The [index](INDEX.md) lists every note with its companion computations. The hypotheses change between notes. Read them before carrying a conclusion to the next step.

| Question | Start here | What remains to check |
| --- | --- | --- |
| How do reflections at hull vertices constrain the first row? | [Curvature and blockers](PROOF.md), [missing positions](GAPS.md), [long gaps](WEDGES.md) | The initial polygon has unit sides, small turns and strict distances to every interior point. Justifying this reduction for the original problem requires the cited external work. A complete first row imposes a further condition. |
| Can a long arc of almost aligned layers persist? | [Cyclic arrays](CYCLIC.md), [arcs](ARC.md), [stopping the shift](STOP.md), [varying phases](POLY.md) | The last claim allows cumulative phase variation of order $`m^{1.003}`$ under the other hypotheses. Establishing those layer and error bounds in a source packing is a separate problem. |
| How much population does a boundary cost? | [Perimeter estimate](BOUND.md), [limitation of the triangle method](ANGULAR.md), [orientation changes](GRAINS.md) | The proposed perimeter coefficient of 0.359 is too large for the comparison with known constructions. A check of interval arithmetic cannot establish the geometric reduction. |
| What could a typical flat limit look like? | [Capacity increments](INCREMENT.md), [saturation](SATURATION.md), [the lattice at infinity](TAIL.md), [rays](RAYS.md), [strip phases](PHASESTRIP.md) | Approximation in a strip does not give a semi-infinite string of exact contacts. The limit law and any transfer back to finite minimizers require proof. |
| What would a boundary force imply? | [Pressure](PRESSURE.md), [fan](FAN.md), [exit directions](EXIT.md), [side obstruction](SIDE.md), [moments](MOMENT.md), [one ray](RAYCUT.md) | Check stationarity, the force bounds, the exact anchors, and the passage from expectations to statements about each loading. The moment estimate alone supplies no exact ray. |

## The unfinished argument

[RAYCUT](RAYCUT.md) considers a stationary tilted limit with a highest complete unit row. It assumes a triangular lattice at infinity with no positive integer horizontal period. It also assumes an exact infinite ray of consecutive lattice sites and a nonnegative equilibrium off the wall with positive finite reaction and the uniform cut bound in [FAN](FAN.md).

The proposed argument cancels edge weights across two distant cuts, allowing signed weights in the resulting finite strip. A polynomial length estimate would then force the wall resultant to be orthogonal to the continuous phase translations. Under the additional identification of the resultant with the ray direction, the horizontal component of the unit ray would have to be rational. The example with component one third in [RESONANCE](RESONANCE.md) passes this arithmetic condition while having no integer horizontal period. It is an orientation, with no claim of a realizing packing.

A useful next review is to reconstruct the passage from stationary loadings to the two cuts in sections 4–6 of [RAYCUT](RAYCUT.md). In particular, check summability over all source indices, the conditional phase law after choosing the highest row, and the uniform approximation needed for every truncation. Stop if one of those steps needs a stronger hypothesis. Even if all three pass, the exact-ray assumption and the rational case remain.

## Reproduction and scope

Run the commands in this directory in a fresh checkout. The Python programs use the standard library and should run with assertions enabled. Some use floating-point experiments or synthetic data. Others check exact integer or rational identities. Each program and its note specify the scope. [SOURCE.tsv](../../../../research/archives/boundary-2026-12-18/SOURCE.tsv) pins the 149 historical inputs and their published counterparts. [Replay notes](REPLAY.md) distinguish inherited evidence from the new checks.

```sh
python3 -I -B resonance_check.py
python3 -I -B verify_angular.py
python3 -I -B phase_check.py
g++ -std=c++20 -O3 -Wall -Wextra -Wconversion -Werror verify_bound.cpp -o verify_bound
./verify_bound
```

The computational checks can detect errors in a formula or its implementation. They do not certify all theorems in these drafts. The statements and proofs still require independent review before anyone uses them in a canonical argument.

## Sources and credit

The starting snapshot was [e5ca7c8](https://github.com/1337isnot1337/erdos-99/tree/e5ca7c87d9d48bb0ccc9a7ff820f5ce2fefc6902). The intake base is [3d13566](https://github.com/1337isnot1337/erdos-99/tree/3d13566cf4cb810f4d4d2e78e1dc19575b67d036). Both record state `2026-10-15.publication.2`, priority revision `public-frontier.3` and catalogue revision `public-frontier.9`. Targets A, B and C-II remain open. This archive changes no route, manifest, certificate or automatic entry point.

The notes cite [Vasily Psykovsky’s structural reduction](https://doi.org/10.5281/zenodo.25114621) and its [first](https://doi.org/10.5281/zenodo.25085872) and [second](https://doi.org/10.5281/zenodo.25087848) predecessors. Other starting points were [Bruhder101’s reduction and paths](https://github.com/Bruhder101/erdos-99-partial-results/tree/535ca0edd22863b16845c8fc3262f4f07e564506), [Mikarmk’s packing estimates](https://github.com/Mikarmk/erdos-99-one-third-bound/tree/c02217a1aeef8d8ccfd413c21681e8090a812a09) and the [factory-ahmet-demirbas reduction](https://github.com/factory-ahmet-demirbas/erdos99-reduction/tree/6ac62e9246e8433fd5cec887b956282201c992be). The [problem discussion](https://www.erdosproblems.com/forum/thread/99) supplies context. Check the relevant version and hypotheses before importing an external result.

<details>
<summary>Citation and authorship</summary>

OpenAI Codex prepared the arguments and computations with Cinna Davis. Codex also reconstructed the archive, ran the checks and wrote the arithmetic follow-up. If you use these notes, please cite [itsdavis.com](https://itsdavis.com/) and the [specific note or program](https://github.com/1337isnot1337/erdos-99/tree/main/research/archives/boundary-2026-12-18) at the revision you used. Credit OpenAI Codex and Cinna Davis for the notes and the original authors for their results. For author background, see Cinna Davis on [GitHub](https://github.com/1337isnot1337) or [X](https://x.com/1337isnot1337).

</details>
