# Alternative Outcome Sanity Checks

## Signed productivity score by class

| Class | Label | Mean score |
|---:|---|---:|
| 0 | Same | 0.0000 |
| 1 | Less | -0.2259 |
| 2 | More | 0.3224 |

- Monotonic ordering (Less < Same < More): **PASS**
- Score range: **-0.500 to 0.500** (expected −0.50 to +0.50)
- Spearman(class, signed score): **0.7825** (expected > 0)

## Interpretation

After fixing index alignment in regression correlations, Spearman ρ should be positive and consistent with positive R². Weak rank correlation despite modest R² can occur when predictions compress toward the mean while still capturing variance.
