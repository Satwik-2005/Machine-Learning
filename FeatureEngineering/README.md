
# FEATURE ENGINEERING IN MACHINE LEARNING

## 1. What is Feature Engineering?

Feature Engineering is the process of creating, transforming, extracting, and selecting meaningful features from raw data to improve the performance of Machine Learning models.

In simple words:

Feature Engineering means converting raw data into a meaningful format so that a Machine Learning model can understand patterns and make better predictions.

### Example

Suppose we want to predict house prices.

Original Dataset:

| Area | Bedrooms | Bathrooms | Year Built | Price |
|---|---|---|---|---|
| 1200 | 2 | 1 | 2010 | 35 Lakhs |
| 1800 | 3 | 2 | 2015 | 55 Lakhs |
| 2500 | 4 | 3 | 2020 | 85 Lakhs |

We can create new features:

1. House Age = Current Year - Year Built
2. Total Rooms = Bedrooms + Bathrooms
3. Area Per Bedroom = Area / Bedrooms

After Feature Engineering:

| Area | Bedrooms | House Age | Total Rooms | Area Per Bedroom |
|---|---|---|---|---|
| 1200 | 2 | 16 | 3 | 600 |
| 1800 | 3 | 11 | 5 | 600 |
| 2500 | 4 | 6 | 7 | 625 |

The newly created columns are called Engineered Features.

The model can use these features to identify useful relationships with house prices.

---

## 2. Why is Feature Engineering Important?

1. Improves model accuracy by providing meaningful information.
2. Reduces complexity by removing irrelevant features.
3. Handles raw data by converting it into useful formats.
4. Improves model performance by making patterns easier to identify.
5. Reduces noise by removing unnecessary information.
6. Improves interpretability by making predictions easier to understand.

Example:

If we want to predict customer churn, instead of using only the customer's joining date, we can create a feature called Customer Tenure.

Customer Tenure = Current Date - Joining Date

This feature tells us how long the customer has been associated with the company.

---

## 3. Feature Engineering Workflow

The general workflow is:

1. Raw Data Collection
2. Data Understanding
3. Data Cleaning
4. Feature Creation
5. Feature Transformation
6. Categorical Encoding
7. Feature Extraction
8. Feature Selection
9. Model Training
10. Model Evaluation

### Mermaid Flowchart

```mermaid
flowchart TD
    A["Raw Data Collection"] --> B["Data Understanding"]
    B --> C["Data Cleaning"]
    C --> D["Feature Engineering"]

    D --> E["Feature Creation"]
    D --> F["Feature Transformation"]
    D --> G["Categorical Encoding"]
    D --> H["Missing Value Handling"]
    D --> I["Feature Extraction"]

    E --> J["Feature Selection"]
    F --> J
    G --> J
    H --> J
    I --> J

    J --> K["Prepared Dataset"]
    K --> L["Model Training"]
    L --> M["Model Evaluation"]

    M --> N{"Performance Good?"}
    N -->|Yes| O["Final Model"]
    N -->|No| D
```

---

## 4. Types of Feature Engineering

### 4.1 Feature Creation

Feature Creation means generating new features using existing features.

Example:

Suppose a dataset contains:

- Birth Year
- Annual Salary
- Working Hours

We can create:

- Age from Birth Year.
- Monthly Salary from Annual Salary.
- Salary Per Hour from Salary and Working Hours.

Formula:

Age = Current Year - Birth Year

Python Example:

```python
import pandas as pd

df = pd.DataFrame({
    'Birth_Year': [2000, 1998, 2002],
    'Annual_Salary': [600000, 720000, 480000]
})

df['Age'] = 2026 - df['Birth_Year']

df['Monthly_Salary'] = df['Annual_Salary'] / 12

print(df)
```

### 4.2 Feature Transformation

Feature Transformation means changing the scale, distribution, or representation of existing features.

Common techniques:

#### A. Normalization

Normalization scales values into a specific range, usually 0 to 1.

Formula:

X' = (X - X_min) / (X_max - X_min)

Example:

Values = 10, 20, 30, 40, 50

Minimum = 10
Maximum = 50

For X = 30:

X' = (30 - 10) / (50 - 10)
X' = 20 / 40
X' = 0.5

Python:

```python
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

data = [[10], [20], [30], [40], [50]]

result = scaler.fit_transform(data)

print(result)
```

#### B. Standardization

Standardization transforms data so that it has a mean of approximately 0 and a standard deviation of 1.

Formula:

Z = (X - Mean) / Standard Deviation

Where:

- X = Original value
- Mean = Average of the feature
- Standard Deviation = Spread of the feature

Python:

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

data = [[10], [20], [30], [40], [50]]

result = scaler.fit_transform(data)

print(result)
```

#### C. Log Transformation

Log Transformation reduces the impact of highly skewed values.

Example:

Income values:

10000, 20000, 50000, 100000, 1000000

The last value is much larger than the others.

Applying logarithmic transformation reduces the difference in scale.

Python:

```python
import numpy as np

data = [10000, 20000, 50000, 100000, 1000000]

result = np.log1p(data)

print(result)
```

### 4.3 Categorical Encoding

Categorical Encoding converts text-based categorical values into numerical values.

Example:

Original Data:

| Gender |
|---|
| Male |
| Female |
| Male |
| Female |

After Label Encoding:

| Gender | Encoded Value |
|---|---|
| Male | 1 |
| Female | 0 |

Common techniques:

1. Label Encoding
2. One-Hot Encoding
3. Ordinal Encoding
4. Frequency Encoding
5. Target Encoding

#### One-Hot Encoding

Original Data:

| City |
|---|
| Hyderabad |
| Chennai |
| Mumbai |

After One-Hot Encoding:

| Hyderabad | Chennai | Mumbai |
|---|---|---|
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 0 | 0 | 1 |

Python:

```python
import pandas as pd

