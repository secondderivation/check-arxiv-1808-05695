# Reconciling the Diversity and Uniformity of Galactic Rotation Curves with Self-Interacting Dark Matter

[1808.05695v1](https://arxiv.org/abs/1808.05695v1) · Review 0.1.0-rc1

**Partly reproduced.** A spherical approximation recovers the range of speeds at 2 kpc for 46 of 56 galaxies under one error convention.

**Limit:** Ten galaxies lack coverage at this radius. The spherical test cannot recover the original thin-disk figure, and most reconstructed density slopes miss.

## Checked scope

- Inner speeds of spiral galaxies · Compare rotation speed ranges and reconstruct peak quantities using the spherical approximation
- Technical finding — not externally confirmed · review-3 · Acceleration relation, Figure 2 discussion

Not checked: The original thin-disk templates, exact slope prescription and fraction of disks in the specified mass to light range

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Tables S1 and S2 — The selected 135 galaxies and 56 comparison speeds agree. The spherical model recovers all 135 peak speeds under the reference reading. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Figure 1 and Table S2 — Only 8 or 9 of 135 slopes meet tolerance using the radius proxy. The controlled thin-disk comparison remains untested. | independent\_implementation | unresolved / inconclusive | [EVIDENCE.md](EVIDENCE.md) |
| review-3: Acceleration relation, Figure 2 discussion — The fitted acceleration scale is given in cm²/g. The relation requires units of acceleration, such as m/s². The same unit mismatch appears in the journal text. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude conducted the initial review. Codex checked selected results separately before comparison and critique. Shared data and conventions limit independence. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Inspect four peak to flat velocity ratios using Tables S1 and S2, and tally the two stored slope comparisons. The full analysis and documentary observations are outside this replay.
