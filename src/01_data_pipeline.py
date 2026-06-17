"""
=============================================================================
Standard American Diet & Diabetes Risk Stratification
CDC BRFSS Dataset — Data Engineering & Analysis Pipeline
=============================================================================
⚠️  RESEARCH PURPOSES ONLY: This analysis is for educational and portfolio
    demonstration purposes. It does not constitute medical advice, diagnosis,
    or treatment. All findings are derived from publicly available CDC survey
    data and are intended to highlight population-level trends only.
    Consult a licensed healthcare provider for personal health decisions.
=============================================================================
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, roc_auc_score
import warnings
warnings.filterwarnings("ignore")

# =============================================================================
# STEP 1: DATASET ACQUISITION INSTRUCTIONS
# =============================================================================
# Download the CDC Diabetes Health Indicators Dataset from Kaggle:
# URL: https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset
# File to use: diabetes_binary_health_indicators_BRFSS2015.csv
#
# Place the downloaded CSV in the /data folder of this project, then update
# the path below.
# =============================================================================

DATA_PATH = "data/diabetes_binary_health_indicators_BRFSS2015.csv"

print("=" * 65)
print("  STANDARD AMERICAN DIET & DIABETES RISK — ANALYSIS PIPELINE")
print("  ⚠️  RESEARCH PURPOSES ONLY")
print("=" * 65)

# --- Load Dataset ---
try:
    df = pd.read_csv(DATA_PATH)
    print(f"\n✅ Dataset loaded successfully: {len(df):,} respondents\n")
except FileNotFoundError:
    print("\n⚠️  Dataset not found. Generating synthetic sample for demo...\n")
    np.random.seed(42)
    n = 70_000
    bmi_vals = np.random.normal(28, 6, n).clip(15, 60)
    phys_act = np.random.binomial(1, 0.55, n)
    fruits   = np.random.binomial(1, 0.62, n)
    veggies  = np.random.binomial(1, 0.78, n)
    high_bp  = np.random.binomial(1, 0.43, n)
    high_chol = np.random.binomial(1, 0.39, n)
    age      = np.random.randint(1, 14, n)
    smoker   = np.random.binomial(1, 0.44, n)
    # Diabetes risk logically linked to lifestyle factors
    risk_score = (
        (bmi_vals > 30) * 0.30 +
        (phys_act == 0) * 0.20 +
        (fruits == 0) * 0.10 +
        (veggies == 0) * 0.10 +
        (high_bp == 1) * 0.20 +
        (high_chol == 1) * 0.15 +
        np.random.normal(0, 0.1, n)
    )
    diabetes = (risk_score > 0.45).astype(int)
    df = pd.DataFrame({
        'Diabetes_binary': diabetes,
        'BMI': bmi_vals.round(1),
        'PhysActivity': phys_act,
        'Fruits': fruits,
        'Veggies': veggies,
        'HighBP': high_bp,
        'HighChol': high_chol,
        'Age': age,
        'Smoker': smoker,
    })
    df.to_csv("data/synthetic_sample_BRFSS.csv", index=False)
    print(f"  Synthetic demo dataset created: {len(df):,} records")
    print("  Replace with real CDC data for production use.\n")


# =============================================================================
# STEP 2: LIFESTYLE RISK STRATIFICATION (Diet Proxy Analysis)
# =============================================================================

print("-" * 65)
print("  SECTION 1: LIFESTYLE TREND STRATIFICATION")
print("-" * 65)

# HIGH-RISK: Hallmarks of the Standard American Diet (SAD)
# Overweight/obese BMI + low fruit/veg intake + sedentary + metabolic markers
negative_mask = (
    (df['BMI'] >= 25) &
    (df['Fruits'] == 0) &
    (df['Veggies'] == 0) &
    (df['PhysActivity'] == 0)
)

# LOW-RISK: Protective lifestyle factors
positive_mask = (
    (df['BMI'] < 25) &
    (df['Fruits'] == 1) &
    (df['Veggies'] == 1) &
    (df['PhysActivity'] == 1)
)

total = len(df)
pct_negative = (negative_mask.sum() / total) * 100
pct_positive = (positive_mask.sum() / total) * 100
pct_mixed    = 100 - pct_negative - pct_positive

neg_diabetes_rate = df[negative_mask]['Diabetes_binary'].mean() * 100
pos_diabetes_rate = df[positive_mask]['Diabetes_binary'].mean() * 100

print(f"\n  Total U.S. population sample:            {total:>10,}")
print(f"\n  🔴 Negatively Trending (High-Risk SAD):   {pct_negative:>8.2f}%")
print(f"     → Diabetes prevalence in this group:  {neg_diabetes_rate:>8.2f}%")
print(f"\n  🟢 Positively Trending (Low-Risk):        {pct_positive:>8.2f}%")
print(f"     → Diabetes prevalence in this group:  {pos_diabetes_rate:>8.2f}%")
print(f"\n  🟡 Mixed Lifestyle (Intermediate):        {pct_mixed:>8.2f}%")

relative_risk = neg_diabetes_rate / pos_diabetes_rate if pos_diabetes_rate > 0 else 0
print(f"\n  📊 Relative Risk Ratio (SAD vs. Healthy): {relative_risk:.1f}x higher")
print()


# =============================================================================
# STEP 3: BMI RISK GRADIENT SEGMENTATION
# =============================================================================

print("-" * 65)
print("  SECTION 2: BMI + ACTIVITY RISK GRADIENT")
print("-" * 65)

bmi_bins   = [0, 18.5, 25, 30, 35, 100]
bmi_labels = ['Underweight\n(<18.5)', 'Normal\n(18.5–24.9)',
               'Overweight\n(25–29.9)', 'Obese I\n(30–34.9)', 'Obese II+\n(35+)']
df['BMI_Category'] = pd.cut(df['BMI'], bins=bmi_bins, labels=bmi_labels)

bmi_risk = (
    df.groupby('BMI_Category', observed=True)['Diabetes_binary']
    .agg(['mean', 'count'])
    .rename(columns={'mean': 'DiabetesRate', 'count': 'Count'})
    .reset_index()
)
bmi_risk['DiabetesRate_pct'] = bmi_risk['DiabetesRate'] * 100

print("\n  Diabetes Rate by BMI Category:")
print(f"  {'Category':<20} {'Count':>8}  {'Diabetes Rate':>14}")
print("  " + "-" * 46)
for _, row in bmi_risk.iterrows():
    label = row['BMI_Category'].replace('\n', ' ')
    print(f"  {label:<20} {row['Count']:>8,}  {row['DiabetesRate_pct']:>13.1f}%")

# Combined gradient: sedentary + poor diet
activity_diet_groups = {
    'Active + Good Diet':   (df['PhysActivity'] == 1) & (df['Fruits'] == 1) & (df['Veggies'] == 1),
    'Active + Poor Diet':   (df['PhysActivity'] == 1) & ((df['Fruits'] == 0) | (df['Veggies'] == 0)),
    'Sedentary + Good Diet':(df['PhysActivity'] == 0) & (df['Fruits'] == 1) & (df['Veggies'] == 1),
    'Sedentary + Poor Diet':(df['PhysActivity'] == 0) & (df['Fruits'] == 0) & (df['Veggies'] == 0),
}

print("\n  Diabetes Rate by Activity + Diet Combination:")
print(f"  {'Group':<28} {'Count':>8}  {'Diabetes Rate':>14}")
print("  " + "-" * 54)
lifestyle_gradient = {}
for label, mask in activity_diet_groups.items():
    subset = df[mask]
    rate = subset['Diabetes_binary'].mean() * 100
    lifestyle_gradient[label] = rate
    print(f"  {label:<28} {len(subset):>8,}  {rate:>13.1f}%")


# =============================================================================
# STEP 4: MACHINE LEARNING — RANDOM FOREST RISK CLASSIFIER
# =============================================================================

print("\n" + "-" * 65)
print("  SECTION 3: PREDICTIVE RISK MODEL (Random Forest)")
print("-" * 65)

FEATURES = ['BMI', 'HighBP', 'HighChol', 'PhysActivity',
            'Fruits', 'Veggies', 'Age', 'Smoker']

# Keep only columns that exist in actual dataset
available = [f for f in FEATURES if f in df.columns]
X = df[available].fillna(df[available].median())
y = df['Diabetes_binary']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

rf = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, n_jobs=-1)
rf.fit(X_train_sc, y_train)

y_pred = rf.predict(X_test_sc)
y_prob = rf.predict_proba(X_test_sc)[:, 1]
auc    = roc_auc_score(y_test, y_prob)

print(f"\n  Model: Random Forest  |  Features: {len(available)}  |  AUC: {auc:.4f}")
print("\n  Classification Report:")
report = classification_report(y_test, y_pred, target_names=['No Diabetes', 'Diabetes'])
for line in report.splitlines():
    print("    " + line)

# Feature importance
importances = pd.Series(rf.feature_importances_, index=available).sort_values(ascending=False)
print("  Feature Importances (highest = most predictive):")
for feat, imp in importances.items():
    bar = "█" * int(imp * 80)
    print(f"  {feat:<15} {imp:.4f}  {bar}")


# =============================================================================
# STEP 5: SAVE PROCESSED DATA FOR VISUALIZATION SCRIPT
# =============================================================================

df.to_csv("data/processed_BRFSS.csv", index=False)
bmi_risk.to_csv("outputs/bmi_risk_gradient.csv", index=False)
importances.to_csv("outputs/feature_importances.csv", header=['importance'])

# Save lifestyle gradient
pd.DataFrame(list(lifestyle_gradient.items()),
             columns=['Lifestyle_Group', 'Diabetes_Rate_Pct']
             ).to_csv("outputs/lifestyle_gradient.csv", index=False)

summary = {
    'total_population': total,
    'pct_negative_trend': round(pct_negative, 2),
    'pct_positive_trend': round(pct_positive, 2),
    'pct_mixed': round(pct_mixed, 2),
    'neg_diabetes_rate': round(neg_diabetes_rate, 2),
    'pos_diabetes_rate': round(pos_diabetes_rate, 2),
    'relative_risk_ratio': round(relative_risk, 2),
    'model_auc': round(auc, 4),
}
pd.Series(summary).to_csv("outputs/summary_stats.csv", header=['value'])

print("\n✅ Pipeline complete. Processed data saved to /outputs/")
print("   Run 02_visualizations.py next to generate charts.\n")
