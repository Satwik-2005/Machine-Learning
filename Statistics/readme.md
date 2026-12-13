
# Statistics and Its Types

# 1. What is Statistics?

## 1. In-depth Explanation

Statistics is a branch of Mathematics that deals with collecting, organizing, analyzing, interpreting, and presenting data to extract meaningful information and make decisions.

In simple words, Statistics helps us understand data.

Suppose we have the marks of 10 students:

```python
marks = [85, 90, 75, 60, 95, 80, 70, 85, 90, 100]
```

We have a collection of numbers, but simply looking at these numbers does not give us a complete understanding.

Using Statistics, we can answer questions such as:

- What is the average mark?
- What is the highest mark?
- What is the lowest mark?
- How many students scored above 80?
- How are the marks distributed?
- Can we predict the performance of other students?

Statistics helps us answer these questions using mathematical techniques.

### Why do we need Statistics?

Statistics is important because:

1. It helps us understand large amounts of data.
2. It helps us identify patterns and trends.
3. It helps us summarize complex datasets.
4. It helps us make decisions based on data.
5. It helps us draw conclusions about populations.
6. It helps us understand uncertainty.
7. It is widely used in Machine Learning and Data Science.

### Applications of Statistics

| Domain | Application |
|---|---|
| Machine Learning | Understanding datasets and evaluating models. |
| Healthcare | Analyzing medical data and clinical studies. |
| Business | Analyzing sales and customer behaviour. |
| Education | Analyzing student performance. |
| Finance | Analyzing investments and financial risks. |
| Weather Forecasting | Analyzing weather patterns. |
| Data Science | Exploring and interpreting datasets. |

---

# 2. Types of Statistics

Statistics is broadly classified into two major types:

1. Descriptive Statistics
2. Inferential Statistics

### Classification Flowchart

```mermaid
flowchart TD
    A["Statistics"] --> B["Descriptive Statistics"]
    A --> C["Inferential Statistics"]

    B --> D["Collect and Organize Data"]
    B --> E["Summarize Data"]
    B --> F["Present Data Using Graphs"]

    C --> G["Take a Sample"]
    C --> H["Analyze Sample Data"]
    C --> I["Make Conclusions About Population"]
    C --> J["Prediction and Hypothesis Testing"]
```

---

# 3. Descriptive Statistics

## 3.1 In-depth Explanation

Descriptive Statistics is a branch of Statistics that deals with collecting, organizing, summarizing, and presenting data in a meaningful way.

In simple words, Descriptive Statistics helps us understand what is happening in the given dataset.

It describes the data that we already have without making conclusions about an entire population beyond the observed data.

### Example

Suppose we have marks of 10 students:

```python
marks = [85, 90, 75, 60, 95, 80, 70, 85, 90, 100]
```

Instead of analyzing every value individually, we can use Descriptive Statistics to summarize the dataset.

We can calculate:

- Mean (Average)
- Median (Middle Value)
- Mode (Most Frequent Value)
- Range
- Variance
- Standard Deviation

We can also represent the data using graphs and charts.

## 3.2 Important Measures in Descriptive Statistics

### A. Measures of Central Tendency

Measures of Central Tendency are used to identify the central or typical value of a dataset.

There are three important measures:

#### 1. Mean

Mean is the average of all the values in a dataset.

Formula:

Mean = Sum of all observations / Total number of observations

Mathematical representation:

Mean = (x1 + x2 + x3 + ... + xn) / n

Example:

```python
marks = [10, 20, 30, 40, 50]

mean = sum(marks) / len(marks)

print(mean)
```

Output:

```text
30.0
```

Explanation:

Mean = (10 + 20 + 30 + 40 + 50) / 5

Mean = 150 / 5

Mean = 30

#### 2. Median

Median is the middle value of a dataset when the values are arranged in ascending or descending order.

Example 1: Odd number of observations

```python
marks = [10, 20, 30, 40, 50]
```

Median = 30

Example 2: Even number of observations

```python
marks = [10, 20, 30, 40]
```

Median = (20 + 30) / 2

Median = 25

Python implementation:

```python
import statistics

marks = [10, 20, 30, 40, 50]

print(statistics.median(marks))
```

Output:

```text
30
```

#### 3. Mode

Mode is the value that occurs most frequently in a dataset.

Example:

```python
marks = [10, 20, 20, 30, 40, 20, 50]
```

Mode = 20

Python implementation:

```python
import statistics

marks = [10, 20, 20, 30, 40, 20, 50]

print(statistics.mode(marks))
```

Output:

```text
20
```

### Comparison of Mean, Median, and Mode

| Measure | Meaning | Example |
|---|---|---|
| Mean | Average value | 30 |
| Median | Middle value | 30 |
| Mode | Most frequently occurring value | 20 |

---

### B. Measures of Dispersion

Measures of Dispersion describe how spread out or scattered the values are in a dataset.

Two datasets may have the same mean but different distributions.

Important measures include:

#### 1. Range

Range is the difference between the maximum and minimum values.

Formula:

Range = Maximum Value - Minimum Value

Example:

```python
marks = [10, 20, 30, 40, 50]

range_value = max(marks) - min(marks)

print(range_value)
```

Output:

```text
40
```

#### 2. Variance

Variance measures how far the values are spread out from their mean.

In simple words, it tells us how much the values differ from the average.

Population Variance Formula:

Variance = Σ(x - μ)² / N

Where:

- x = Individual observation
- μ = Population mean
- N = Number of observations

Example:

```python
import statistics

marks = [10, 20, 30, 40, 50]

variance = statistics.pvariance(marks)

print(variance)
```

Output:

```text
200
```

#### 3. Standard Deviation

Standard Deviation measures how much the values typically deviate from the mean.

It is the square root of variance.

Formula:

Standard Deviation = √Variance

Example:

```python
import statistics

marks = [10, 20, 30, 40, 50]

std = statistics.pstdev(marks)

print(std)
```

Output:

```text
14.142
```

### Difference Between Variance and Standard Deviation

| Variance | Standard Deviation |
|---|---|
| Measures the average squared deviation from the mean. | Measures spread using the square root of variance. |
| Expressed in squared units. | Expressed in the original data units. |
| More difficult to interpret directly. | Easier to interpret. |

