# Review protocol for 1808.05695v1

Public edition of the original decision rules, with scope qualifications in EVIDENCE.md. The original fingerprints, revisions and dates are in [SOURCES.json](SOURCES.json). The numbered checks describe the initial analysis. They do not define the later sensitivity tests or the scope of the offline replay. S0 denotes a minor issue and S1 a local review flag. R means a match, W a weaker match and M a miss. A denotes the first implementation and B the independent one.

See [the numerical conventions](conventions.json). The convention file uses dataset names in place of local paths. The original conventions and control records are fingerprinted for provenance.

## Original decision rules

~~~text
C3: under a reading the model accounts for the range if in every Table S1 panel span_mod/span_obs lies in [0.8, 1.25], Spearman(u_obs, u_mod) >= 0.8 and at least 80 % of galaxies have |pull| <= 2. Holds under no reading: S0 candidate. Fails in two or more panels under every MS-best reading with E2: S1 review flag, conditional on A's reconstruction of the model. C4: R within 3 % (Vmax, rmax), max(0.05, 10 %) (chi2/dof), 0.03 (-alpha); W within 10 %, max(0.10, 25 %), 0.10; else M; a column is reproduced under a reading if at least 90 % of galaxies are R. Printed numbers not reproduced under any reading: S0 candidates. C5: 5 % relative for arithmetic; fractions exact from the table.
~~~

## Current scope

Compare rotation speed ranges and reconstruct peak quantities using the spherical approximation. See [evidence and limitations](EVIDENCE.md) for subsequent checks. The packaged script verifies selected arithmetic on saved inputs only.
