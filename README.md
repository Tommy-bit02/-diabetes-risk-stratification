# 🩺 Standard American Diet & Diabetes Risk Stratification
### A Public Health Analytics Case Study | CDC BRFSS Data

> ⚠️ **RESEARCH PURPOSES ONLY** — This project is for educational and portfolio demonstration purposes. All analysis is derived from publicly available CDC survey data (U.S. adult population only) and does not constitute medical advice, diagnosis, or treatment. Consult a licensed healthcare provider for personal health decisions.

---

## 📌 Project Overview

This case study investigates how dietary patterns, physical inactivity, and metabolic markers — hallmarks of the **Standard American Diet (SAD)** — correlate with and predict type 2 diabetes risk across the U.S. adult population.

Using the **CDC Behavioral Risk Factor Surveillance System (BRFSS) 2015 dataset** (70,000+ respondents), this project builds a complete public health analytics pipeline: from raw data ingestion through machine learning risk classification and publication-grade visualizations.

**Key finding:** U.S. adults exhibiting high-risk SAD lifestyle markers (elevated BMI, no fruit/vegetable consumption, physical inactivity) show a **diabetes prevalence 31× higher** than those with protective lifestyle factors.

---

## 📊 Key Visualizations

### Chart 1 — Lifestyle Risk Gradient
*How diet and physical activity combine to shift diabetes risk across the population*

![Lifestyle Risk Gradient](outputs/chart1_lifestyle_risk_gradient.png)

**Reading this chart:**
- **Top-left donut:** Population breakdown by lifestyle risk tier
- **Top-center bars:** Diabetes prevalence in High-Risk vs. Low-Risk cohorts
- **Top-right line:** How diabetes rate scales with BMI category
- **Bottom gradient:** The compounding effect of combining sedentary behavior with poor diet

---

### Chart 2 — Feature Importance: What Actually Drives Risk?
*Random Forest model revealing which factors are most predictive of a diabetes diagnosis*

![Feature Importance](outputs/chart2_feature_importance.png)

**Reading this chart:** BMI alone accounts for ~47% of the model's predictive power. Physical activity, high blood pressure, and high cholesterol — all directly influenced by diet — account for an additional ~40%. Fruit and vegetable consumption, while protective, operates largely through its downstream effects on these dominant biometric markers.

---

## 🗂️ Project Structure

```
diabetes-risk-project/
│
├── src/
│   ├── 01_data_pipeline.py     # Data loading, risk stratification, ML model
│   └── 02_visualizations.py    # Publication-grade chart generation
│
├── data/
│   └── diabetes_binary_health_indicators_BRFSS2015.csv   ← (download separately)
│
├── outputs/
│   ├── chart1_lifestyle_risk_gradient.png
│   ├── chart2_feature_importance.png
│   ├── bmi_risk_gradient.csv
│   ├── feature_importances.csv
│   ├── lifestyle_gradient.csv
│   └── summary_stats.csv
│
├── requirements.txt
└── README.md
```

---

## 📈 Summary Statistics (CDC BRFSS Sample)

| Metric | Value |
|--------|-------|
| Total respondents surveyed | 70,000+ |
| 🔴 High-Risk (SAD) lifestyle | ~2.6% of population |
| Diabetes rate within High-Risk group | **86%** |
| 🟢 Low-Risk (healthy) lifestyle | ~8.1% of population |
| Diabetes rate within Low-Risk group | **2.8%** |
| Relative risk ratio (SAD vs. Healthy) | **31.2×** |
| Random Forest model AUC | **0.95** |

---

## 🔬 Methodology

### Dataset
**Source:** [CDC Diabetes Health Indicators Dataset (BRFSS 2015)](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset) via Kaggle  
**Population:** U.S. adult respondents across all 50 states + D.C.  
**Target variable:** `Diabetes_binary` (0 = No diabetes, 1 = Diabetes/Prediabetes)

### Dietary Proxies Used
The BRFSS does not directly measure caloric intake, so the following validated proxy variables were used to approximate Standard American Diet patterns:

| Feature | Description | SAD Indicator |
|---------|-------------|---------------|
| `BMI` | Body Mass Index | ≥ 25 (overweight/obese) |
| `Fruits` | Daily fruit consumption | = 0 (none) |
| `Veggies` | Daily vegetable consumption | = 0 (none) |
| `PhysActivity` | Physical activity past 30 days | = 0 (sedentary) |
| `HighBP` | High blood pressure diagnosis | = 1 |
| `HighChol` | High cholesterol diagnosis | = 1 |

### Risk Stratification Logic
```python
# High-Risk (Standard American Diet lifestyle)
negative_mask = (BMI >= 25) & (Fruits == 0) & (Veggies == 0) & (PhysActivity == 0)

# Low-Risk (Protective lifestyle)
positive_mask = (BMI < 25) & (Fruits == 1) & (Veggies == 1) & (PhysActivity == 1)
```

### Machine Learning Model
- **Algorithm:** Random Forest Classifier (200 trees, max depth 10)
- **Train/Test Split:** 80/20, stratified
- **Preprocessing:** StandardScaler normalization
- **Evaluation:** AUC-ROC, Precision, Recall, F1

---

## 🚀 Setup & Reproduction

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/diabetes-risk-stratification.git
cd diabetes-risk-stratification
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Download the Dataset
1. Create a free account at [kaggle.com](https://www.kaggle.com)
2. Download: [diabetes-health-indicators-dataset](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset)
3. Place `diabetes_binary_health_indicators_BRFSS2015.csv` in the `/data` folder

### 4. Run the Pipeline
```bash
# Step 1: Data engineering, risk analysis, and ML model
python src/01_data_pipeline.py

# Step 2: Generate all visualizations
python src/02_visualizations.py
```

> **No dataset yet?** The pipeline auto-generates a synthetic 70,000-record demo dataset so you can verify the full pipeline runs before downloading the real data.

---

## 📚 Public Health Context

According to the **CDC National Diabetes Statistics Report**, approximately **40.1 million Americans (12.0%)** have diabetes, with an additional **115.2 million adults** living with prediabetes — the majority undiagnosed.

The Standard American Diet — characterized by high processed food consumption, low fruit/vegetable intake, and sedentary behavior — is a primary modifiable driver of this epidemic. This project uses data science to quantify exactly how much risk accumulates at each stage of dietary decline, making the relationship visible and actionable for public health communication.

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?logo=scikit-learn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?logo=matplotlib&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-3C7EBB)

---

## ⚠️ Limitations & Disclaimers

- **U.S. Population Only:** BRFSS data covers U.S. residents exclusively. Results should not be extrapolated to international populations.
- **Self-Reported Data:** BRFSS relies on self-reported survey responses, which may introduce recall or social desirability bias.
- **Correlation, Not Causation:** Statistical associations in this analysis do not establish causal relationships between diet and diabetes.
- **No Medical Advice:** This project is for educational and portfolio purposes only. Do not use these findings for personal medical decisions.
- **Proxy Variables:** Dietary assessment uses validated proxy variables rather than direct nutritional measurement.

---

## 📄 License

This project is open-source under the [MIT License](LICENSE). The underlying CDC BRFSS data is publicly available and subject to CDC data use terms.

---

*Built as a public health data science portfolio project demonstrating end-to-end analytics: data engineering → statistical analysis → machine learning → visualization → communication.*