---

## 3.3 Graphs and Charts in Descriptive Statistics

Graphs and charts help us visually understand and summarize data.

Important graphs include:

### 1. Bar Chart

A Bar Chart represents categorical data using rectangular bars.

Example:

Suppose we have the number of students in different departments.

| Department | Students |
|---|---:|
| CSE | 50 |
| ECE | 30 |
| EEE | 20 |
| IT | 40 |

Representation:

```text
Number of Students

CSE | █████████████████████████ 50
ECE | ███████████████           30
EEE | ██████████                20
IT  | ████████████████████      40
```

Python implementation:

```python
import matplotlib.pyplot as plt

departments = ['CSE', 'ECE', 'EEE', 'IT']
students = [50, 30, 20, 40]

plt.bar(departments, students)

plt.xlabel("Departments")
plt.ylabel("Number of Students")
plt.title("Department-wise Student Count")

plt.show()
```

### 2. Histogram

A Histogram represents the frequency distribution of numerical data using adjacent bars.

Example:

Suppose we have marks grouped into intervals.

| Marks Range | Frequency |
|---|---:|
| 0-20 | 2 |
| 20-40 | 4 |
| 40-60 | 8 |
| 60-80 | 10 |
| 80-100 | 6 |

Representation:

```text
Frequency

10 |                 ████
 8 |             ████████
 6 |             ████████████
 4 |         ████████████████
 2 | ████████████████████████
   +----------------------------
     0-20 20-40 40-60 60-80 80-100
                Marks Range
```

Python implementation:

```python
import matplotlib.pyplot as plt

marks = [10, 20, 25, 30, 35, 40, 45, 50,
         55, 60, 65, 70, 75, 80, 85, 90]

plt.hist(marks, bins=5, edgecolor='black')

plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.title("Distribution of Student Marks")

plt.show()
```

### 3. Pie Chart

A Pie Chart represents data as parts of a whole using circular sectors.

Example:

| Department | Percentage |
|---|---:|
| CSE | 40% |
| ECE | 30% |
| EEE | 20% |
| IT | 10% |

Python implementation:

```python
import matplotlib.pyplot as plt

departments = ['CSE', 'ECE', 'EEE', 'IT']
percentage = [40, 30, 20, 10]

plt.pie(
    percentage,
    labels=departments,
    autopct='%1.1f%%'
)

plt.title("Department-wise Distribution")

plt.show()
```

### 4. Box Plot

A Box Plot is used to visualize the distribution of numerical data through:

- Minimum
- First Quartile (Q1)
- Median (Q2)
- Third Quartile (Q3)
- Maximum (excluding outliers under the standard convention)

It is also useful for identifying potential outliers.

Python implementation:

```python
import matplotlib.pyplot as plt

marks = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

plt.boxplot(marks)

plt.title("Box Plot of Student Marks")
plt.ylabel("Marks")

plt.show()
```

### 5. Scatter Plot

A Scatter Plot represents the relationship between two numerical variables using points.

Example:

We want to understand the relationship between study hours and marks.

| Study Hours | Marks |
|---|---:|
| 1 | 30 |
| 2 | 40 |
| 3 | 50 |
| 4 | 60 |
| 5 | 70 |

Python implementation:

```python
import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5]
marks = [30, 40, 50, 60, 70]

plt.scatter(hours, marks)

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")

plt.show()
```

-------------------------------------------------------------------------------------------------


# Important Statistical Concepts

# 1. Random Variable and Its Types

## 1.1 What is a Random Variable?

### In-depth Explanation

A Random Variable is a variable whose value depends on the outcome of a random experiment.

In simple words, a Random Variable assigns a numerical value to every possible outcome of a random experiment.

Let's understand with an example.

Suppose we toss a coin.

There are two possible outcomes:

- Head (H)
- Tail (T)

We define a random variable X as follows:

- If the outcome is Head, X = 1.
- If the outcome is Tail, X = 0.

Here, X is called a Random Variable because its value depends on the outcome of the coin toss.

### Another Example: Rolling a Dice

Suppose we roll a six-sided dice.

Possible outcomes:

```text
X = {1, 2, 3, 4, 5, 6}
```

Here, X represents the number obtained after rolling the dice.

The value of X is uncertain before rolling the dice.

After rolling the dice, X takes one particular numerical value.

### Why do we need Random Variables?

Random variables are used to:

1. Represent uncertain outcomes mathematically.
2. Calculate probabilities.
3. Understand data distributions.
4. Analyze real-world experiments.
5. Build statistical and Machine Learning models.

---

## 1.2 Types of Random Variables

Random Variables are broadly classified into two major types:

1. Discrete Random Variable
2. Continuous Random Variable

### Classification Flowchart

```mermaid
flowchart TD
    A["Random Variable"] --> B["Discrete Random Variable"]
    A --> C["Continuous Random Variable"]

    B --> D["Countable Values"]
    B --> E["Probability Mass Function (PMF)"]

    C --> F["Values Within an Interval"]
    C --> G["Probability Density Function (PDF)"]
```

---

## 1.3 Discrete Random Variable

### In-depth Explanation

A Discrete Random Variable is a random variable that takes a finite or countably infinite number of distinct values.

In simple words, a Discrete Random Variable represents something that we can count.

Its possible values are separate and countable.

### Examples

**Example 1: Number of Heads**

Suppose we toss a coin three times.

Possible values of X, where X represents the number of heads, are:

```text
X = {0, 1, 2, 3}
```

Explanation:

- 0 means no heads.
- 1 means one head.
- 2 means two heads.
- 3 means three heads.

We cannot obtain 1.5 heads or 2.5 heads.

Therefore, the number of heads is a Discrete Random Variable.

**Example 2: Number of Students**

Suppose we count the number of students present in a classroom.

Possible values:

```text
X = {0, 1, 2, 3, 4, 5, ...}
```

The number of students must be a whole number.

We cannot have 25.5 students.

Therefore, it is a Discrete Random Variable.

### Important Concept: PMF

PMF stands for Probability Mass Function.

It is used to calculate the probability that a Discrete Random Variable takes a particular value.

Mathematical representation:

```text
P(X = x)
```

Example:

Suppose we toss a fair coin twice.