df = pd.DataFrame({
    'City': ['Hyderabad', 'Chennai', 'Mumbai']
})

result = pd.get_dummies(
    df,
    columns=['City'],
    dtype=int
)

print(result)
```

### 4.4 Handling Missing Values

Real-world datasets frequently contain missing values.

Example:

| Name | Age | Salary |
|---|---|---|
| A | 22 | 30000 |
| B | NaN | 40000 |
| C | 25 | NaN |
| D | 28 | 50000 |

Common techniques:

1. Mean Imputation
2. Median Imputation
3. Mode Imputation
4. Forward Fill
5. Backward Fill
6. KNN Imputation

Example using Mean Imputation:

```python
import pandas as pd

df = pd.DataFrame({
    'Age': [22, 25, None, 28, 30]
})

df['Age'] = df['Age'].fillna(df['Age'].mean())

print(df)
```

### 4.5 Binning (Discretization)

Binning converts continuous numerical values into separate groups or categories.

Example:

| Age | Age Group |
|---|---|
| 15 | Teenager |
| 22 | Young Adult |
| 35 | Adult |
| 65 | Senior |

Python:

```python
import pandas as pd

ages = [15, 22, 35, 65]

bins = [0, 18, 30, 60, 100]

labels = [
    'Teenager',
    'Young Adult',
    'Adult',
    'Senior'
]

result = pd.cut(
    ages,
    bins=bins,
    labels=labels
)

print(result)
```

### 4.6 Feature Extraction

Feature Extraction means deriving useful information from raw or complex data.

Examples:

- Extracting day, month, and year from dates.
- Extracting words from text.
- Extracting edges and shapes from images.
- Extracting frequency components from audio.

Example:

Original Date = 2026-12-13

Extracted Features:

- Day = 13
- Month = 12
- Year = 2026
- Day of Week = Sunday

Python:

```python
import pandas as pd

df = pd.DataFrame({
    'Date': ['2026-12-13', '2026-11-20']
})

df['Date'] = pd.to_datetime(df['Date'])

df['Day'] = df['Date'].dt.day
df['Month'] = df['Date'].dt.month
df['Year'] = df['Date'].dt.year
df['Day_of_Week'] = df['Date'].dt.day_name()

print(df)
```

---

## 5. Feature Selection vs Feature Extraction

These two concepts are important in Machine Learning.

| Feature Selection | Feature Extraction |
|---|---|
| Selects existing useful features | Creates new representations from existing data |
| Removes irrelevant features | Transforms data into a new representation |
| Keeps selected original features | May change the original representation |
| Example: Select Age and Salary | Example: PCA |

### Feature Selection Techniques

1. Filter Method
2. Wrapper Method
3. Embedded Method

Filter Method:
Selects features using statistical measures such as correlation and chi-square.

Wrapper Method:
Tests different combinations of features using a Machine Learning model.

Embedded Method:
Performs feature selection during model training, such as L1 regularization or tree-based feature importance.

---

## 6. Feature Engineering Chart

The following chart represents the different categories of Feature Engineering.

```mermaid
flowchart TD
    A["Feature Engineering"]

    A --> B["Feature Creation"]
    A --> C["Feature Transformation"]
    A --> D["Categorical Encoding"]
    A --> E["Missing Value Handling"]
    A --> F["Binning"]
    A --> G["Feature Extraction"]
    A --> H["Feature Selection"]

    B --> B1["Age from DOB"]
    C --> C1["Normalization"]
    C --> C2["Standardization"]
    C --> C3["Log Transformation"]

    D --> D1["Label Encoding"]
    D --> D2["One-Hot Encoding"]

    E --> E1["Mean Imputation"]
    E --> E2["Median Imputation"]

    F --> F1["Age Groups"]
    G --> G1["Date Components"]
    G --> G2["Text Features"]
    H --> H1["Filter Method"]
    H --> H2["Wrapper Method"]
    H --> H3["Embedded Method"]
