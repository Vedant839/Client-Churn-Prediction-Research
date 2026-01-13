import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import os

# Create plots directory
os.makedirs("plots", exist_ok=True)

# Load Data
with open('churn_dataset.json', 'r') as f:
    data = json.load(f)

df = pd.json_normalize(data)

print("Data Loaded. Shape:", df.shape)
print(df['churn_status'].value_counts(normalize=True))

# EDA
plt.figure(figsize=(10, 6))
sns.countplot(x='churn_status', data=df)
plt.title('Churn Distribution')
plt.savefig('plots/churn_distribution.png')

plt.figure(figsize=(10, 6))
sns.boxplot(x='churn_status', y='monthly_revenue', data=df)
plt.title('Monthly Revenue by Churn Status')
plt.savefig('plots/revenue_by_churn.png')

plt.figure(figsize=(12, 6))
sns.scatterplot(x='support_ticket_count', y='customer_satisfaction_score', hue='churn_status', data=df)
plt.title('Support Tickets vs Satisfaction')
plt.savefig('plots/support_vs_satisfaction.png')

# Feature Engineering
# Drop non-predictive or leakage columns
drop_cols = ['company_name', 'client_id', 'contract_start_date', 'contract_end_date', 'churn_date', 'revenue_loss_due_to_churn']
X = df.drop(columns=drop_cols + ['churn_status'])
y = df['churn_status'].astype(int)

# Preprocessing
numeric_features = ['company_size', 'contract_duration_months', 'monthly_revenue', 
                    'total_revenue_to_date', 'usage_frequency_score', 'support_ticket_count', 
                    'complaint_count', 'customer_satisfaction_score', 'net_promoter_score']
categorical_features = ['region', 'country', 'industry_sector', 'subscription_tier', 
                        'payment_frequency', 'usage_frequency_level']

preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numeric_features),
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
    ])

# Models
models = {
    'RandomForest': RandomForestClassifier(n_estimators=100, random_state=42),
    'GradientBoosting': GradientBoostingClassifier(random_state=42)
}

# Train & Evaluate
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

results = {}

for name, model in models.items():
    clf = Pipeline(steps=[('preprocessor', preprocessor),
                          ('classifier', model)])
    
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)
    y_prob = clf.predict_proba(X_test)[:, 1]
    
    print(f"\n--- {name} Results ---")
    print(classification_report(y_test, y_pred))
    auc = roc_auc_score(y_test, y_prob)
    print(f"AUC: {auc:.4f}")
    
    results[name] = clf

    # Feature Importance (for Random Forest)
    if name == 'RandomForest':
        feature_names = (numeric_features + 
                         list(clf.named_steps['preprocessor']
                              .named_transformers_['cat']
                              .get_feature_names_out(categorical_features)))
        importances = clf.named_steps['classifier'].feature_importances_
        
        feat_df = pd.DataFrame({'feature': feature_names, 'importance': importances})
        feat_df = feat_df.sort_values(by='importance', ascending=False).head(10)
        
        plt.figure(figsize=(10, 8))
        sns.barplot(x='importance', y='feature', data=feat_df)
        plt.title('Top 10 Feature Importances (Random Forest)')
        plt.savefig('plots/feature_importance.png')

print("\nAnalysis Complete. Plots saved to 'plots/' directory.")
