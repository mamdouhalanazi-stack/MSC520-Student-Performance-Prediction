# Predicting Students at Risk of Academic Failure
### Random Forest and Neural Networks across three prediction stages

**MSC 520 – Artificial Intelligence, Fall 2026**  
Fahad Bin Sultan University, College of Computing  
Student: MAMDOUH ZAYED ALANAZI (202514043)  
Instructor: Dr. Mohammad A. Mezher

## Research question and contribution
Can supervised learning identify students at risk of failing mathematics, and how does performance change when earlier assessment grades are available? The work compares Random Forest (RF) and a multilayer perceptron (MLP) with a majority-class dummy baseline on three nested feature sets. The positive class is G3 < 10. The analysis includes test errors, overfitting, permutation importance and a gender subgroup audit. It is a research prototype for decision support, not a validated automated educational decision system.

## Repository structure
- `notebooks/msc520_kaggle_executed.ipynb`: unchanged executed Kaggle Version 1 (34 code cells; evidence of successful execution).
- `notebooks/msc520_student_performance.ipynb`: organized, configurable-path copy; all 35 code cells independently executed successfully.
- `data/README.md`: dataset provenance, licensing and access steps.
- `results/`: original 21-file output archive's results directory (metrics, configurations, partition, and ten figures).
- `validation/`: reproducible metric checks, Wilson intervals and optional portable-code runner.
- `requirements.txt`: exact package versions observed in Kaggle.
- `report/MSC520_Technical_Report.pdf`: technical report.
- `slides/MSC520_Presentation.pptx`: presentation.
- `AI_ASSISTANCE.md`: disclosure and attribution.
- `.gitignore`: excludes local data, caches and regenerated outputs.

## Data and setup
Obtain the mathematics file **student-mat.csv** using [data/README.md](data/README.md). Do not use student-por.csv. Preserve the original row order. The verified Kaggle run used Python 3.13.18 and a CPU environment with four logical CPUs; no GPU was required. See `results/reproducibility.json`.