Possible outcomes:

```text
HH, HT, TH, TT
```

Let X represent the number of heads.

| Outcome | Number of Heads (X) |
|---|---:|
| HH | 2 |
| HT | 1 |
| TH | 1 |
| TT | 0 |

Probability Distribution:

| X | P(X) |
|---|---:|
| 0 | 1/4 |
| 1 | 2/4 |
| 2 | 1/4 |

Total probability:

```text
1/4 + 2/4 + 1/4 = 1
```

### Graph of Discrete Random Variable

```text
Probability
   |
0.50|       █
    |       █
0.25|  █    █    █
    |  █    █    █
    +----------------
       0    1    2
       Number of Heads
```

Notice that the graph contains separate bars because the variable takes distinct values.

### Python Example

```python
import matplotlib.pyplot as plt

x = [0, 1, 2]
probability = [0.25, 0.50, 0.25]

plt.bar(x, probability)

plt.xlabel("Number of Heads")
plt.ylabel("Probability")
plt.title("Discrete Random Variable")

plt.show()
```

### Definition

A Discrete Random Variable is a random variable that takes a finite or countably infinite number of distinct numerical values, where each possible value has an associated probability.

---

## 1.4 Continuous Random Variable

### In-depth Explanation

A Continuous Random Variable is a random variable that can take any value within a specified interval.

In simple words, a Continuous Random Variable represents something that we measure rather than count.

It can take decimal values.

### Examples

**Example 1: Height of Students**

Suppose we measure the height of students.

Possible values:

```text
X = 160 cm
X = 160.5 cm
X = 160.75 cm
X = 160.752 cm
```

Height can take any value within a particular range, depending on measurement precision.

Therefore, height is a Continuous Random Variable.

**Example 2: Weight of a Person**

A person's weight can be:

```text
X = 55 kg
X = 55.5 kg
X = 55.75 kg
X = 55.755 kg
```

Weight can take continuous numerical values.

Therefore, weight is a Continuous Random Variable.

**Other Examples:**

- Temperature.
- Time.
- Distance.
- Speed.
- Blood pressure.

### Important Concept: PDF

PDF stands for Probability Density Function.

It describes the probability density of a Continuous Random Variable.

For a continuous random variable:

```text
P(X = a) = 0
```

This means the probability of obtaining one exact value is zero.

Instead, we calculate probabilities over an interval.

For example:

```text
P(150 <= X <= 170)
```

This represents the probability that a person's height lies between 150 cm and 170 cm.

The probability is represented by the area under the probability density curve over that interval.

Important properties:

1. PDF values cannot be negative.
2. The total area under the PDF curve is equal to 1.
3. Probability over an interval is calculated using the area under the curve.
4. PDF height itself is not the probability of an exact value.

### Graph of Continuous Random Variable

Example: Normal Distribution.

```text
Probability Density
       |
       |             /\
       |            /  \
       |          /      \
       |        /          \
       |_______/____________\_______
       |
       +----------------------------> X
                 Mean
```

Unlike a discrete random variable, a continuous random variable is represented using a continuous curve.

### Python Example

```python
import numpy as np
import matplotlib.pyplot as plt

from scipy.stats import norm

# Generate values
x = np.linspace(-4, 4, 100)

# Calculate probability density
y = norm.pdf(x, loc=0, scale=1)

plt.plot(x, y)

plt.xlabel("X Values")
plt.ylabel("Probability Density")
plt.title("Continuous Random Variable - Normal Distribution")

plt.show()
```

### Definition

A Continuous Random Variable is a random variable that can take any value within a specified interval and is described using a probability density function (PDF).

---

## 1.5 Difference Between Discrete and Continuous Random Variables

| Discrete Random Variable | Continuous Random Variable |
|---|---|
| Takes distinct, countable values. | Takes values over an interval. |
| Represents countable quantities. | Represents measurable quantities. |
| Usually takes whole-number values in counting examples. | Can take decimal values. |
| Uses PMF. | Uses PDF. |
| Probability of an individual value can be greater than zero. | Probability of an exact individual value is zero. |
| Example: Number of students. | Example: Height of students. |
| Example: Number of heads. | Example: Weight of a person. |

### Important Point to Remember

```text
Discrete = Counting

Continuous = Measuring
```

---

# 2. Percentiles and Quartiles

## 2.1 What are Percentiles?

### In-depth Explanation

Percentiles are statistical measures used to divide an ordered dataset into 100 equal parts.

In simple words, a percentile tells us the value below which a particular percentage of observations falls.

For example:

The 50th percentile represents a value below which approximately 50% of observations fall.

Similarly:

- 25th percentile: Approximately 25% of observations fall at or below this value.
- 50th percentile: Approximately 50% of observations fall at or below this value.
- 75th percentile: Approximately 75% of observations fall at or below this value.
- 90th percentile: Approximately 90% of observations fall at or below this value.

### Example

Suppose we have the following marks:

```python
marks = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
```

The dataset is already arranged in ascending order.

Suppose we calculate the 50th percentile.

The 50th percentile is the median.

Using NumPy:

```python
import numpy as np

marks = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

p50 = np.percentile(marks, 50)

print(p50)
```

Output:

```text
55.0
```

Explanation:

The 50th percentile is 55.

Approximately 50% of the observations are at or below 55.

Note: NumPy uses linear interpolation by default. Different percentile calculation methods can produce different results for small datasets.

### Important Percentiles

| Percentile | Meaning |
|---|---|
| P10 | 10% of observations are at or below this value. |
| P25 | 25% of observations are at or below this value. |
| P50 | 50% of observations are at or below this value. |
| P75 | 75% of observations are at or below this value. |
| P90 | 90% of observations are at or below this value. |
| P95 | 95% of observations are at or below this value. |
| P99 | 99% of observations are at or below this value. |

### Graphical Representation of Percentiles

```text
Percentage of Observations

0%        25%        50%        75%       100%
|----------|----------|----------|----------|
           P25        P50        P75
           Q1         Q2         Q3
```

### Real-Life Example

Suppose a student scored in the 90th percentile in an examination.

It means approximately 90% of the comparison group scored at or below that student's score.

It does not mean the student scored 90 marks out of 100.

This distinction is very important.

### Applications of Percentiles

