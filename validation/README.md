# Independent result checks

The unmodified original Kaggle execution and exports remain in notebooks/ and results/. These supplementary checks do not tune, retrain or replace the original model results.

- `validate_results.py`: checks all nine original metric rows against confusion counts, the original split, grid candidate counts, model configurations and figure count using only the Python standard library.
- `original_validation.txt`: actual output from that check.
- `confidence_intervals.csv`: calculated Wilson two-sided 95% intervals for accuracy and recall across the nine test rows (proportions on 0–1 scale). The best model C RF accuracy interval is based on 72/79 observations; recall on 23/26 positive cases. These descriptive sampling intervals do not quantify variability from retraining or establish statistical superiority.
- `run_portable.py`: optional non-interactive execution of the portable notebook's code cells in sequence, with the installed dependencies and a separate output directory.

Run from the repository root:
```bash
python validation/validate_results.py
python validation/run_portable.py
python validation/validate_results.py generated_outputs/results
```
Check whether partitions and metrics agree with the Kaggle originals. Dependency versions and numerical/runtime variation can affect results. Do not overwrite results/.

## Actual independent execution
All 35 code cells completed in 6.4 minutes with the original UCI CSV. Exact partition match: yes. All-five-metric match: 8/9. Maximum absolute F1 difference: 0.94 pp. A different software environment was used; original Kaggle results remain frozen. See the independent summary, metrics, environment and comparison files.
The portable notebook has a revised introductory status note; its code cells and the original executed Kaggle notebook are unchanged.
