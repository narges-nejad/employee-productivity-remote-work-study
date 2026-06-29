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

## Harman / PCA diagnostic (exploratory)
- PC1 eigenvalue: 4.0584
- PC1 variance (%): 25.35%
- Cumulative PC1–PC3 variance (%): 48.28%

*Caveat: Harman's test and single-factor PCA are limited and not definitive for CMV.*

## Marker-variable associations

           marker  cramers_v_with_outcome  n_categories
   metro_regional                  0.0579             2
organisation_size                  0.0813             5

## Feature-block ablation (macro F1, class-weighted RF)

                 block  n_features  macro_f1_mean  macro_f1_std  macro_f1_ci_low  macro_f1_ci_high  balanced_accuracy_mean  balanced_accuracy_std  balanced_accuracy_ci_low  balanced_accuracy_ci_high  n_folds
        work_structure           5         0.4025        0.0232           0.3934            0.4110                  0.4195                 0.0259                    0.4090                     0.4298       25
           job_context           2         0.2349        0.0286           0.2237            0.2453                  0.3448                 0.0232                    0.3360                     0.3530       25
           org_support           3         0.3558        0.0253           0.3455            0.3656                  0.3794                 0.0284                    0.3684                     0.3905       25
autonomy_collaboration           3         0.3678        0.0236           0.3591            0.3766                  0.3922                 0.0253                    0.3828                     0.4017       25
             wellbeing           3         0.4847        0.0235           0.4743            0.4941                  0.5077                 0.0282                    0.4954                     0.5188       25
  all_except_wellbeing          13         0.4379        0.0277           0.4274            0.4495                  0.4433                 0.0283                    0.4322                     0.4546       25
               full_16          16         0.5216        0.0294           0.5099            0.5332                  0.5270                 0.0310                    0.5145                     0.5395       25

## Incremental block analysis

                  step  n_features  macro_f1_mean  macro_f1_std  macro_f1_ci_low  macro_f1_ci_high  balanced_accuracy_mean  balanced_accuracy_std  balanced_accuracy_ci_low  balanced_accuracy_ci_high
        work_structure           5         0.4025        0.0232           0.3934            0.4110                  0.4195                 0.0259                    0.4090                     0.4298
           job_context           7         0.3964        0.0200           0.3888            0.4042                  0.4149                 0.0240                    0.4053                     0.4246
           org_support          10         0.4173        0.0218           0.4089            0.4252                  0.4251                 0.0225                    0.4158                     0.4334
autonomy_collaboration          13         0.4354        0.0303           0.4242            0.4479                  0.4400                 0.0302                    0.4289                     0.4522
             wellbeing          16         0.5216        0.0285           0.5096            0.5334                  0.5275                 0.0304                    0.5153                     0.5403