1. Comparing student examination performance.
2. Analyzing salary distributions.
3. Identifying unusual observations.
4. Understanding customer spending patterns.
5. Analyzing latency and response times in software systems.
6. Understanding data distributions in Machine Learning.

### Definition

A Percentile is a statistical measure that indicates the value below which a specified percentage of observations in an ordered dataset falls.

---

## 2.2 What are Quartiles?

### In-depth Explanation

Quartiles are statistical measures that divide an ordered dataset into four equal parts.

The word Quartile comes from the word Quarter, which means one-fourth.

In simple words, Quartiles divide the data into four sections, with approximately 25% of observations in each section.

There are three main quartiles:

1. First Quartile (Q1)
2. Second Quartile (Q2)
3. Third Quartile (Q3)

### A. First Quartile (Q1)

Q1 is the 25th percentile.

It represents the value below which approximately 25% of observations fall.

It is also called the Lower Quartile.

### B. Second Quartile (Q2)

Q2 is the 50th percentile.

It represents the median of the dataset.

It divides the dataset into two equal halves.

### C. Third Quartile (Q3)

Q3 is the 75th percentile.

It represents the value below which approximately 75% of observations fall.

It is also called the Upper Quartile.

### Graphical Representation

```text
                  Ordered Dataset

Minimum       Q1          Q2          Q3       Maximum
   |-----------|-----------|-----------|-----------|
       25%          25%         25%         25%

   0%          25%         50%         75%        100%
```

### Example

Consider the following dataset:

```python
data = [10, 20, 30, 40, 50, 60, 70, 80, 90]
```

The dataset contains 9 observations.

The median is:

```text
Q2 = 50
```

Lower half:

```text
10, 20, 30, 40
```

Upper half:

```text
60, 70, 80, 90
```

Q1 is the median of the lower half:

```text
Q1 = (20 + 30) / 2

Q1 = 25
```

Q3 is the median of the upper half:

```text
Q3 = (70 + 80) / 2

Q3 = 75
```

Therefore:

```text
Q1 = 25
Q2 = 50
Q3 = 75
```

Note: This example uses the median-of-halves method. Different software and statistical conventions may use different quartile interpolation methods.

### Python Implementation

```python
import numpy as np

data = [10, 20, 30, 40, 50, 60, 70, 80, 90]

Q1 = np.percentile(data, 25)

Q2 = np.percentile(data, 50)

Q3 = np.percentile(data, 75)

print("Q1:", Q1)
print("Q2:", Q2)
print("Q3:", Q3)
```

Output:

```text
Q1: 30.0
Q2: 50.0
Q3: 70.0
```

Why is the output different from our manual calculation?

Because NumPy's default percentile method uses linear interpolation, whereas our manual example used the median-of-halves method.

Both are recognized quartile conventions. Always check which method your software or textbook uses.

### Definition

Quartiles are statistical measures that divide an ordered dataset into four parts, with approximately 25% of observations in each part.

---

## 2.3 Relationship Between Percentiles and Quartiles

Quartiles are special percentiles.

| Quartile | Percentile | Meaning |
|---|---|---|
| Q1 | P25 | 25th percentile |
| Q2 | P50 | 50th percentile |
| Q3 | P75 | 75th percentile |

### Remember

```text
Q1 = 25th Percentile

Q2 = 50th Percentile = Median

Q3 = 75th Percentile
```

### Flowchart

```mermaid
flowchart TD
    A["Ordered Dataset"] --> B["Calculate Percentiles"]
    B --> C["25th Percentile = Q1"]
    B --> D["50th Percentile = Q2"]
    B --> E["75th Percentile = Q3"]
    C --> F["Divide Data into Four Parts"]
    D --> F
    E --> F
```

---

# 3. What is Five Number Summary?

## 3.1 In-depth Explanation

The Five Number Summary is a statistical technique used to summarize the distribution of a dataset using five important values.

In simple words, instead of analyzing every observation individually, we use five numbers to understand the overall distribution of the data.

The Five Number Summary consists of:

1. Minimum
2. First Quartile (Q1)
3. Median (Q2)
4. Third Quartile (Q3)
5. Maximum

### Understanding the Five Values

#### 1. Minimum

The Minimum is the smallest value in the dataset.

#### 2. First Quartile (Q1)

Q1 represents the 25th percentile.

Approximately 25% of observations are at or below Q1.

#### 3. Median (Q2)

The Median represents the middle value of the ordered dataset.

It is also the 50th percentile.

#### 4. Third Quartile (Q3)

Q3 represents the 75th percentile.

Approximately 75% of observations are at or below Q3.

#### 5. Maximum

The Maximum is the largest value in the dataset.

---

## 3.2 Example of Five Number Summary

Consider the following dataset:

```python
data = [10, 20, 30, 40, 50, 60, 70, 80, 90]
```

The data is already sorted.

Let's calculate the Five Number Summary using the median-of-halves method.

### Step 1: Find Minimum

```text
Minimum = 10
```

### Step 2: Find Q1

Lower half:

```text
10, 20, 30, 40
```

Q1:

```text
Q1 = (20 + 30) / 2

Q1 = 25
```

### Step 3: Find Median (Q2)

Middle value:

```text
Q2 = 50
```

### Step 4: Find Q3

Upper half:

```text
60, 70, 80, 90
```

Q3:

```text
Q3 = (70 + 80) / 2

Q3 = 75
```

### Step 5: Find Maximum

```text
Maximum = 90
```

### Final Five Number Summary

| Measure | Value |
|---|---:|
| Minimum | 10 |
| Q1 | 25 |
| Median (Q2) | 50 |
| Q3 | 75 |
| Maximum | 90 |

---

## 3.3 Graphical Representation: Box Plot

A Box Plot, also called a Box-and-Whisker Plot, is a graphical representation of the Five Number Summary.

It helps us understand:

1. Data distribution.
2. Median.
3. Spread of data.
4. Potential outliers.
5. Skewness.

### Box Plot Structure

```text
Minimum       Q1          Median       Q3       Maximum
   |-----------[============|===========]----------|
```

Explanation:

- Left whisker: Extends towards the lower end of the data.
- Left edge of box: Q1.
- Middle line: Median.
- Right edge of box: Q3.
- Right whisker: Extends towards the upper end of the data.