```

---

## 7. Real-World Example: Customer Churn Prediction

Suppose a company wants to predict whether a customer will leave its service.

Original Dataset:

| Customer ID | Joining Date | Monthly Bill | Total Calls | Churn |
|---|---|---|---|---|
| 101 | 2023-01-01 | 500 | 20 | Yes |
| 102 | 2024-01-01 | 800 | 50 | No |
| 103 | 2025-01-01 | 300 | 10 | Yes |

Using Feature Engineering, we create:

1. Customer Tenure = Current Date - Joining Date.
2. Average Call Usage = Total Calls / Customer Tenure in months.
3. Monthly Bill Category = Low, Medium, or High.

The model can use these new features to identify patterns related to customer churn.

---

## 8. Feature Engineering in Different ML Algorithms

| Algorithm | How Feature Engineering Helps |
|---|---|
| Linear Regression | Helps represent nonlinear relationships through transformations |
| Logistic Regression | Scaling and encoding prepare input features |
| KNN | Scaling prevents large-scale features from dominating distances |
| SVM | Scaling helps because it uses distances and margins |
| Decision Tree | Usually requires less scaling, but benefits from useful features |
| Random Forest | Can benefit from meaningful engineered features |
| Neural Networks | Scaling and encoding help training |

---

## 9. Precautions in Feature Engineering

### 1. Data Leakage

Do not use information that would not be available at prediction time.

Example:

If predicting whether a customer will leave next month, do not use information recorded after the customer has already left.

### 2. Avoid Unnecessary Features

Adding too many irrelevant features can increase complexity and cause overfitting.

### 3. Avoid Fitting Transformations on Test Data

For example, calculate the mean and standard deviation using training data only. Apply the learned transformation to the test data.

### 4. Preserve Meaningful Information

Do not remove important information while transforming the dataset.

---

## 10. Important Python Libraries

| Library | Purpose |
|---|---|
| Pandas | Data manipulation and feature creation |
| NumPy | Mathematical transformations |
| Scikit-learn | Scaling, encoding, imputation, feature selection |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |

---

## 11. Quick Revision Table

| Technique | Meaning | Example |
|---|---|---|
| Feature Creation | Create new features | Age from DOB |
| Feature Transformation | Change feature scale or representation | Normalization |
| Encoding | Convert categories into numbers | One-Hot Encoding |
| Missing Value Handling | Fill missing values | Mean Imputation |
| Binning | Convert numerical values into groups | Age Groups |
| Feature Extraction | Derive useful information | Date Components |
| Feature Selection | Select relevant features | Correlation-Based Selection |

---

## 12. Interview Questions

1. What is Feature Engineering?
2. Why is Feature Engineering important in Machine Learning?
3. What is the difference between Feature Engineering and Feature Selection?
4. What is the difference between Normalization and Standardization?
5. What is One-Hot Encoding?
6. What is Label Encoding?
7. What is Feature Extraction?
8. What is Binning?
9. What is Data Leakage?
10. Why is feature scaling important for KNN and SVM?
11. What are Filter, Wrapper, and Embedded methods?
12. How does Feature Engineering improve model performance?

---

## 13. Final Definition

Feature Engineering is the process of creating, transforming, extracting, and selecting meaningful features from raw data to improve the learning ability, accuracy, and performance of Machine Learning models.

IMPORTANT: Better features often lead to better Machine Learning models. However, more features do not always mean better performance.

-------------------------------------------

# HANDLING MISSING VALUES IN MACHINE LEARNING

## 1. What are Missing Values?

Missing values are data points that are not available or not recorded in a dataset.

In simple words, when a particular column does not contain a value for a particular row, it is called a missing value.

Common representations:
- NaN = Not a Number
- None = No value
- NaT = Not a Time

Example:

| Student | Age | Marks | Attendance |
|---|---|---|---|
| A | 20 | 85 | 90 |
| B | 21 | NaN | 85 |
| C | NaN | 75 | 80 |
| D | 22 | 90 | NaN |

Here, some values are missing from the dataset.

## 2. Why do Missing Values Occur?

1. Human errors: Someone forgets to enter information.
2. Technical errors: Sensors or devices fail to record data.
3. Data collection problems: Information is not collected properly.
4. Privacy concerns: People do not want to share personal information.
5. System failures: Database or application errors cause data loss.
6. Not applicable: A particular value may not apply to a record.

## 3. Types of Missing Data

There are three important types:

1. MCAR - Missing Completely at Random
2. MAR - Missing at Random
3. MNAR - Missing Not at Random

### 3.1 MCAR - Missing Completely at Random

Definition:

Missing Completely at Random means that the probability of a value being missing is completely unrelated to any observed or unobserved information in the dataset.

In simple words:

Data is missing due to a completely random reason. There is no relationship between the missing value and any other variable.

Example:

A college collects marks from 100 students. Due to a random server failure, marks of 10 randomly selected students are lost.

The missing marks are not related to:
- Students' ages.
- Students' attendance.
- Students' performance.
- Their actual marks.

Important points:
- Missingness is completely random.
- It is unrelated to observed variables.
- It is unrelated to the missing values themselves.
- It is the most restrictive missingness assumption.

Possible handling methods:
- Row deletion, if appropriate.
- Mean imputation.
- Median imputation.
- Multiple imputation.

### 3.2 MAR - Missing at Random

Definition:

Missing at Random means that the probability of a value being missing depends on other observed variables, but not on the missing value itself after accounting for those observed variables.

In simple words:

A value is missing because of some other information that we already have in the dataset.

Example:

A company collects employee salaries and departments.

| Employee | Department | Salary |
|---|---|---|
| A | IT | 50000 |
| B | HR | NaN |
| C | IT | 60000 |
| D | HR | NaN |
| E | Sales | 45000 |

Assume HR employees are more likely to have missing salary records because of a department-specific data-entry process.

Here:
- Department is available.
- Salary is missing for some employees.
- Missingness depends on the observed department.

This is MAR if, after considering department, missingness does not additionally depend on the actual salary.

Important points:
- Missingness depends on observed variables.
- Other available columns can help explain missingness.
- It is more structured than MCAR.

Possible handling methods:
- Group-wise mean or median imputation.
- Regression imputation.
- KNN imputation.
- Multiple imputation.

### 3.3 MNAR - Missing Not at Random

Definition:

Missing Not at Random means that the probability of a value being missing depends on the missing value itself or on other unobserved information.

In simple words:

Data is missing for a reason related to the value that is missing, or some information we have not observed.

Example:

Suppose a survey asks people about their monthly income.

| Person | Monthly Income |
|---|---|
| A | 30000 |
| B | 50000 |
| C | NaN |
| D | NaN |
| E | 25000 |

Assume people with very high incomes are more likely to refuse to disclose their income.

Here:
- The actual income is missing.
- People with higher incomes are more likely to hide it.
- Missingness depends on the unobserved income itself.

Important points:
- Missingness depends on the missing value itself or unobserved information.
- It cannot generally be explained using only observed columns.
- It is more difficult to handle than MCAR and MAR.
- Simple mean or median imputation may introduce bias.

Possible handling methods:
- Investigate the reason for missingness.
- Use domain knowledge.
- Perform sensitivity analysis.
- Use statistical models that account for missingness.
- Collect additional information when possible.

## 4. Difference Between MCAR, MAR, and MNAR

| Feature | MCAR | MAR | MNAR |
|---|---|---|---|
| Full Form | Missing Completely at Random | Missing at Random | Missing Not at Random |
| Reason | Completely random | Depends on observed variables | Depends on missing or unobserved information |
| Relationship with observed data | No | Yes, potentially | Not fully explained by observed data |
| Relationship with missing value | No | No, after conditioning on observed data | Yes, potentially |
| Difficulty | Comparatively easy | Moderate | Difficult |
| Example | Random server failure | Missing salary depends on department | High-income people hide income |

Easy way to remember:

MCAR = Missing for no systematic reason.

MAR = Missing because of another observed variable.

MNAR = Missing because of the missing value itself or unobserved information.

## 5. Methods for Handling Missing Values

### 5.1 Row Deletion

Removes entire rows containing missing values.

Python:

df.dropna(axis=0, inplace=True)

Use when only a small proportion of rows is missing and deletion will not introduce significant bias.

### 5.2 Column Deletion

Removes columns containing missing values.

Python:

df.dropna(axis=1, inplace=True)

Use when a column has too many missing values and is not sufficiently useful.

### 5.3 Mean Imputation

Replaces missing numerical values with the average of available values.

Formula:

Mean = Sum of available values / Number of available values

Example:

Marks = 60, 70, 80, NaN, 90

Mean = (60 + 70 + 80 + 90) / 4

Mean = 75

Python:

df['Marks'] = df['Marks'].fillna(df['Marks'].mean())

Use when numerical data is reasonably symmetric and outliers are not a major concern.

### 5.4 Median Imputation

Replaces missing values with the middle value of the sorted observations.

Example:

Salary = 20000, 25000, 30000, NaN, 100000

Median of available values = 27500

Python:

df['Salary'] = df['Salary'].fillna(df['Salary'].median())

Use for numerical data that is skewed or contains outliers.

### 5.5 Mode Imputation

Replaces missing values with the most frequently occurring value.

Example:

City = Hyderabad, Chennai, Hyderabad, NaN, Hyderabad, Mumbai

Mode = Hyderabad

Python:

df['City'] = df['City'].fillna(df['City'].mode()[0])

Use mainly for categorical data.

### 5.6 Forward Fill

Replaces missing values with the previous available value.

Python:

df['Temperature'] = df['Temperature'].ffill()

Commonly used in time-series data when carrying forward a previous observation is meaningful.

### 5.7 Backward Fill

Replaces missing values with the next available value.

Python:

df['Temperature'] = df['Temperature'].bfill()

Commonly used in time-series data when using the next observation is meaningful.

### 5.8 KNN Imputation

KNN stands for K-Nearest Neighbors.

It finds similar records and uses their available values to estimate missing values.

Python:

from sklearn.impute import KNNImputer
import pandas as pd

df = pd.DataFrame({
    'Maths': [80, 82, 78, 40],
    'Science': [85, 90, None, 45]
})

imputer = KNNImputer(n_neighbors=2)

result = imputer.fit_transform(df)

print(result)

Use when similar records are expected to have similar values.

### 5.9 Regression Imputation

Uses other available features to predict missing values.

Example:

If salary is missing, a regression model can use age and years of experience to estimate salary.

Limitation:
It may underestimate uncertainty and distort natural variation.

### 5.10 Multiple Imputation

Creates multiple possible completed versions of a dataset and combines the results.

Instead of using one fixed estimate, it considers uncertainty in the missing values.

It is useful in statistical analysis when the missingness assumptions are reasonable.

## 6. Identifying Missing Values Using Python

import pandas as pd

# Count missing values in each column
print(df.isnull().sum())

# Count total missing values
print(df.isnull().sum().sum())

# Calculate percentage of missing values
print(df.isnull().mean() * 100)

# Display rows containing missing values
print(df[df.isnull().any(axis=1)])

# Visualize missing values
import seaborn as sns
import matplotlib.pyplot as plt

sns.heatmap(df.isnull(), cbar=False)

plt.title("Missing Values Heatmap")
plt.show()

## 7. Difference Between Missing Data Types and Imputation Methods

| Missing Data Types | Handling Methods |
|---|---|
| MCAR | Mean Imputation |
| MAR | Median Imputation |
| MNAR | Mode Imputation |
| | KNN Imputation |
| | Regression Imputation |
| | Multiple Imputation |
| | Row or Column Deletion |

Important:

MCAR, MAR, and MNAR explain WHY data is missing.

Mean, median, mode, KNN, and other methods explain HOW we handle missing data.

There is no single imputation method that is automatically correct for each missingness type.

## 8. Important Precautions

1. Identify the percentage of missing values before choosing a method.
2. Understand why values are missing whenever possible.
3. Use mean imputation carefully because outliers affect the mean.
4. Prefer median for skewed numerical data when appropriate.
5. Use mode for categorical data when appropriate.
6. Do not blindly delete rows or columns.
7. For MNAR, simple imputation may introduce substantial bias.
8. Fit the imputer using training data only and apply it to test data.
9. Consider adding a missingness indicator if the fact that a value is missing is informative.

## 9. Final Summary

MCAR:
Missingness is completely random and unrelated to observed or unobserved data.

MAR:
Missingness depends on other observed variables.

MNAR:
Missingness depends on the missing value itself or other unobserved information.

Final Definition:

Handling Missing Values is the process of identifying and treating unavailable data points using suitable techniques such as deletion, mean imputation, median imputation, mode imputation, KNN imputation, and multiple imputation.

The main objective is to prepare a complete and reliable dataset without introducing unnecessary bias or losing important information.

-----------------------------------------


# HANDLING IMBALANCED DATASETS USING UPSAMPLING AND DOWNSAMPLING

## 1. What is an Imbalanced Dataset?

An Imbalanced Dataset is a dataset in which the number of observations belonging to one class is significantly higher than the number of observations belonging to another class.

In simple words, one category has many records, while another category has very few records.

Example: Fraud Detection

| Transaction Type | Number of Records |
|---|---:|
| Normal Transactions | 9900 |
| Fraud Transactions | 100 |
| Total | 10000 |

Here:
- Normal transactions = 99%
- Fraud transactions = 1%

This is called an Imbalanced Dataset.

### Why is it a problem?

A Machine Learning model may learn to predict almost every transaction as normal because normal transactions dominate the dataset.

For example, if the model predicts all transactions as normal:

- Correct predictions = 9900
- Incorrect predictions = 100
- Accuracy = 99%

Although accuracy is 99%, the model fails to identify every fraudulent transaction.

Therefore, accuracy alone is not a reliable evaluation metric for imbalanced datasets.

## 2. What is Handling an Imbalanced Dataset?

Handling an imbalanced dataset means modifying the class distribution or using suitable learning techniques so that the Machine Learning model can learn the minority class more effectively.

Two important techniques are:

1. Upsampling (Oversampling)
2. Downsampling (Undersampling)

## 3. Upsampling (Oversampling)

Definition:

Upsampling is a technique used to increase the number of samples in the minority class to make the dataset more balanced.

In simple words:

When one class has fewer records, we increase its number of records so that the model gets more examples of that class.

Example:

Original Dataset:

| Class | Number of Records |
|---|---:|
| Normal | 900 |
| Fraud | 100 |

After Upsampling:

| Class | Number of Records |
|---|---:|
| Normal | 900 |
| Fraud | 900 |

### Types of Upsampling

#### A. Random Oversampling

Random Oversampling increases the minority class by randomly selecting existing minority-class records and duplicating them.

Example:

Original records:

[Fraud A, Fraud B, Fraud C]

After Random Oversampling:

[Fraud A, Fraud B, Fraud C, Fraud A, Fraud B, Fraud C]

Advantages:
- Simple to implement.
- Does not remove majority-class information.
- Works with many classification algorithms.

Disadvantages:
- Duplicates existing observations.
- May increase overfitting because the model sees repeated records.

Python:

from imblearn.over_sampling import RandomOverSampler
from collections import Counter

print("Before:", Counter(y))

ros = RandomOverSampler(random_state=42)

X_resampled, y_resampled = ros.fit_resample(X, y)

print("After:", Counter(y_resampled))

#### B. SMOTE (Synthetic Minority Over-sampling Technique)

SMOTE is an advanced oversampling technique.

Instead of simply duplicating existing minority-class records, SMOTE generates new synthetic minority-class samples using existing minority-class observations and their nearest neighbors.

In simple words:

SMOTE looks at similar minority-class records and creates new artificial records between them.

Example:

Record A = (2, 4)
Record B = (4, 6)

A synthetic point can be generated between them:

New Record = (3, 5)

Advantages:
- Creates new synthetic observations.
- Reduces exact duplication.
- Can improve minority-class learning.

Disadvantages:
- May generate overlapping or unrealistic samples.
- Can introduce noise.
- Requires care with categorical features and high-dimensional data.

Python:

from imblearn.over_sampling import SMOTE
from collections import Counter

print("Before:", Counter(y))

smote = SMOTE(random_state=42)

X_smote, y_smote = smote.fit_resample(X, y)

print("After:", Counter(y_smote))

### Random Oversampling vs SMOTE

| Random Oversampling | SMOTE |
|---|---|
| Duplicates existing records | Generates synthetic records |
| Simple technique | More advanced technique |
| Can cause overfitting due to duplication | Can introduce synthetic noise |
| Does not create new feature combinations | Creates interpolated feature combinations |

## 4. Downsampling (Undersampling)

Definition:

Downsampling is a technique used to decrease the number of samples in the majority class to make the dataset more balanced.

In simple words:

When one class has too many records, we remove some records from that class to balance the dataset.

Example:

Original Dataset:

| Class | Number of Records |
|---|---:|
| Normal | 900 |
| Fraud | 100 |

After Downsampling:

| Class | Number of Records |
|---|---:|
| Normal | 100 |
| Fraud | 100 |

### Types of Downsampling

#### A. Random Undersampling

Random Undersampling randomly removes observations from the majority class.

Example:

Original majority records:

[Normal A, Normal B, Normal C, Normal D, Normal E, Normal F]

After Random Undersampling:

[Normal A, Normal C]

Advantages:
- Simple and fast.
- Reduces dataset size.
- Reduces training time.
- Useful when majority-class records are redundant.

Disadvantages:
- Removes useful information.
- May remove important patterns.
- Can reduce model performance.

Python:

from imblearn.under_sampling import RandomUnderSampler
from collections import Counter

print("Before:", Counter(y))

rus = RandomUnderSampler(random_state=42)

X_under, y_under = rus.fit_resample(X, y)

print("After:", Counter(y_under))

#### B. Tomek Links

Tomek Links identifies pairs of observations from different classes that are very close to each other.

It can remove majority-class observations from these pairs to help clean overlapping class boundaries.

Advantages:
- Helps reduce class overlap.
- Can improve separation between classes.

Disadvantages:
- May remove useful observations.
- Does not necessarily produce an exactly balanced dataset.

Python:

from imblearn.under_sampling import TomekLinks

tomek = TomekLinks()

X_tomek, y_tomek = tomek.fit_resample(X, y)

#### C. NearMiss

NearMiss is an undersampling technique that selects majority-class observations based on their distances from minority-class observations.

It uses nearest-neighbor distance rules to decide which majority-class records to retain.

Python:

from imblearn.under_sampling import NearMiss

nm = NearMiss(version=1)

X_nm, y_nm = nm.fit_resample(X, y)

### Comparison of Downsampling Techniques

| Technique | Working Principle |
|---|---|
| Random Undersampling | Randomly removes majority-class records |
| Tomek Links | Removes selected majority records near class boundaries |
| NearMiss | Selects majority records based on distances to minority records |

## 5. Upsampling vs Downsampling

| Feature | Upsampling | Downsampling |
|---|---|---|
| Meaning | Increases minority-class samples | Decreases majority-class samples |
| Method | Adds or generates samples | Removes samples |
| Dataset Size | Usually increases | Usually decreases |
| Information Loss | Does not discard majority records | May discard useful information |
| Overfitting | Possible, especially with duplication | Not the main concern |
| Training Time | May increase | Usually decreases |
| Examples | Random Oversampling, SMOTE | Random Undersampling, Tomek Links, NearMiss |

## 6. Workflow of Handling Imbalanced Datasets

1. Collect the original dataset.
2. Check the class distribution.
3. Identify whether the dataset is imbalanced.
4. Split the dataset into training and testing sets.
5. Apply upsampling or downsampling only to the training data.
6. Train the Machine Learning model.
7. Evaluate the model using suitable metrics.
8. Compare performance before and after balancing.

### Mermaid Flowchart

```mermaid
flowchart TD
    A["Original Dataset"] --> B["Check Class Distribution"]
    B --> C{"Is Dataset Imbalanced?"}

    C -->|No| D["Continue with Model Training"]
    C -->|Yes| E["Split into Training and Test Sets"]

    E --> F["Apply Balancing to Training Data Only"]

    F --> G["Upsampling"]
    F --> H["Downsampling"]

    G --> I["Balanced Training Data"]
    H --> I

    I --> J["Train ML Model"]
    J --> K["Evaluate on Original Test Data"]
    K --> L["Precision, Recall, F1, PR-AUC"]
    L --> M["Final Model"]
