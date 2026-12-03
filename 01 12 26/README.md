# Week 3 – ML/AI Fundamentals and Decision Framework

## Project Overview

This project covers fundamental Machine Learning concepts, including supervised learning, unsupervised learning, classification, clustering, regression metrics, and model evaluation.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Jupyter Notebook

## Project Structure

```text
week3-assessment/
│
├── ML_AI_Fundamentals.ipynb
├── Regression_Metrics.ipynb
├── README.md
└── venv/
```

## Task 1 – Classification and Clustering

### Dataset
- Iris dataset
- 150 samples
- 4 input features
- 3 flower species

### Supervised Learning – Logistic Regression

- Train-test split: 80/20
- Accuracy: 96.67%
- Macro F1 Score: 96.66%

### Unsupervised Learning – K-Means

- Number of clusters: 3
- Cluster 0: 62 samples
- Cluster 1: 50 samples
- Cluster 2: 38 samples

K-Means successfully grouped all Setosa flowers into one cluster, while some Versicolor and Virginica flowers were mixed.

## Task 2 – Regression Metrics

### Dataset
- Diabetes dataset
- 442 samples
- 10 input features

### Models
1. Baseline Model (Mean Prediction)
2. Linear Regression

### Model Comparison

| Model | MAE | RMSE | R2 |
|---|---:|---:|---:|
| Baseline | 64.01 | 73.22 | N/A |
| Linear Regression | 42.79 | 53.85 | 0.453 |

Linear Regression performed better than the baseline model, achieving lower MAE and RMSE values.

## Bonus – ROC AUC and ROC Curve

### Binary Classification
- Positive class: Setosa
- Negative class: Versicolor and Virginica
- Algorithm: Logistic Regression
- ROC AUC Score: 1.00

The ROC curve demonstrated excellent class separation on the test dataset.

## Key Learning Outcomes

- Understanding supervised and unsupervised learning.
- Training classification models using Logistic Regression.
- Performing clustering using K-Means.
- Evaluating classification models using Accuracy and F1 Score.
- Evaluating regression models using MAE, RMSE, and R-squared.
- Comparing ML models against a baseline.
- Understanding ROC curves and AUC scores.

## Conclusion

This assessment provided practical experience with fundamental Machine Learning algorithms and evaluation techniques using Python and Scikit-learn.