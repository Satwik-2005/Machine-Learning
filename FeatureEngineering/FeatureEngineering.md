__Feature Engineering__

1. Feature Engineering is a technique where we will extract raw dataset and transform it so that an ML model can learn patterns more effectively.

2. It involves creating new features, modifying existing features, and selecting the most relevant information from the dataset and transforming 
   to a format that an ML model can understand.

3. Raw Data → Transform/Create useful Features → Give them to ML Model

4. Feature engineering is the process of creating, transforming, selecting, or extracting useful features from raw data to help a machine learning 
   model learn patterns and make better predictions.

5. Here in Feature Engineering we perform the following tasks:
    
    - Creating new features
    - Extracting Information
    - Combining Features
    - Transforming Features
    - Encoding Categorical Data


__Handling Missing Values__

1. Missing Information is a commom problem occured in the datasets.

2. Missing values can be handled with the following techniques: 

    - Missing Completely at Random (MCAR)
    - Missing at Random (MAR)
    - Missing Not at Random (MNAR)


3. __MCAR (Missing Completely at Random)__

    - The probability of a value being missed is independent to the unrelated data and the missing data.
    - If the missing values are MCAR, then the missing data is a random sample of the complete data.
    - There is no specific reason why the data is missing.
    - Example: A survey is conducted and some respondents accidentally skip a question. The missing responses are unrelated to any other variables in the dataset.

4. __MAR (Missing at Random)__
    
    - The probability of a value being missed is related to the observed data but not the missing data.
    - If the missing values are MAR, then the missing data can be predicted using the observed data.
    - Example: In a medical study, patients with more severe symptoms may be less likely to respond to a follow-up survey.<br> 
                The missing responses are related to the severity of symptoms, which can be observed in the dataset.

5. __MNAR (Missing Not at Random)__

    - The probability of a value being missed is related to the missing data itself.
    - If the missing values are MNAR, then the missing data cannot be predicted using the observed data.
    - Example: In a survey about income, individuals with higher incomes may be less likely to disclose their income.<br>
                The missing responses are related to the income values themselves.

6. Imputation techniques for handling missing values:

    - Mean Imputation: Replace missing values with the mean of the observed values for that feature.
    - Median Imputation: Replace missing values with the median of the observed values for that feature.
    - Mode Imputation: Replace missing values with the mode of the observed values for that feature.

__For understanding more about it we can refer the following code snippet: HandlingMissingValues.ipynb__
