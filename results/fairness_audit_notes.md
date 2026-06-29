# Fairness Audit Notes

## Protocol

- **Model:** Random Forest (class-weighted), hold-out split (70/30, stratified)
- **Purpose:** Descriptive subgroup performance audit only — not a deployment fairness certification
- **Minimum cell size:** MIN_CELL = 30

## Variables audited

`gender`, `age_band`, `metro_regional`, `caregiving_proxy`

## Metrics reported

Macro F1, balanced accuracy, per-class recall (Same / Less / More).

## Included subgroups

- gender=Female (n=237)
- gender=Male (n=217)
- age_band=35-44 (n=131)
- age_band=45-54 (n=90)
- age_band=55+ (n=101)
- age_band=<=34 (n=132)
- metro_regional=Metro (n=346)
- metro_regional=Regional (n=108)
- caregiving_proxy=0 (n=133)
- caregiving_proxy=1 (n=321)

## Excluded subgroups


## Disclaimer

These results describe model behaviour on self-reported survey outcomes in a convenience sample. They must not be interpreted as evidence of equitable treatment or suitability for HR decision-making.
