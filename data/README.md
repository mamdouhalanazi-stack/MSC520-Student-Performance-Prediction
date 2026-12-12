# Dataset access and provenance
Dataset: Student Performance, UCI Machine Learning Repository, Paulo Cortez (2008).
Source: https://archive.ics.uci.edu/dataset/320/student+performance
DOI: https://doi.org/10.24432/C5TG7T
License: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/

Original research: P. Cortez and A. M. G. Silva, “Using data mining to predict secondary school student performance,” FUBUTEC, 2008.

The mathematics CSV (`student-mat.csv`) has 395 rows and 33 original columns. The project uses a binary derivative, Target = 1 if G3 < 10, otherwise 0. The original file is not distributed here because student-level attributes should be handled carefully, notwithstanding its public research license.

## Access instructions
1. Open the UCI dataset link and download the source archive.
2. Extract the mathematics file named `student-mat.csv` (some downloads may contain a nested student.zip).
3. For local execution, place the unchanged file at `data/student-mat.csv`. Preserve the row order.
4. For Kaggle, create/attach a private input dataset containing this file, and ensure there is exactly one match named student-mat.csv. The original run used the Kaggle dataset named Student Performance – Mathematics, path `/kaggle/input/datasets/mamdouhalanazi/student-performance-mathematics/student-mat.csv`.
5. Run the notebook; confirm shape (395, 33), zero detected missing/duplicate rows, and 130 at-risk labels, before proceeding.

Only aggregate results and row indices for reproducibility are included in results/. Do not upload new confidential student records or identifying details..>