```

IMPORTANT:

Split the dataset before applying upsampling or downsampling.

Perform resampling only on the training set.

Never balance the test set because it should represent the real-world class distribution.

## 7. Evaluation Metrics for Imbalanced Datasets

Accuracy alone is not sufficient for imbalanced classification.

Important metrics:

1. Precision: Out of all predicted positive observations, how many were actually positive?

2. Recall: Out of all actual positive observations, how many were correctly identified?

3. F1-score: Harmonic mean of Precision and Recall.

4. Confusion Matrix: Shows correct and incorrect predictions for each class.

5. PR-AUC: Measures the precision-recall trade-off across different classification thresholds.

For fraud detection, recall is often important because we want to identify as many fraudulent transactions as possible. However, precision also matters because too many false fraud alerts can inconvenience customers.

## 8. Other Methods to Handle Imbalanced Datasets

Apart from upsampling and downsampling, we can use:

1. Class Weights: Give higher importance to minority-class errors during model training.

2. Cost-Sensitive Learning: Assign different costs to different types of prediction errors.

3. Ensemble Methods: Use methods such as Balanced Random Forest.

4. Threshold Tuning: Adjust the classification threshold to improve the desired evaluation metric.

## 9. Important Precautions

1. Always check the class distribution before training.
2. Split training and testing data before resampling.
3. Apply SMOTE or other resampling techniques only to training data.
4. Avoid blindly making every class exactly equal.
5. Evaluate using Precision, Recall, F1-score, and PR-AUC.
6. Use stratified splitting to preserve class proportions.
7. Compare model performance before and after balancing.

## 10. Final Definition

Handling an Imbalanced Dataset is the process of dealing with unequal class distributions using techniques such as Upsampling, Downsampling, Class Weighting, and Synthetic Data Generation.

The main objective is to help the Machine Learning model learn minority-class patterns effectively and make reliable predictions.

Remember:

Upsampling = Increase minority-class samples.

Downsampling = Decrease majority-class samples.

SMOTE = Generates synthetic minority-class samples.

Random Oversampling = Duplicates minority-class samples.

Random Undersampling = Removes majority-class samples.


------------------------------------------------------------------------------------


# DATA ENCODING IN MACHINE LEARNING

## 1. What is Data Encoding?

Data Encoding is the process of converting categorical or non-numerical data into numerical values so that Machine Learning algorithms can understand and process it.

In simple words:

Data Encoding means converting text-based information into numbers because many Machine Learning algorithms work with numerical inputs.

### Example

Original Dataset:

| Student | Gender | City |
|---|---|---|
| A | Male | Hyderabad |
| B | Female | Chennai |
| C | Male | Mumbai |
| D | Female | Hyderabad |

After Encoding:

| Student | Gender | City |
|---|---|---|
| A | 1 | 1 |
| B | 0 | 2 |
| C | 1 | 3 |
| D | 0 | 1 |

The categorical information is converted into numerical representations.

IMPORTANT:
The numbers assigned to categories do not automatically represent an order or ranking.

---

## 2. Why is Data Encoding Important?

1. Machine Learning Compatibility: Many algorithms require numerical input.
2. Converts Categorical Data: Converts text-based categories into numerical representations.
3. Improves Data Processing: Makes categorical features suitable for mathematical operations.
4. Helps Model Training: Allows algorithms to learn patterns from categorical information.
5. Preserves Information: Represents categorical information in a usable format.

### Real-World Example

Suppose we want to predict whether a customer will purchase a product.

| Customer | Education | Purchased |
|---|---|---|
| A | Graduate | Yes |
| B | Postgraduate | No |
| C | School | Yes |

We need to encode categorical columns before using an algorithm that requires numerical input.

---

## 3. Types of Data Encoding

The major types of Data Encoding are:

1. Label Encoding
2. Ordinal Encoding
3. One-Hot Encoding
4. Binary Encoding
5. Frequency Encoding
6. Target Encoding
7. Hash Encoding

### 3.1 Label Encoding

Definition:

Label Encoding converts each unique category into a unique integer value.

In simple words:

It assigns a number to every category.

Example:

Original Dataset:

| Gender |
|---|
| Male |
| Female |
| Male |
| Female |

After Label Encoding:

| Gender | Encoded Value |
|---|---|
| Male | 1 |
| Female | 0 |
| Male | 1 |
| Female | 0 |

Python Implementation:

```python
from sklearn.preprocessing import LabelEncoder
import pandas as pd