Important: In a conventional Tukey box plot, whiskers generally extend to the most extreme observations within 1.5 × IQR of the quartiles. They do not necessarily reach the actual minimum and maximum when outliers exist.

### Python Implementation

```python
import matplotlib.pyplot as plt

data = [10, 20, 30, 40, 50, 60, 70, 80, 90]

plt.boxplot(data)

plt.title("Five Number Summary - Box Plot")

plt.ylabel("Values")

plt.show()
```

---

## 3.4 Interquartile Range (IQR)

IQR is an important concept associated with Quartiles and the Five Number Summary.

IQR stands for Interquartile Range.

It measures the spread of the middle 50% of the observations.

### Formula

```text
IQR = Q3 - Q1
```

Using our previous example:

```text
Q1 = 25

Q3 = 75
```

Therefore:

```text
IQR = 75 - 25

IQR = 50
```

### Why is IQR important?

IQR is useful for detecting potential outliers.

It is less affected by extreme values than the range.

### Outlier Detection Formula

Lower Bound:

```text
Lower Bound = Q1 - 1.5 × IQR
```

Upper Bound:

```text
Upper Bound = Q3 + 1.5 × IQR
```

Any observation below the lower bound or above the upper bound is considered a potential outlier under this rule.

### Example

Suppose:

```text
Q1 = 25

Q3 = 75

IQR = 50
```

Lower Bound:

```text
= 25 - (1.5 × 50)

= 25 - 75

= -50
```

Upper Bound:

```text
= 75 + (1.5 × 50)

= 75 + 75

= 150
```

Therefore:

```text
Lower Bound = -50

Upper Bound = 150
```

Any value below -50 or above 150 is flagged as a potential outlier.

---

## 3.5 Python Implementation of Five Number Summary

```python
import numpy as np

data = [10, 20, 30, 40, 50, 60, 70, 80, 90]

minimum = np.min(data)

Q1 = np.percentile(data, 25)

median = np.percentile(data, 50)

Q3 = np.percentile(data, 75)

maximum = np.max(data)

print("Minimum:", minimum)

print("Q1:", Q1)

print("Median:", median)

print("Q3:", Q3)

print("Maximum:", maximum)

IQR = Q3 - Q1

print("IQR:", IQR)
```

Output:

```text
Minimum: 10
Q1: 30.0
Median: 50.0
Q3: 70.0
Maximum: 90
IQR: 40.0
```

Note: NumPy uses its default linear interpolation method. The output differs from the earlier median-of-halves calculation because quartile conventions differ.

---

## 3.6 Applications of Five Number Summary

1. Understanding the distribution of data.
2. Identifying potential outliers.
3. Comparing different datasets.
4. Understanding data variability.
5. Creating Box Plots.
6. Performing Exploratory Data Analysis (EDA).
7. Detecting unusual values during Machine Learning preprocessing.

---

# 4. Comparison of All Three Concepts

| Concept | Meaning | Main Purpose |
|---|---|---|
| Random Variable | Numerical variable representing the outcome of a random experiment. | Represent uncertainty mathematically. |
| Percentile | Value below which a specified percentage of observations falls. | Understand relative positions in data. |
| Quartile | Divides ordered data into four parts. | Understand data distribution. |
| Five Number Summary | Summary using Minimum, Q1, Median, Q3, and Maximum. | Understand the spread and distribution of data. |

---

# 5. Key Takeaways

### Random Variable

- A variable whose value depends on a random experiment.
- Two major types: Discrete and Continuous.
- Discrete variables represent countable values.
- Continuous variables represent measurable values.
- PMF is used for discrete random variables.
- PDF is used for continuous random variables.

### Percentiles and Quartiles

- Percentiles divide ordered data into 100 parts.
- Quartiles divide ordered data into four parts.
- Q1 = P25.
- Q2 = P50 = Median.
- Q3 = P75.

### Five Number Summary

- Minimum.
- First Quartile (Q1).
- Median (Q2).
- Third Quartile (Q3).
- Maximum.

### Important Formula Sheet

| Concept | Formula |
|---|---|
| Mean | Sum of observations / Number of observations |
| Range | Maximum - Minimum |
| Variance | Average squared deviation from the mean |
| Standard Deviation | Square root of Variance |
| IQR | Q3 - Q1 |
| Lower Outlier Bound | Q1 - 1.5 × IQR |
| Upper Outlier Bound | Q3 + 1.5 × IQR |

---

# 6. Interview Questions

**Q1. What is a Random Variable?**

Answer: A Random Variable is a numerical variable whose value depends on the outcome of a random experiment.

**Q2. What are the types of Random Variables?**

Answer:
1. Discrete Random Variable.
2. Continuous Random Variable.

**Q3. What is the difference between Discrete and Continuous Random Variables?**

Answer: A Discrete Random Variable takes distinct countable values, whereas a Continuous Random Variable can take any value within a specified interval.

**Q4. What is PMF?**

Answer: PMF stands for Probability Mass Function. It gives the probability that a discrete random variable takes a particular value.

**Q5. What is PDF?**

Answer: PDF stands for Probability Density Function. It describes the probability density of a continuous random variable.

**Q6. What is a Percentile?**

Answer: A Percentile is a statistical measure that indicates the value below which a specified percentage of observations falls.

**Q7. What is the 50th Percentile?**

Answer: The 50th percentile is the median of the dataset.

**Q8. What are Quartiles?**

Answer: Quartiles divide an ordered dataset into four parts, each containing approximately 25% of the observations.

**Q9. What is the relationship between Quartiles and Percentiles?**

Answer:
- Q1 = 25th percentile.
- Q2 = 50th percentile.
- Q3 = 75th percentile.

**Q10. What is the Five Number Summary?**

Answer: The Five Number Summary is a statistical summary consisting of Minimum, Q1, Median, Q3, and Maximum.

**Q11. What is IQR?**

Answer: IQR stands for Interquartile Range. It measures the spread of the middle 50% of observations and is calculated as Q3 - Q1.

**Q12. Why do we use Box Plots?**

Answer: Box Plots are used to visualize the Five Number Summary, understand data distribution, compare datasets, and identify potential outliers.

---

