# Short Abstract Option (≤200 words)

For short-communication or research-note targets only. **Do not replace** the main abstract unless a journal requires a shorter version.

---

Organizations use employee surveys to inform remote and hybrid-work policy, but it is unclear whether self-reported productivity items support reliable class-balanced prediction under standard people-analytics methods. Using the public NSW Remote Working Survey 2021 ($N=1{,}512$), we benchmark classifiers under multiple imbalance-handling protocols with 5×5 repeated stratified cross-validation and fixed model specifications. The outcome is self-reported perceived productivity (same, less, or more productive when working remotely), not objective output.

Under the class-weighted protocol, Random Forest, CatBoost, and LightGBM form a leading cluster with overlapping confidence intervals (macro F1 ≈ 0.51–0.52); rankings should not be interpreted as decisive. Headline accuracy favors majority-class prediction (KNN accuracy 65.3% vs. macro F1 0.43). Feature-block ablation and common-method diagnostics indicate disproportionate affective signal (well-being block macro F1 0.485 vs. full model 0.522). Resampling does not materially change this conclusion.

The contribution is a responsible evaluation framework: report class-balanced metrics, audit construct validity, disclose validation limits, and do not use such models for individual employee evaluation, return-to-office enforcement, or surveillance.

**Word count:** ~175 words