df = pd.DataFrame({
    'Gender': ['Male', 'Female', 'Male', 'Female']
})

encoder = LabelEncoder()

df['Gender_Encoded'] = encoder.fit_transform(df['Gender'])

print(df)
```

Advantages:
- Easy to implement.
- Requires less memory.
- Useful for binary categorical features.

Disadvantages:
- Can introduce an artificial numerical order.
- May mislead algorithms that interpret numbers as meaningful magnitudes.

When to use:
For binary categories or suitable cases where the numerical representation will not create a misleading relationship.

### 3.2 Ordinal Encoding

Definition:

Ordinal Encoding converts categorical values into numerical values while preserving their natural order or ranking.

In simple words:

When categories have a meaningful order, we assign numbers according to that order.

Example:

| Satisfaction | Encoded Value |
|---|---|
| Low | 1 |
| Medium | 2 |
| High | 3 |
| Very High | 4 |

Python Implementation:

```python
from sklearn.preprocessing import OrdinalEncoder

data = [
    ['Low'],
    ['Medium'],
    ['High'],
    ['Very High']
]

encoder = OrdinalEncoder(
    categories=[['Low', 'Medium', 'High', 'Very High']]
)

result = encoder.fit_transform(data)

print(result)
```

Advantages:
- Preserves the natural order of categories.
- Easy to implement.
- Requires less memory.

Disadvantages:
- Assumes an ordering between categories.
- Numerical distances may not represent actual differences.

When to use:
When categories have a meaningful ranking, such as education level, satisfaction level, and product quality.

### 3.3 One-Hot Encoding

Definition:

One-Hot Encoding converts each category into a separate binary column containing 0 or 1.

In simple words:

Instead of assigning one number to each category, we create a separate column for every category.

Example:

Original Dataset:

| City |
|---|
| Hyderabad |
| Chennai |
| Mumbai |
| Hyderabad |

After One-Hot Encoding:

| Hyderabad | Chennai | Mumbai |
|---|---|---|
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 0 | 0 | 1 |
| 1 | 0 | 0 |

Here:
- 1 means the category is present.
- 0 means the category is absent.

Python Implementation:

```python
import pandas as pd

