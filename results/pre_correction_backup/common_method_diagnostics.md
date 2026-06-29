# Common-Method and Construct-Overlap Diagnostics

## Bivariate: Feel_Better_Remote × productivity class
- Cramér's V: **0.3248**

productivity_class        0   1    2
Feel_Better_Remote_5pt              
1                         8  26   11
2                        27  54   41
3                       164  72  210
4                        82  40  373
5                        49  24  331

## Harman single-factor test (exploratory)
- First-factor eigenvalue: 4.0557
- Approximate % variance (first factor): 0.14%

*Caveat: Harman's test is limited and not definitive for CMV.*

## Marker-variable associations

           marker  cramers_v_with_outcome  n_categories
   metro_regional                  0.0579             2
organisation_size                  0.0813             5

## Feature-block ablation (macro F1)

                 block  n_features  macro_f1  balanced_accuracy
        work_structure           5    0.3910             0.4042
           job_context           2    0.2325             0.3463
           org_support           3    0.3300             0.3552
autonomy_collaboration           3    0.3625             0.3874
             wellbeing           3    0.4886             0.5151
  all_except_wellbeing          13    0.4405             0.4468
               full_16          16    0.5237             0.5287

## Incremental block analysis

                  step  n_features  macro_f1  balanced_accuracy
        work_structure           5    0.3910             0.4042
           job_context           7    0.3804             0.3908
           org_support          10    0.4069             0.4151
autonomy_collaboration          13    0.4268             0.4353
             wellbeing          16    0.5237             0.5299