# 7. Final Definitions

### Random Variable

A Random Variable is a numerical variable whose value is determined by the outcome of a random experiment.

### Discrete Random Variable

A Discrete Random Variable is a random variable that takes a finite or countably infinite number of distinct numerical values.

### Continuous Random Variable

A Continuous Random Variable is a random variable that can take any value within a specified interval and is described using a probability density function.

### Percentile

A Percentile is a statistical measure that indicates the value below which a specified percentage of observations in an ordered dataset falls.

### Quartiles

Quartiles are statistical measures that divide an ordered dataset into four parts, with approximately 25% of observations in each part.

### Five Number Summary

The Five Number Summary is a statistical method used to summarize a dataset using five values: Minimum, First Quartile (Q1), Median (Q2), Third Quartile (Q3), and Maximum.

### Interquartile Range (IQR)

Interquartile Range is a measure of statistical dispersion representing the spread of the middle 50% of observations, calculated by subtracting Q1 from Q3.

-----------------------------------------------------------------------------



# Covariance and Correlation in Statistics

# 1. What is Covariance?

## 1.1 In-depth Explanation

Covariance is a statistical measure used to identify how two variables change together.

In simple words, Covariance tells us whether two variables move in the same direction or in opposite directions.

Let's understand with an example.

Suppose we have two variables:

- X = Number of hours studied.
- Y = Marks obtained by students.

Consider the following data:

| Student | Study Hours (X) | Marks (Y) |
|---|---:|---:|
| A | 1 | 30 |
| B | 2 | 40 |
| C | 3 | 50 |
| D | 4 | 60 |
| E | 5 | 70 |

Observe the relationship:

- When study hours increase, marks also increase.
- Both variables move in the same direction.

Therefore, their Covariance is positive.

### Why do we need Covariance?

Covariance helps us:

1. Understand the relationship between two variables.
2. Identify whether variables move in the same or opposite directions.
3. Analyze relationships between features.
4. Understand dependencies between variables.
5. Perform statistical analysis in Machine Learning.

---

## 1.2 Types of Covariance

Covariance can be classified into three cases.

### A. Positive Covariance

When two variables increase or decrease together, their covariance is positive.

Example:

- Study hours increase.
- Marks increase.

Another example:

- Height increases.
- Weight generally tends to increase.

Graph:

```text
Y
|
|             *
|          *
|       *
|    *
| *
|________________ X
```

Interpretation:

Both variables move in the same direction.

### B. Negative Covariance

When one variable increases while the other decreases, their covariance is negative.

Example:

- Product price increases.
- Demand generally decreases.

Another example:

- Speed increases.
- Travel time for a fixed distance decreases.

Graph:

```text
Y
|
| *
|    *
|       *
|          *
|             *
|________________ X
```

Interpretation:

The variables move in opposite directions.

### C. Zero Covariance

When two variables have zero covariance, there is no linear co-movement between them in the dataset.

Example:

- Shoe size.
- Daily temperature.

These variables may have no meaningful linear relationship.

Graph (one possible pattern):

```text
Y
|
|    *       *
| *      *
|       *
|   *       *
|      *       *
|________________ X
```

Important: Zero covariance does not necessarily mean that two variables are completely independent. They may have a nonlinear relationship.

---

## 1.3 Mathematical Formula of Covariance

For Population Covariance:

Cov(X,Y) = Σ[(Xi - μx)(Yi - μy)] / N

For Sample Covariance:

Cov(X,Y) = Σ[(Xi - X̄)(Yi - Ȳ)] / (n - 1)

Where:

- Xi = Individual value of variable X.
- Yi = Individual value of variable Y.
- μx = Population mean of X.
- μy = Population mean of Y.
- X̄ = Sample mean of X.
- Ȳ = Sample mean of Y.
- N = Population size.
- n = Sample size.

Important:

- Population covariance divides by N.
- Sample covariance divides by n - 1.

---

## 1.4 Practical Numerical Example of Covariance

Consider the following dataset:

| Student | X (Study Hours) | Y (Marks) |
|---|---:|---:|
| A | 1 | 30 |
| B | 2 | 40 |
| C | 3 | 50 |
| D | 4 | 60 |
| E | 5 | 70 |

### Step 1: Calculate Mean of X

Mean of X:

= (1 + 2 + 3 + 4 + 5) / 5

= 15 / 5

= 3

### Step 2: Calculate Mean of Y

Mean of Y:

= (30 + 40 + 50 + 60 + 70) / 5

= 250 / 5

= 50

### Step 3: Calculate Deviations and Their Products

| X | Y | X - Mean(X) | Y - Mean(Y) | Product |
|---:|---:|---:|---:|---:|
| 1 | 30 | -2 | -20 | 40 |
| 2 | 40 | -1 | -10 | 10 |
| 3 | 50 | 0 | 0 | 0 |
| 4 | 60 | 1 | 10 | 10 |
| 5 | 70 | 2 | 20 | 40 |
| **Total** | | | | **100** |

### Step 4: Calculate Population Covariance

Cov(X,Y) = Sum of Products / N

= 100 / 5

= 20

Therefore:

Population Covariance = 20

If we calculate Sample Covariance:

= 100 / (5 - 1)

= 25

Therefore:

Sample Covariance = 25

### Interpretation

Both values are positive.

Therefore, study hours and marks move in the same direction in this dataset.

---

# 2. What is Correlation?

## 2.1 In-depth Explanation

Correlation is a statistical measure used to determine the strength and direction of the relationship between two variables.

In simple words, Correlation tells us:

1. Whether two variables are related.
2. Whether the relationship is positive or negative.
3. How strong their linear relationship is.

Let's consider the same example.

- X = Study Hours.
- Y = Marks.

As study hours increase, marks also increase.

This indicates a positive correlation.

Unlike covariance, correlation gives us a standardized value between -1 and +1.

### Why do we need Correlation?

Correlation is useful because:

1. It helps identify relationships between features.
2. It helps understand which variables are associated.
3. It supports feature selection.
4. It helps detect multicollinearity.
5. It is useful in Exploratory Data Analysis.
6. It helps understand patterns in datasets.

---

## 2.2 Types of Correlation

There are three basic types based on the direction and strength of linear relationships.

### A. Positive Correlation

