# Numbered exhibits

**Data Science with Python** · Felix Larry Essilfie, PhD · First edition · MetricScholar Press

These 34 directories follow the section and exhibit numbering of the textbook. The public crosswalk gives each of the 183 objects a stable type-qualified ID, its printed section, inputs or assumptions, related code, output, verification method and digest. Table 10.1 and Equation 10.1, for example, retain different IDs.

There are 76 numbered equations, 44 tables, 14 figures and 49 executable listings. Tables preserve printed row labels, symbols, group definitions and precision. Each SVG contains a title and descriptive text for screen readers. Fifteen numerical CSVs accompany the 14 figures because Figure 8.1 contains two distinct panels. The chart-data generator returns numerical coordinates in the observation units, with a sampling grid for continuous curves.

## Chapter directories

| Chapter | Exhibits |
|---|---:|
| [1. Introduction to Data Science, Statistical Reasoning, and the Python Research Ecosystem](ch01/index.md) | 4 |
| [2. Python Programming Fundamentals for Scientific Research](ch02/index.md) | 4 |
| [3. Advanced Python Programming and Research Software Engineering](ch03/index.md) | 3 |
| [4. NumPy, SciPy, Linear Algebra, and Numerical Computation](ch04/index.md) | 6 |
| [5. Data Structures, pandas, and Advanced Data Manipulation](ch05/index.md) | 4 |
| [6. Data Acquisition, Databases, SQL, and Reproducible Data Pipelines](ch06/index.md) | 4 |
| [7. Data Cleaning, Missingness, Measurement Error, and Quality Assurance](ch07/index.md) | 6 |
| [8. Exploratory Data Analysis and Publication-Quality Statistical Visualization](ch08/index.md) | 6 |
| [9. Probability Theory, Random Variables, and Statistical Distributions](ch09/index.md) | 7 |
| [10. Sampling Theory, Estimation, and Sampling Distributions](ch10/index.md) | 8 |
| [11. Hypothesis Testing, Effect Sizes, Statistical Power, and Multiple Comparisons](ch11/index.md) | 5 |
| [12. Bayesian Statistical Foundations and Computational Simulation](ch12/index.md) | 6 |
| [13. Linear Regression, Matrix Estimation, and Statistical Diagnostics](ch13/index.md) | 14 |
| [14. Generalized Linear Models, Classification Inference, and Count Data](ch14/index.md) | 5 |
| [15. Causal Inference, Experimental Design, and Policy Impact Evaluation](ch15/index.md) | 7 |
| [16. Time-Series Analysis, Forecasting, and Model Evaluation](ch16/index.md) | 4 |
| [17. Statistical Learning Theory and the Machine-Learning Workflow](ch17/index.md) | 4 |
| [18. Feature Engineering, Preprocessing Pipelines, and Data Leakage Prevention](ch18/index.md) | 3 |
| [19. Regularized Regression, Model Selection, and Hyperparameter Optimization](ch19/index.md) | 4 |
| [20. Decision Trees, Random Forests, Gradient Boosting, and Ensemble Learning](ch20/index.md) | 6 |
| [21. Classification, Imbalanced Data, Probability Calibration, and Decision Thresholds](ch21/index.md) | 7 |
| [22. Unsupervised Learning, Clustering, and Dimensionality Reduction](ch22/index.md) | 5 |
| [23. Neural Networks, Deep Learning, and Contemporary Python Frameworks](ch23/index.md) | 8 |
| [24. Explainable AI, Algorithmic Fairness, Model Reliability, and Responsible Machine Learning](ch24/index.md) | 5 |
| [25. Python Data Science for Economic Research and Development Economics](ch25/index.md) | 7 |
| [26. Data Science Applications in Finance, Banking, and Investment Analysis](ch26/index.md) | 4 |
| [27. Public Health, Epidemiology, and Health Economics Applications](ch27/index.md) | 4 |
| [28. Agricultural Economics, Food Security, and Rural Development Applications](ch28/index.md) | 5 |
| [29. Business Analytics, Customer Intelligence, and Commercial Decision-Making](ch29/index.md) | 6 |
| [30. Public Policy, Social Protection, and Programme Evaluation](ch30/index.md) | 5 |
| [31. Reproducible Research Architecture and Version-Controlled Python Projects](ch31/index.md) | 3 |
| [32. Automated Testing, Model Validation, Continuous Integration, and Computational Quality Assurance](ch32/index.md) | 4 |
| [33. Quarto, Jupyter, Scientific Reporting, and Research Publication](ch33/index.md) | 4 |
| [34. Complete End-to-End Data Science Project and Professional Deployment Framework](ch34/index.md) | 6 |

## Reproduce and interpret

[Full exhibit crosswalk](../../reproducibility/exhibits.csv) · [Source references](sources.csv) · [Rights and source register](../../data/metadata/source-rights.csv) · [Companion licence](../../LICENSE)

Use the edition’s locked Python environment. Run the following commands from the extracted companion root. The first checks local evidence and content hashes, the second runs all numbered listings, the third rebuilds numerical chart series in a fresh directory, and the fourth recomputes eight small printed tables to their displayed precision.

~~~sh
python scripts/check_exhibits.py
python scripts/run_chapter.py --all
python scripts/chart_data.py --output build/chart-data
python scripts/check_teaching_tables.py
~~~

For a figure, open its numbered SVG and chart-data CSV together. The chart-data files supply full numerical series, while the SVG preserves the edition artwork and display scale. For text descriptions, open [equation readings](../../reproducibility/equation-readings.csv). A TeX expression uses the notation and assumptions of its corresponding section. A listing transcript is the edition’s captured standard output with a final line ending. A table CSV reproduces the printed cells, including grouped values and annotations. Its related code may implement one component. Use the supporting-output field and the source note for a full table or a particular subset.

For the Chapter 29 tables, running scripts/rebuild_ch29_sources.py RETAIL_ARCHIVE BANK_ARCHIVE OUTPUT_DIRECTORY rebuilds the aggregate tables from the original UCI source archives. The script requires both archives. The chapter uses the first 80% of chronological bank records for training, the final 20% for evaluation, and a contact list of 823. The comparative account balances represent an assumed return of £20 per subscription.

The Ghana national poverty result is a published GSS benchmark. The Nigerian phone-survey counts are unweighted item margins by round. The Ghana LEAP 1000 chart uses four published group means from Table 4.4.1 (printed p. 57) and preserves their real-price basis. Its arithmetic difference and the evaluation’s adjusted effect have different definitions. Rights and reuse conditions for third-party material remain with the credited sources.