### Kaggle (verified execution route)
1. Open [the original notebook](https://www.kaggle.com/code/mamdouhalanazi/msc520-student-performance-prediction) using the owner's authorized account, or import the executed notebook into your Kaggle account.
2. Attach a dataset containing exactly one mathematics CSV named `student-mat.csv` (available from UCI; see data instructions).
3. Select CPU, run all cells from the beginning, and inspect the output directory `/kaggle/working`. Version 1 completed successfully in approximately 10 minutes in the original environment.
4. Expected archive: `MSC520_Experimental_Results.zip`, with 21 files; `ZIP integrity: PASS`.

### Local reproduction (portable code cells independently run in a second environment)
Download the repository, open a terminal in its root and place the original CSV in `data/student-mat.csv`. Use a Python version compatible with the pinned packages (the original used 3.13.18; 3.12 can be considered for local dependency compatibility). Create a virtual environment:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install jupyter ipykernel
jupyter notebook
```
Open `notebooks/msc520_student_performance.ipynb` and run all cells. Local results go to `generated_outputs/`. For automation, with the notebook kernel installed:
```bash
jupyter nbconvert --to notebook --execute notebooks/msc520_student_performance.ipynb --output msc520_local_executed.ipynb --ExecutePreprocessor.timeout=1800
```
The portable notebook accepts environment variables `MSC520_DATA_DIR` and `MSC520_OUTPUT_DIR` for alternate directories. Do not replace the verified original outputs until you compare the regenerated metrics; minor numerical and runtime differences can occur across computing environments. The original executed notebook uses Kaggle-specific paths.

## Experimental protocol
395 rows: 265 pass, 130 at risk. Fixed stratified 80/20 partition (316/79); seed 42; same indices for all stages. A: 29 features, no G1/G2; B: 30 features including G1; C: 31 features including G1/G2. G3, Target and total absences are never model inputs. RF and MLP are tuned on training-only five-fold stratified CV using F1. Preprocessing is fitted in the pipeline; RF uses imputation and encoding, MLP also scales numerical data. The full search covers 207 candidates and 1,035 candidate-fold evaluations. The held-out test results are the primary performance evidence.

## Main independent test results (%)
| Stage | Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---:|---:|---:|---:|---:|
| A | Dummy | 67.09 | 0.00 | 0.00 | 0.00 | 50.00 |
| A | RF | 69.62 | 55.00 | 42.31 | 47.83 | 69.81 |
| A | MLP | 67.09 | 50.00 | 46.15 | 48.00 | 72.06 |
| B | Dummy | 67.09 | 0.00 | 0.00 | 0.00 | 50.00 |
| B | RF | 81.01 | 65.71 | 88.46 | 75.41 | 92.53 |
| B | MLP | 83.54 | 76.00 | 73.08 | 74.51 | 90.06 |
| C | Dummy | 67.09 | 0.00 | 0.00 | 0.00 | 50.00 |
| C | RF | 91.14 | 85.19 | 88.46 | 86.79 | 97.17 |
| C | MLP | 88.61 | 81.48 | 84.62 | 83.02 | 96.44 |

![F1 comparison](results/figures/f1_score_comparison.png)

Stage C is the strongest observed outcome, but is a later prediction after G2. Early-stage F1 remains near 48%. The initial grid-search score for MLP A was 46.88%; a convergence adjustment before testing gives final CV F1 45.10%. Test F1 is 48.00%. See `results/metrics.csv`, `results/cross_validation_results.csv` and `results/best_parameters.json` for full precision.

### Uncertainty and independent validation
Wilson 95% score intervals for the RF C model: accuracy 82.82–95.64% (72/79); recall 71.02–96.00% (23/26). See `validation/confidence_intervals.csv` and run `python validation/validate_results.py` to check all original results. The intervals refer to test-sample uncertainty, not external validation or differences between models.

The course concepts of learning and classification (Chapter 1) and optimization (Chapter 7) motivate the design; the report gives the corresponding lecture slide references.

Independent code-cell execution completed in 6.4 minutes (Python 3.12.16, scikit-learn 1.8.0); the 395 partition assignments matched exactly, and 8/9 rows matched all five metrics to numerical tolerance. Maximum F1 difference: 0.94 percentage points. See `validation/independent_run_summary.json` and `validation/independent_metric_comparison.csv`. This separate check did not replace the Kaggle evidence.

For an optional command-line portable run:
```bash
python validation/run_portable.py
python validation/validate_results.py generated_outputs/results
```

## Limitations and responsible use
The data comes from two Portuguese schools; generalization to other settings, including Saudi Arabia, is unverified. The early-stage availability of some questionnaire features is uncertain. The single test split and small subgroups do not establish statistical superiority or fairness. Use flags only to prioritize supportive human review; protect confidentiality, review sensitive attributes and seek institutional approval for operational deployment.

## Sources and attribution
- Cortez, P. (2008). *Student Performance* [Dataset]. UCI. https://doi.org/10.24432/C5TG7T (CC BY 4.0).
- Cortez, P., & Silva, A. M. G. (2008). *Using data mining to predict secondary school student performance*. FUBUTEC.
- López-Zambrano, J., Lara Torralbo, J. A., & Romero, C. (2021). Early prediction of student learning performance through data mining: A systematic review. https://doi.org/10.7334/psicothema2021.62
- Breiman, L. (2001). Random forests. https://doi.org/10.1023/A:1010933404324
- Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. https://doi.org/10.1038/323533a0
- Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. https://www.jmlr.org/papers/v12/pedregosa11a.html
- Yağcı, M. (2022). Educational data mining: prediction of students’ academic performance using machine learning algorithms. https://doi.org/10.1186/s40561-022-00192-z
- Alalawi, K., Athauda, R., & Chiong, R. (2023). Contextualizing the current state of research on the use of machine learning for student performance prediction: A systematic literature review. https://doi.org/10.1002/eng2.12699
- Ersozlu, Z., Taheri, S., & Koch, I. (2024). A review of machine learning methods used for educational data. https://doi.org/10.1007/s10639-024-12704-0
- Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. https://doi.org/10.2307/2276774
- Additional references in the technical report.

All results originate from the supplied Kaggle run. The educational dataset retains its original CC BY 4.0 license. See [AI_ASSISTANCE.md](AI_ASSISTANCE.md). No source-code license is granted by this package; the student may choose one if appropriate under university rules. The owner has chosen public read access for academic assessment. Visitors can view or download the materials; no external collaborators have been granted write access.