df = pd.DataFrame({
    'City': [
        'Hyderabad',
        'Chennai',
        'Mumbai',
        'Hyderabad'
    ]
})

result = pd.get_dummies(
    df,
    columns=['City'],
    dtype=int
)

print(result)
```

Advantages:
- Does not introduce artificial ranking.
- Easy to understand.
- Useful for nominal categorical data.

Disadvantages:
- Creates many columns when there are many unique categories.
- Can increase memory usage.
- May create high-dimensional datasets.

When to use:
When categories do not have a natural order, such as city, color, department, or product type.

### 3.4 Binary Encoding

Definition:

Binary Encoding converts categorical values into integer representations and then converts those integers into binary numbers.

In simple words:

It represents categories using binary digits (0 and 1), often using fewer columns than One-Hot Encoding.

Example:

| City | Assigned Number | Binary |
|---|---|---|
| Hyderabad | 1 | 01 |
| Chennai | 2 | 10 |
| Mumbai | 3 | 11 |
| Delhi | 4 | 100 |

The binary digits are separated into columns.

Python Implementation:

Installation:

```bash
pip install category_encoders
```

Example:

```python
import pandas as pd
import category_encoders as ce

df = pd.DataFrame({
    'City': [
        'Hyderabad',
        'Chennai',
        'Mumbai',
        'Delhi'
    ]
})