When one variable increases, the other variable also tends to increase.

Example:

- Study hours increase.
- Marks tend to increase.

Correlation coefficient:

0 < r <= 1

Graph:

```text
Y
|
|             *
|          *
|       *
|    *
| *
|________________ X
```

Interpretation:

Both variables move in the same direction.

### B. Negative Correlation

When one variable increases, the other variable tends to decrease.

Example:

- Product price increases.
- Demand tends to decrease.

Correlation coefficient:

-1 <= r < 0

Graph:

```text
Y
|
| *
|    *
|       *
|          *
|             *
|________________ X
```

Interpretation:

Both variables move in opposite directions.

### C. Zero Linear Correlation

When the correlation coefficient is approximately zero, there is no linear relationship between the variables.

Example:

- Shoe size.
- Daily temperature.

Correlation coefficient:

r = 0

Graph (one possible pattern):

```text
Y
|
|    *       *
| *      *
|       *
|   *       *
|      *       *
|________________ X
```

Important:

Zero correlation does not mean there is no relationship of any kind. A nonlinear relationship may still exist.

---

## 2.3 Strength of Correlation

The correlation coefficient ranges between -1 and +1.

| Correlation Value | Interpretation |
|---|---|
| +1 | Perfect positive linear correlation |
| +0.9 | Very strong positive linear correlation |
| +0.7 | Strong positive linear correlation |
| +0.5 | Moderate positive linear correlation |
| +0.2 | Weak positive linear correlation |
| 0 | No linear correlation |
| -0.2 | Weak negative linear correlation |
| -0.5 | Moderate negative linear correlation |
| -0.7 | Strong negative linear correlation |
| -0.9 | Very strong negative linear correlation |
| -1 | Perfect negative linear correlation |

Note: These strength labels are informal guidelines. Their interpretation depends on the subject area and data.

### Graphical Representation

```text
Negative Correlation          Positive Correlation

-1          0          +1
|-----------|-----------|
Perfect     No          Perfect
Negative    Linear      Positive
            Correlation
```

---

## 2.4 Mathematical Formula of Correlation

Pearson Correlation Coefficient:

r = Cov(X,Y) / (σx × σy)

Where:

- r = Correlation coefficient.
- Cov(X,Y) = Covariance between X and Y.
- σx = Standard deviation of X.
- σy = Standard deviation of Y.

Expanded Formula:

r = Σ[(Xi - X̄)(Yi - Ȳ)] / √[Σ(Xi - X̄)² × Σ(Yi - Ȳ)²]

Important:

Correlation is dimensionless, meaning it does not have any measurement unit.

---

## 2.5 Practical Numerical Example of Correlation

Consider the same dataset:

| X (Study Hours) | Y (Marks) |
|---:|---:|
| 1 | 30 |
| 2 | 40 |
| 3 | 50 |
| 4 | 60 |
| 5 | 70 |

From our previous calculation:

Sample Covariance = 25

### Step 1: Calculate Standard Deviation of X

X = [1, 2, 3, 4, 5]

Sample Standard Deviation:

σx = √2.5

σx = 1.5811

### Step 2: Calculate Standard Deviation of Y

Y = [30, 40, 50, 60, 70]

Sample Standard Deviation:

σy = √250

σy = 15.8114

### Step 3: Apply Correlation Formula

r = Cov(X,Y) / (σx × σy)

r = 25 / (1.5811 × 15.8114)

r = 25 / 25

r = 1

### Interpretation

Correlation = +1

This means that X and Y have a perfect positive linear relationship in this dataset.

As study hours increase, marks increase proportionally.

---

# 3. Types of Correlation Based on Statistical Methods

Apart from positive, negative, and zero correlation, there are different methods used to measure relationships.

### A. Pearson Correlation

Pearson Correlation measures the strength and direction of a linear relationship between two numerical variables.

Example:

- Study hours and marks.
- Height and weight.

Python:

```python
from scipy.stats import pearsonr

x = [1, 2, 3, 4, 5]
y = [30, 40, 50, 60, 70]

r, p_value = pearsonr(x, y)

print("Correlation:", r)
print("P-value:", p_value)
```

### B. Spearman Rank Correlation

Spearman Correlation measures the strength and direction of a monotonic relationship using the ranks of observations.

In simple words, instead of directly comparing numerical values, it compares their rankings.

Example:

- Relationship between students' ranks in two examinations.
- Relationship between customer satisfaction rankings and product rankings.

Python:

```python
from scipy.stats import spearmanr

x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]

r, p_value = spearmanr(x, y)

print("Spearman Correlation:", r)
print("P-value:", p_value)
```

### C. Kendall Rank Correlation

Kendall Correlation measures the strength of association between two ranked variables by comparing concordant and discordant pairs.

It is useful for ordinal data and rank-based relationships.

Python:

```python
from scipy.stats import kendalltau

x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]

r, p_value = kendalltau(x, y)

print("Kendall Correlation:", r)
print("P-value:", p_value)
```

---

# 4. Difference Between Covariance and Correlation

This is one of the most important interview questions.

| Covariance | Correlation |
|---|---|
| Measures how two variables vary together. | Measures the strength and direction of their linear relationship. |
| Indicates positive or negative direction. | Indicates direction and standardized strength. |
| Has measurement units. | Has no measurement units. |
| Value is not restricted to a fixed range. | Value ranges from -1 to +1. |
| Magnitude depends on the scales of variables. | Standardized and unaffected by positive changes in measurement units. |
| Difficult to compare across differently scaled datasets. | Easier to compare across datasets. |

### Simple Difference to Remember

```text
Covariance = Direction of Relationship

Correlation = Direction + Strength of Linear Relationship
```

---

# 5. Covariance vs Correlation: Flowchart

```mermaid
flowchart TD
    A["Two Variables X and Y"] --> B["Analyze Their Relationship"]
    B --> C["Covariance"]
    B --> D["Correlation"]

    C --> E["Positive"]
    C --> F["Negative"]
    C --> G["Zero"]

    D --> H["Calculate Standardized Relationship"]
    H --> I["Value Between -1 and +1"]
    I --> J["Determine Direction and Strength"]
```

---

# 6. Python Implementation

## Example 1: Calculate Covariance Using NumPy

