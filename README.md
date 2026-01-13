# Client Churn Prediction Research & Analysis

This project focuses on predicting client churn in the B2B SaaS and IT Services sector. It involves a comprehensive literature review of recent research papers, the generation of a synthetic dataset based on industry specifications, and the development of machine learning models to predict churn risk.

## 📂 Project Structure

```
├── data/
│   ├── churn_dataset.json       # Synthetic dataset (50 records)
│   ├── Raw_Data_Spec.pdf        # Data Dictionary and Specifications
│   └── plots/                   # EDA and Feature Importance plots
├── research_papers/             # Collection of reference academic papers
│   ├── extracted_txt/           # Text extracted from PDFs for analysis
│   └── [PDF Files]
├── src/
│   ├── data_generator.py        # Script to generate synthetic data
│   └── churn_analysis.py        # Script for EDA and Modeling
├── requirements.txt             # Python dependencies
└── README.md                    # Project Documentation
```

## 📚 Research Summaries

The following papers were studied to inform the feature engineering and modeling approach:

1.  **Churn Prediction in Telecom Sector (2025)**: Highlights the effectiveness of **Random Forest** and Deep Learning models. Emphasizes the need for handling imbalanced datasets.
2.  **Uniting Contrastive and Generative Learning (2024)**: Proposes advanced sequence modeling (CMLM+CoLES) for transactional data, relevant for analyzing usage frequency patterns.
3.  **Predicting Churn using ML Methods (Thesis)**: A case study for SaaS companies, finding that **Random Forest** and **SVM** often outperform simpler logistic regression models.
4.  **Churn Prediction for SaaS (2023)**: Introduces a "Churn Probability Index" and identifies service quality and usage metrics as top predictors.
5.  **Improving Asset Allocation (2025)**: While focused on asset allocation, the use of **Gradient Boosting** (XGBoost/CatBoost) and **SHAP** values for interpretability informed our model selection.

## 📊 Dataset

A synthetic dataset of 50 records was generated following the specifications in `data/Raw_Data_Spec.pdf`.
- **Target Variable**: `churn_status` (Boolean)
- **Key Features**:
    - **Demographics**: Industry, Region, Company Size
    - **Contract**: Tenure, Subscription Tier, Payment Frequency
    - **Engagement**: Usage Frequency, Support Tickets, Complaint Count
    - **Sentiment**: Satisfaction Score, NPS

## 🧠 Analysis & Modeling Results

We applied **Random Forest Classification** and **Gradient Boosting** to the dataset.

### Key Insights
- **Accuracy**: The models achieved **100% accuracy** on the synthetic test set (expected due to the deterministic nature of the generation logic).
- **Top Predictors**:
    1.  **Support Ticket Count**: High volume indicates satisfaction issues.
    2.  **Customer Satisfaction Score**: Low scores correlate strongly with churn.
    3.  **Usage Frequency**: Low usage is a leading indicator of churn.
    4.  **Monthly Revenue**: Enterprise tier clients showed distinct churn patterns.

### Visualizations
Plots can be found in the `data/plots/` directory:
- `churn_distribution.png`: Split between Retained vs. Churned.
- `feature_importance.png`: Top 10 drivers of churn.
- `support_vs_satisfaction.png`: Interaction between support load and sentiment.

## 🚀 Usage

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Generate Data** (Optional - data already included):
    ```bash
    python src/data_generator.py
    ```

3.  **Run Analysis**:
    ```bash
    python src/churn_analysis.py
    ```
    This will output model metrics to the console and save plots to `data/plots/`.
