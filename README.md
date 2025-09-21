# Heart Disease Exploratory Data Analysis (EDA)

## Project Overview
This project explores the UCI Heart Disease Dataset through Exploratory Data Analysis (EDA) . The goal is to identify risk factors, uncover patterns and prepare the data for potential machine learning applications.

---

## Tools and Libraries
- Python 3.12
- Pandas - Data manipulation
- Numpy - Numerical Operations
- Matplotlib and Seaborn  - Data Visualization
- Pycharm IDE

---

## Exploratory Data Analysis (EDA)

### 1) Age Distribution :
![Age Distribution](graphs/age_distribution.png)
- Most patients are between 45-65 years old, with few younger in age groups
- This reflects the known higher risk of heart disease in middle-aged and elderly populations.

### 2) Target Balance :
![Target Balance](graphs/target_balance.png)
- The dataset is fairly balanced between patients with ('1') and without ('0') heart disease.
- This balance is useful for building unbiased machine learning models later.

### 3) Chest Pain vs Heart Disease :
![Chest pain vs Target](graphs/chestpain_vs_target.png)
- Chest pain type shows a strong relationship with heart disease :
  * Asymptomatic Chest Pain - Higher likelihood of a heart disease
  * Typical Angina - Fewer cases of a heart disease.
- Chest pain type is a strong predictive factor.

### 4) Correlation Heatmap :
![Correlation Heatmap](graphs/correlation_heatmap.png)
- Key Correlations with 'target' :
  * Max heart rate - Negative correlation (lower values = more disease)
  * ST depression ('oldpeak') - Positive correlation (higher values = more disease)
- These align with known clinical risk factors.

---

## Data Cleaning
- Removed 723 duplicate rows
- No missing values
- Saved clean dataset as 'Heart.csv'

---

## Key Takeaways :
- Age, chest pain type, max heart rate and ST depression are important factors for predicting heart disease.
- Dataset is balanced - Suitable for machine learning.
- Cleaned data is ready for further modelling and predictive analysis.

---

Author  - Preethi V
- Contact : preethiv.2027@gmail.com