encoder = ce.BinaryEncoder(cols=['City'])

result = encoder.fit_transform(df)

print(result)
```

Advantages:
- Can use fewer columns than One-Hot Encoding.
- Useful for high-cardinality categorical features.
- Reduces dimensionality compared with one-hot representation in many cases.

Disadvantages:
- Binary representations can be less interpretable.
- The assigned integer representation is arbitrary.

When to use:
When categorical features contain many unique categories.

### 3.5 Frequency Encoding

Definition:

Frequency Encoding replaces each category with the number of times it appears in the dataset, or its frequency.

In simple words:

A category is replaced by how frequently it occurs.

Example:

Original Dataset:

| City |
|---|
| Hyderabad |
| Chennai |
| Hyderabad |
| Mumbai |
| Hyderabad |
| Chennai |

Frequency Count:

- Hyderabad = 3
- Chennai = 2
- Mumbai = 1

After Frequency Encoding:

| City | Encoded Value |
|---|---|
| Hyderabad | 3 |
| Chennai | 2 |
| Hyderabad | 3 |
| Mumbai | 1 |
| Hyderabad | 3 |
| Chennai | 2 |

Python Implementation:

```python
import pandas as pd

df = pd.DataFrame({
    'City': [
        'Hyderabad',
        'Chennai',
        'Hyderabad',
        'Mumbai',
        'Hyderabad',
        'Chennai'
    ]
})

frequency = df['City'].value_counts()

df['City_Encoded'] = df['City'].map(frequency)

