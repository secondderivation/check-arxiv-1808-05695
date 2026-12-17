# Inner speeds of spiral galaxies | Evidence and limits

[Reviewed preprint 1808.05695v1](https://arxiv.org/abs/1808.05695v1) · [Journal record](https://doi.org/10.1103/physrevx.9.031020) · [Source versions, input URLs and checksums](SOURCES.json)

Only the spherical best-fit comparison at 2 kpc with an added 5% velocity term passes all four panels. The last two cover nine galaxies each. Peak radii pass for 120 of 135 against 122 required. Using 1.5% of the radius at 200 times critical density instead of the unspecified virial convention leaves a slope gap. In each version of the Hubble parameter 119 slopes are below print, with different memberships. Nine ratios exceed the default range but a wider test is documented. Four can be checked directly from the two tables. No sampler error follows. The first implementation stopped at catalogue parsing, then on a missing output key in the final check. Only the independent implementation completed that step. It omitted the requested inclusive disk fraction. The units mismatch is textual.

## Technical finding — not externally confirmed

The fitted acceleration scale is given in cm²/g. The relation requires units of acceleration, such as m/s². The same unit mismatch appears in the journal text.

The SPARC filenames in conventions.json identify the rotation curves and catalogue by basename. The spherical comparison does not reconstruct the published disk calculation.

## What the code checks

Inspect four peak to flat velocity ratios using Tables S1 and S2, and tally the two stored slope comparisons. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. Other comparisons are reported from the saved evidence. The review does not establish a change to the published physical conclusions.

[Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. The original thin-disk templates, exact slope prescription and fraction of disks in the specified mass to light range remain outside the checked scope.