```python
import numpy as np

study_hours = [1, 2, 3, 4, 5]

marks = [30, 40, 50, 60, 70]

covariance = np.cov(study_hours, marks)

print(covariance)
```

Output:

```text
[[ 2.5  25. ]
 [25.  250. ]]
```

Explanation:

`np.cov()` returns a covariance matrix.

The matrix contains:

- Variance of X = 2.5
- Covariance of X and Y = 25
- Covariance of Y and X = 25
- Variance of Y = 250

By default, NumPy calculates sample covariance using n - 1.

## Example 2: Calculate Correlation Using NumPy

```python
import numpy as np

study_hours = [1, 2, 3, 4, 5]

marks = [30, 40, 50, 60, 70]

correlation = np.corrcoef(study_hours, marks)

print(correlation)
```

Output:

```text
[[1. 1.]
 [1. 1.]]
```

Explanation:

`np.corrcoef()` returns a correlation matrix.

The off-diagonal values represent the correlation between the two variables.

Here, correlation = 1.

## Example 3: Calculate Covariance and Correlation Using Pandas

```python
import pandas as pd

data = {
    "Study_Hours": [1, 2, 3, 4, 5],
    "Marks": [30, 40, 50, 60, 70]
}

df = pd.DataFrame(data)

print("Covariance:")
print(df.cov())

print("\nCorrelation:")
print(df.corr())
```

---

# 7. Graphical Visualization Using Matplotlib and Seaborn

Scatter plots are useful for visualizing relationships between two numerical variables.

```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

data = {
    "Study_Hours": [1, 2, 3, 4, 5],
    "Marks": [30, 40, 50, 60, 70]
}

df = pd.DataFrame(data)

sns.scatterplot(
    data=df,
    x="Study_Hours",
    y="Marks"
)

plt.title("Study Hours vs Marks")

plt.show()
```

### Correlation Heatmap

A Correlation Heatmap visually represents correlation coefficients between multiple variables.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Study_Hours": [1, 2, 3, 4, 5],
    "Marks": [30, 40, 50, 60, 70],
    "Sleep_Hours": [8, 7, 7, 6, 5]
}

df = pd.DataFrame(data)

correlation = df.corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.show()
```

### What is a Correlation Heatmap?

A Correlation Heatmap is a graphical representation of correlation coefficients using different colours.

It helps us identify:

- Strong positive relationships.
- Strong negative relationships.
- Weak relationships.
- Potentially redundant features.

---

# 8. Applications in Machine Learning

Covariance and Correlation are useful in different Machine Learning tasks.

### 1. Exploratory Data Analysis (EDA)

They help us understand the relationships between different features.

### 2. Feature Selection

Correlation can help identify features that are highly associated with the target variable.

However, correlation alone does not establish that a feature is useful for prediction.

### 3. Multicollinearity Detection

Correlation helps identify highly correlated independent variables.

For example:

- House area in square feet.
- House area in square metres.

These features contain almost the same information.

### 4. Principal Component Analysis (PCA)

Covariance matrices are used in PCA to understand how numerical features vary together and to calculate principal components.

### 5. Data Understanding

They help identify patterns and dependencies between variables before model training.

---

# 9. Important Points to Remember

1. Covariance measures how two variables change together.
2. Positive covariance indicates movement in the same direction.
3. Negative covariance indicates movement in opposite directions.
4. Zero covariance means no linear co-movement in the dataset.
5. Correlation measures the strength and direction of a linear relationship.
6. Correlation always lies between -1 and +1.
7. Pearson correlation measures linear association.
8. Spearman correlation measures monotonic association using ranks.
9. Kendall correlation measures rank association using pairs.
10. Correlation does not imply causation.
11. Covariance and correlation are useful in EDA and Machine Learning.
12. Correlation matrices and heatmaps help analyze multiple features.

---

# 10. Interview Questions

**Q1. What is Covariance?**

Answer: Covariance is a statistical measure that determines how two variables change together and indicates whether they move in the same or opposite directions.

**Q2. What is Correlation?**

Answer: Correlation is a statistical measure that determines the strength and direction of the linear relationship between two variables.

**Q3. What is the range of Correlation?**

Answer: The correlation coefficient ranges from -1 to +1.

**Q4. What does positive covariance indicate?**

Answer: Positive covariance indicates that two variables tend to move in the same direction.

**Q5. What does negative covariance indicate?**

Answer: Negative covariance indicates that two variables tend to move in opposite directions.

**Q6. What does zero correlation mean?**

Answer: Zero correlation indicates that there is no linear relationship between the variables. However, a nonlinear relationship may still exist.

**Q7. What is Pearson Correlation?**

Answer: Pearson Correlation measures the strength and direction of the linear relationship between two numerical variables.

**Q8. What is Spearman Correlation?**

Answer: Spearman Correlation measures the strength and direction of a monotonic relationship using the ranks of observations.

**Q9. What is the difference between Covariance and Correlation?**

Answer: Covariance indicates how two variables vary together, whereas correlation measures the standardized strength and direction of their linear relationship.

**Q10. Does correlation imply causation?**

Answer: No. Correlation indicates an association between variables but does not establish that one variable causes changes in another.

**Q11. What is a Correlation Heatmap?**

Answer: A Correlation Heatmap is a graphical representation of correlation coefficients between multiple variables using colours.

**Q12. How is Covariance used in PCA?**

Answer: PCA uses the covariance matrix to understand how features vary together and to identify directions of maximum variance.

---

# 11. Final Definitions

### Covariance

Covariance is a statistical measure used to determine how two variables vary together. A positive value indicates that they tend to move in the same direction, while a negative value indicates that they tend to move in opposite directions.

### Correlation

Correlation is a standardized statistical measure that determines the strength and direction of the linear relationship between two variables. Its coefficient ranges from -1 to +1.

### Pearson Correlation

Pearson Correlation is a statistical method used to measure the strength and direction of the linear relationship between two numerical variables.

### Spearman Correlation

Spearman Correlation is a non-parametric statistical measure used to determine the strength and direction of a monotonic relationship between two variables based on their ranks.

### Correlation Heatmap

A Correlation Heatmap is a graphical representation of correlation coefficients between multiple variables using different colours.