print(df)
```

Advantages:
- Simple to implement.
- Can handle high-cardinality categorical features.
- Does not create a large number of columns.

Disadvantages:
- Different categories can have the same frequency.
- Loses the original category identity.
- Frequency may change between training and production data.

When to use:
When a categorical column has many unique values and frequency carries useful information.

### 3.6 Target Encoding

Definition:

Target Encoding replaces each category with a statistical value calculated from the target variable, commonly its mean.

In simple words:

We replace a category with the average target value associated with that category.

Example:

| City | Purchased |
|---|---|
| Hyderabad | 1 |
| Hyderabad | 1 |
| Hyderabad | 0 |
| Chennai | 0 |
| Chennai | 1 |
| Mumbai | 1 |

Calculate the average purchase value for each city:

- Hyderabad = (1 + 1 + 0) / 3 = 0.667
- Chennai = (0 + 1) / 2 = 0.5
- Mumbai = 1 / 1 = 1.0

After Target Encoding:

| City | Encoded Value |
|---|---|
| Hyderabad | 0.667 |
| Chennai | 0.5 |
| Mumbai | 1.0 |

Python Implementation:

```python
import pandas as pd
import category_encoders as ce

df = pd.DataFrame({
    'City': [
        'Hyderabad',
        'Hyderabad',
        'Hyderabad',
        'Chennai',
        'Chennai',
        'Mumbai'
    ],
    'Purchased': [1, 1, 0, 0, 1, 1]
})

encoder = ce.TargetEncoder(cols=['City'])

df['City_Encoded'] = encoder.fit_transform(
    df['City'],
    df['Purchased']
)

print(df)
```

Advantages:
- Useful for high-cardinality categorical features.
- Can capture relationships between categories and the target.
- Does not create many additional columns.

Disadvantages:
- Can cause target leakage if implemented incorrectly.
- Can overfit, especially for categories with few observations.
- Requires careful handling of unseen categories.

When to use:
When categorical features have many unique categories and the target relationship is meaningful.

Important:
Target Encoding must be fitted using training data only. Cross-fitting or out-of-fold encoding helps prevent target leakage.

### 3.7 Hash Encoding

Definition:

Hash Encoding uses a hash function to convert categorical values into a fixed number of numerical columns.

In simple words:

It converts categories into numerical representations using a mathematical hashing function.

Example:

Suppose we have many product categories:

- Mobile
- Laptop
- Tablet
- Camera
- Television

Hash Encoding maps these categories into a fixed number of columns.

Python Implementation:

```python
import pandas as pd
import category_encoders as ce

df = pd.DataFrame({
    'Product': [
        'Mobile',
        'Laptop',
        'Tablet',
        'Camera',
        'Television'
    ]
})

encoder = ce.HashingEncoder(
    cols=['Product'],
    n_components=4
)

result = encoder.fit_transform(df)

print(result)
```

Advantages:
- Handles high-cardinality features.
- Produces a fixed number of columns.
- Does not require storing a category-to-column mapping in the usual way.

Disadvantages:
- Different categories may map to the same representation (hash collisions).
- Difficult to interpret.
- Original category information may be difficult to recover.

When to use:
When a categorical feature contains a very large number of unique categories.

---

## 4. Difference Between Encoding Techniques

| Encoding | Main Idea | Suitable Data |
|---|---|---|
| Label Encoding | Assigns integers to categories | Binary or suitable categorical features |
| Ordinal Encoding | Assigns numbers according to order | Ordered categories |
| One-Hot Encoding | Creates separate binary columns | Nominal categories |
| Binary Encoding | Converts categories into binary representations | High-cardinality categories |
| Frequency Encoding | Uses category frequency | High-cardinality categories |
| Target Encoding | Uses target statistics | High-cardinality categories |
| Hash Encoding | Uses hashing to create fixed columns | Very high-cardinality categories |

---

## 5. Mermaid Flowchart - Choosing an Encoding Technique

```mermaid
flowchart TD
    A["Categorical Feature"] --> B{"Does the category have a natural order?"}

    B -->|Yes| C["Ordinal Encoding"]
    B -->|No| D{"How many unique categories?"}

    D -->|Few Categories| E["One-Hot Encoding"]
    D -->|Binary Category| F["Label Encoding"]
    D -->|Many Categories| G{"What information is useful?"}

    G -->|Category Frequency| H["Frequency Encoding"]
    G -->|Target Relationship| I["Target Encoding"]
    G -->|Compact Representation| J["Binary or Hash Encoding"]
```

---

## 6. Important Precautions in Data Encoding

1. Do not use Ordinal Encoding for categories without a natural order unless the representation is suitable for the model.
2. Avoid creating too many columns with One-Hot Encoding.
3. Fit encoders using training data only.
4. Apply the same fitted encoder to validation and test data.
5. Handle unseen categories carefully.
6. Use Target Encoding carefully to prevent target leakage.
7. Choose the encoding method based on the categorical feature and ML algorithm.

---

## 7. Quick Revision

- Label Encoding = Assign numbers.
- Ordinal Encoding = Assign numbers according to order.
- One-Hot Encoding = Create separate binary columns.
- Binary Encoding = Convert categories into binary representations.
- Frequency Encoding = Replace categories with their frequencies.
- Target Encoding = Replace categories with target statistics.
- Hash Encoding = Convert categories using a hashing function.

---

## 8. Interview Questions

1. What is Data Encoding?
2. Why is Data Encoding important in Machine Learning?
3. What are the different types of Data Encoding?
4. What is the difference between Label Encoding and Ordinal Encoding?
5. What is One-Hot Encoding?
6. What is Binary Encoding?
7. What is Frequency Encoding?
8. What is Target Encoding?
9. What is Hash Encoding?
10. What is target leakage?
11. Which encoding technique is suitable for categorical data with many unique values?
12. Why should encoding be fitted using training data only?

---

## 9. Final Definition

Data Encoding is the process of converting categorical or non-numerical data into numerical representations so that Machine Learning algorithms can process the data and learn useful patterns.
