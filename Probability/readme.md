
# Probability and Different Types of Events

## 1. What is Probability?

Probability is the mathematical measure of how likely an event is to happen.

In simple words, probability tells us the chance of something happening.

For example:
- Tossing a coin and getting Heads.
- Rolling a dice and getting 6.
- Drawing a red card from a deck of cards.

### Probability Formula

Probability of an event A:

P(A) = Number of favourable outcomes / Total number of possible outcomes

### Example

Suppose we roll a fair dice.

Possible outcomes = {1, 2, 3, 4, 5, 6}

What is the probability of getting an even number?

Favourable outcomes = {2, 4, 6} = 3

Total outcomes = 6

P(Even number) = 3/6 = 1/2 = 0.5

Therefore, the probability of getting an even number is 0.5 or 50%.

### Range of Probability

0 ≤ P(A) ≤ 1

- P(A) = 0: Impossible event.
- P(A) = 1: Certain event.
- P(A) = 0.5: Event has a 50% chance of occurring.

---

## 2. What is an Event?

An event is a particular outcome or a collection of outcomes that we are interested in during a random experiment.

Example:

When rolling a dice:

Sample space S = {1, 2, 3, 4, 5, 6}

Event A = Getting an even number = {2, 4, 6}

Event B = Getting a number greater than 4 = {5, 6}

There are different types of events in probability.

---

## 3. Mutually Exclusive Events

### Meaning

Two or more events are called mutually exclusive events when they cannot happen at the same time.

In simple words, if one event occurs, the other event cannot occur in the same experiment.

### Example 1: Tossing a Coin

When tossing a coin:

- Event A = Getting Heads.
- Event B = Getting Tails.

We cannot get both Heads and Tails in a single toss.

Therefore, A and B are mutually exclusive events.

### Example 2: Rolling a Dice

- Event A = Getting 2.
- Event B = Getting 5.

In a single dice roll, we cannot get both 2 and 5.

Therefore, they are mutually exclusive.

### Formula

P(A ∩ B) = 0

For mutually exclusive events:

P(A ∪ B) = P(A) + P(B)

Here:
- ∩ means AND (both events occur).
- ∪ means OR (at least one event occurs).

### Flowchart

A and B cannot occur together.

A occurs OR B occurs, but not both.

---

## 4. Non-Mutually Exclusive Events

### Meaning

Two events are called non-mutually exclusive when they can happen at the same time.

In simple words, both events may share one or more common outcomes.

### Example: Rolling a Dice

Consider:

- Event A = Getting an even number = {2, 4, 6}.
- Event B = Getting a number greater than 3 = {4, 5, 6}.

Common outcomes = {4, 6}.

Both events can happen together when the result is 4 or 6.

Therefore, these are non-mutually exclusive events.

### Formula

P(A ∪ B) = P(A) + P(B) - P(A ∩ B)

Why do we subtract P(A ∩ B)?

Because the common outcomes are counted twice when adding P(A) and P(B). So, we subtract them once.

### Example Calculation

P(A) = 3/6

P(B) = 3/6

P(A ∩ B) = 2/6

P(A ∪ B) = 3/6 + 3/6 - 2/6

P(A ∪ B) = 4/6 = 2/3

Therefore, the probability of getting an even number OR a number greater than 3 is 2/3.

---

## 5. Independent Events

### Meaning

Two events are called independent when the occurrence of one event does not affect the probability of the other event.

In simple words, the result of the first event does not change the chances of the second event.

### Example: Tossing a Coin Twice

Suppose we toss a coin twice.

- Event A = Getting Heads on the first toss.
- Event B = Getting Heads on the second toss.

The first toss does not affect the second toss.

Therefore, A and B are independent events.

P(A) = 1/2

P(B) = 1/2

Probability of getting Heads in both tosses:

P(A ∩ B) = P(A) × P(B)

P(A ∩ B) = 1/2 × 1/2 = 1/4

### Formula

P(A ∩ B) = P(A) × P(B)

Another way to identify independent events:

P(A | B) = P(A)

This means the probability of A remains unchanged even when B has occurred.

---

## 6. Dependent Events

### Meaning

Two events are called dependent when the occurrence of one event affects the probability of the other event.

In simple words, the result of the first event changes the chances of the second event.

### Example: Drawing Cards Without Replacement

Suppose we have a deck of 52 cards.

We draw two cards one after another without replacing the first card.

- Event A = First card is an Ace.
- Event B = Second card is an Ace.

Initially, there are 4 Aces among 52 cards.

P(A) = 4/52

If the first card is an Ace, only 3 Aces remain among 51 cards.

P(B | A) = 3/51

Therefore:

P(A ∩ B) = P(A) × P(B | A)

P(A ∩ B) = (4/52) × (3/51)

P(A ∩ B) = 1/221

These are dependent events because drawing the first Ace changes the probability of drawing another Ace.

### Formula

P(A ∩ B) = P(A) × P(B | A)

Where:

P(B | A) = Probability of event B occurring, given that event A has already occurred.

---

## 7. Multiplication Rule of Probability

### Meaning

The multiplication rule is used to calculate the probability that two or more events occur together.

In simple words, it helps us calculate the probability of event A AND event B happening.

There are two important cases.

### Case 1: Independent Events

When two events are independent, multiply their individual probabilities.

Formula:

P(A ∩ B) = P(A) × P(B)

Example:

Toss a coin twice.

Find the probability of getting Heads in both tosses.

P(A) = 1/2

P(B) = 1/2

P(A ∩ B) = 1/2 × 1/2

P(A ∩ B) = 1/4

Answer = 25%.

### Case 2: Dependent Events

When two events are dependent, multiply the probability of the first event by the conditional probability of the second event.

Formula:

P(A ∩ B) = P(A) × P(B | A)

Example:

A bag contains 5 red balls and 3 blue balls.

We randomly draw two balls without replacement.

Find the probability that both balls are red.

Total balls = 8

First draw:

P(A) = 5/8

After drawing one red ball:

Remaining red balls = 4

Remaining total balls = 7

Second draw:

P(B | A) = 4/7

Therefore:

P(A ∩ B) = 5/8 × 4/7

P(A ∩ B) = 20/56 = 5/14

Answer = 5/14.

---

## 8. Difference Between Different Events

| Event Type | Meaning | Formula |
|---|---|---|
| Mutually Exclusive | Cannot occur together | P(A ∩ B) = 0 |
| Non-Mutually Exclusive | Can occur together | P(A ∪ B) = P(A) + P(B) - P(A ∩ B) |
| Independent | One event does not affect another | P(A ∩ B) = P(A) × P(B) |
| Dependent | One event affects another | P(A ∩ B) = P(A) × P(B \| A) |

### Important Difference

Mutually exclusive and independent events are NOT the same.

- Mutually exclusive events cannot occur together.
- Independent events do not affect each other's probabilities.

In fact, two mutually exclusive events with non-zero probabilities cannot be independent.

---

## 9. Quick Visual Flowchart

```mermaid
flowchart TD
    A[Probability] --> B[Types of Events]

    B --> C[Mutually Exclusive]
    B --> D[Non-Mutually Exclusive]
    B --> E[Independent]
    B --> F[Dependent]

    C --> G[Cannot occur together]
    D --> H[Can occur together]

    E --> I[One event does not affect the other]
    F --> J[One event affects the other]

    I --> K[Multiply individual probabilities]
    J --> L[Multiply using conditional probability]
```

---

## 10. Practice Problems

### Problem 1: Mutually Exclusive Events

A fair dice is rolled once.

Find the probability of getting either 2 or 5.

Solution:

P(A) = 1/6

P(B) = 1/6

Since the events are mutually exclusive:

P(A ∪ B) = P(A) + P(B)

= 1/6 + 1/6

= 2/6 = 1/3

Answer = 1/3.

### Problem 2: Non-Mutually Exclusive Events

A fair dice is rolled once.

Find the probability of getting an even number or a number greater than 3.

Solution:

A = {2, 4, 6}

B = {4, 5, 6}

P(A) = 3/6

P(B) = 3/6

P(A ∩ B) = 2/6

P(A ∪ B) = 3/6 + 3/6 - 2/6

Answer = 4/6 = 2/3.

### Problem 3: Independent Events

A coin is tossed twice.

Find the probability of getting Tails in both tosses.

Solution:

P(A) = 1/2

P(B) = 1/2

P(A ∩ B) = P(A) × P(B)

= 1/2 × 1/2

Answer = 1/4.

### Problem 4: Dependent Events

A bag contains 4 red balls and 6 blue balls.

Two balls are drawn without replacement.

Find the probability that both balls are red.

Solution:

P(First red) = 4/10

P(Second red | First red) = 3/9

P(Both red) = 4/10 × 3/9

Answer = 12/90 = 2/15.

---

## 11. Final Definitions

1. Probability: A numerical measure of the likelihood of an event occurring.

2. Event: A specific outcome or collection of outcomes of a random experiment.

3. Mutually Exclusive Events: Events that cannot occur simultaneously.

4. Non-Mutually Exclusive Events: Events that can occur simultaneously.

5. Independent Events: Events where the occurrence of one does not affect the probability of the other.

6. Dependent Events: Events where the occurrence of one affects the probability of the other.

7. Multiplication Rule: A probability rule used to calculate the probability of two or more events occurring together.

8. Conditional Probability: The probability of an event occurring given that another event has already occurred.

### Most Important Formulas to Remember

1. Basic Probability:

P(A) = Favourable outcomes / Total possible outcomes

2. Mutually Exclusive Events:

P(A ∪ B) = P(A) + P(B)

3. Non-Mutually Exclusive Events:

P(A ∪ B) = P(A) + P(B) - P(A ∩ B)

4. Independent Events:

P(A ∩ B) = P(A) × P(B)

5. Dependent Events:

P(A ∩ B) = P(A) × P(B | A)

6. Conditional Probability:

P(B | A) = P(A ∩ B) / P(A), provided P(A) > 0.

------------------------------------------------------------------



# Probability Functions: PMF, PDF and CDF

# 1. Probability Mass Function (PMF)

## 1.1 What is a Probability Mass Function?

A **Probability Mass Function (PMF)** is a mathematical function used to calculate the probability of each individual value of a **discrete random variable**.

In simple words, PMF tells us the probability of getting a particular value when the possible outcomes are countable.

### Example

Consider rolling a fair six-sided dice.

Possible outcomes:

S = {1, 2, 3, 4, 5, 6}

Each outcome has an equal probability of occurring.

- Probability of getting 1 = 1/6.
- Probability of getting 2 = 1/6.
- Probability of getting 3 = 1/6.
- Probability of getting 4 = 1/6.
- Probability of getting 5 = 1/6.
- Probability of getting 6 = 1/6.

PMF helps us calculate the probability of each individual outcome.

## 1.2 Why Do We Need PMF?

PMF is useful when:

1. We are working with discrete random variables.
2. We want to calculate the probability of individual outcomes.
3. We want to understand the distribution of discrete data.
4. We are building probabilistic models.

Examples of discrete random variables:

- Number of students in a classroom.
- Number of heads obtained when tossing a coin.
- Number of defective products.
- Result of rolling a dice.

## 1.3 PMF Formula

P(X = x) = pX(x)

### In Human-Readable Words

Probability that random variable X takes a particular value x is equal to the PMF of X at that value.

### Important Properties

**Property 1: Every probability must be between 0 and 1.**

0 ≤ pX(x) ≤ 1

**Property 2: The sum of probabilities of all possible values must be 1.**

Σ pX(x) = 1

**Property 3:** PMF is used for discrete random variables.

## 1.4 Diagram of PMF

Consider a fair dice. Each outcome has a probability of 1/6.

```text
Probability
    |
1/6 |  |    |    |    |    |    |
    |  |    |    |    |    |    |
    |__|____|____|____|____|____|_____ Outcome
       1    2    3    4    5    6

Each bar represents the probability
of an individual dice outcome.
```

Understanding the diagram:

- X-axis represents individual outcomes.
- Y-axis represents their probabilities.
- Each bar represents the probability of getting that particular outcome.

## 1.5 Python Implementation

```python
import matplotlib.pyplot as plt

outcomes = [1, 2, 3, 4, 5, 6]
probabilities = [1/6] * 6

plt.bar(outcomes, probabilities)

plt.xlabel("Dice Outcome")
plt.ylabel("Probability")
plt.title("Probability Mass Function")

plt.show()
```

## 1.6 Example Problem

**Question:** A fair dice is rolled once. Find the probability of getting an even number using PMF.

### Solution

Possible outcomes:

S = {1, 2, 3, 4, 5, 6}

Even outcomes = {2, 4, 6}

Each outcome has a probability of 1/6.

Therefore:

P(X = 2) = 1/6

P(X = 4) = 1/6

P(X = 6) = 1/6

Probability of getting an even number:

P(X = 2) + P(X = 4) + P(X = 6)

= 1/6 + 1/6 + 1/6

= 3/6

= 1/2

= 0.5

**Final Answer: 50%**

### Definition

A Probability Mass Function is a function that assigns probabilities to individual possible values of a discrete random variable.

---

# 2. Probability Density Function (PDF)

## 2.1 What is a Probability Density Function?

A **Probability Density Function (PDF)** is a mathematical function used to describe the probability distribution of a **continuous random variable**.

In simple words, PDF tells us how probability is distributed across different values or intervals of a continuous variable.

Unlike discrete variables, continuous variables can take any value within a given range.

### Example

Consider the heights of students in a college.

A student's height could be:

- 160 cm
- 160.5 cm
- 160.55 cm
- 160.555 cm

There can be infinitely many possible values within a range.

Therefore, instead of calculating the probability of getting one exact height, PDF helps us calculate the probability that a student's height falls within a particular interval.

For example:

- Probability that height is between 160 cm and 170 cm.
- Probability that height is between 170 cm and 180 cm.

## 2.2 Why Do We Need PDF?

PDF is useful when:

1. We are working with continuous random variables.
2. We want to understand how continuous data is distributed.
3. We want to calculate probability over an interval.
4. We want to understand Normal or Gaussian distributions.
5. We are building probabilistic Machine Learning models.

Examples of continuous random variables:

- Height of students.
- Weight of people.
- Temperature.
- Time taken to complete a task.
- Blood pressure measurements.

## 2.3 PDF Formula

Probability that X lies between a and b:

P(a ≤ X ≤ b) = ∫ from a to b fX(x) dx

### In Human-Readable Words

Probability that X lies between a and b = Area under the probability density curve between a and b.

### Symbols

- X = Continuous random variable.
- fX(x) = Probability Density Function.
- a = Lower limit.
- b = Upper limit.
- ∫ = Integration, which calculates the area under a curve.

## 2.4 Important Properties of PDF

### Property 1: PDF is Always Non-Negative

fX(x) ≥ 0

The probability density function can never have a negative value.

### Property 2: Total Area Under the PDF Curve is Always 1

∫ from -∞ to +∞ fX(x) dx = 1

This means the total probability of all possible values is 1 or 100%.

### Property 3: Probability of an Exact Value is Zero

P(X = a) = 0

For a continuous random variable, the probability of getting one exact value is zero.

### Property 4: Probability is Calculated Using Area

P(a ≤ X ≤ b) = Area under the curve between a and b.

**Important:** The height of a PDF curve at a point is density, not the probability of that exact point. A PDF value can even be greater than 1, provided the total area remains 1.

## 2.5 Diagram of PDF

Consider a bell-shaped Normal Distribution.

```text
Probability Density
       |
       |              .-.
       |            .'   '.
       |          .'       '.
       |        .'           '.
       |      .'               '.
       |____.'___________________'.____ X
            a                   b

       Area between a and b
       represents probability.
```

Understanding the diagram:

- X-axis represents possible values of the continuous variable.
- Y-axis represents probability density.
- The entire area under the curve is 1.
- The area between two values represents the probability of the variable falling within that interval.

## 2.6 Python Implementation

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

x = np.linspace(-4, 4, 1000)

pdf = norm.pdf(x, loc=0, scale=1)

plt.plot(x, pdf)

plt.xlabel("X values")
plt.ylabel("Probability Density")
plt.title("Probability Density Function")

plt.show()
```

Here:

- norm.pdf() calculates the probability density.
- loc=0 represents the mean.
- scale=1 represents the standard deviation.

## 2.7 Example Problem

**Question:** Suppose a continuous random variable X follows a uniform distribution between 150 and 190. Find the probability that X lies between 160 and 180.

### Solution

Given:

- Lower limit = 150
- Upper limit = 190
- Required interval = 160 to 180

For a continuous uniform distribution:

PDF = 1 / (Upper limit - Lower limit)

= 1 / (190 - 150)

= 1/40

Now calculate the probability:

P(160 ≤ X ≤ 180)

= (180 - 160) / 40

= 20/40

= 0.5

**Final Answer: 50%**

### Interpretation

There is a 50% probability that the random variable X falls between 160 and 180 under the assumed uniform distribution.

### Definition

A Probability Density Function is a mathematical function that describes the probability density of a continuous random variable. Probability over an interval is calculated using the area under the PDF curve.

---

# 3. Cumulative Density Function

## 3.1 What is a Cumulative Density Function?

Here we need to understand one important terminology difference.

**Cumulative Density Function is not a separate standard probability function from Cumulative Distribution Function (CDF).**

In probability and statistics, the standard term is **Cumulative Distribution Function (CDF)**.

Sometimes people informally say cumulative density when referring to accumulated probability, but the correct standard term for this concept is CDF.

The PDF describes probability density, while the CDF describes accumulated probability.

### Example

Suppose X represents the height of students.

If we want to know:

- Probability that height is less than or equal to 160 cm.
- Probability that height is less than or equal to 170 cm.
- Probability that height is less than or equal to 180 cm.

We use the Cumulative Distribution Function.

## 3.2 How Does Cumulative Probability Work?

Suppose we have a continuous random variable.

As we move from the smallest possible value towards larger values, the CDF continuously accumulates probability.

For example, consider a uniform distribution between 150 cm and 190 cm.

- At 150 cm, accumulated probability = 0.
- At 160 cm, accumulated probability = 0.25.
- At 170 cm, accumulated probability = 0.50.
- At 180 cm, accumulated probability = 0.75.
- At 190 cm, accumulated probability = 1.

These values illustrate how cumulative probability increases.

## 3.3 Diagram of Cumulative Density and CDF

```text
Cumulative Probability
1.0 |                         ______
    |                     ___/
0.8 |                  __/
    |               __/
0.6 |            __/
    |         __/
0.4 |      __/
    |    _/
0.2 |  _/
    | /
0.0 |/____________________________ X
       150 160 170 180 190

The curve represents accumulated probability.
```

Understanding the diagram:

- X-axis represents possible values of X.
- Y-axis represents accumulated probability.
- The curve never decreases.
- The CDF starts near 0 and eventually reaches 1.

## 3.4 Important Clarification

There are two different concepts:

| PDF | CDF |
|---|---|
| Probability Density Function | Cumulative Distribution Function |
| Describes probability density | Describes accumulated probability |
| Probability is calculated through area | Probability is calculated directly |
| Used for continuous variables | Used for both discrete and continuous variables |

**Remember:** Cumulative Density Function is not another separate function that you need to learn. Learn CDF as the correct standard concept.

## 3.5 Example Problem

**Question:** A continuous random variable X follows a uniform distribution between 0 and 10. Find the cumulative probability at X = 6.

### Solution

Given:

- Minimum value = 0
- Maximum value = 10
- X = 6

For a uniform distribution:

CDF = (X - Minimum value) / (Maximum value - Minimum value)

Substitute the values:

F(6) = (6 - 0) / (10 - 0)

F(6) = 6/10

F(6) = 0.6

**Final Answer: 60%**

### Interpretation

There is a 60% probability that the random variable X takes a value less than or equal to 6.

### Definition

Cumulative density is sometimes used informally to describe accumulated probability, but the standard statistical term is Cumulative Distribution Function (CDF).

---

# 4. Cumulative Distribution Function (CDF)

## 4.1 What is a Cumulative Distribution Function?

A **Cumulative Distribution Function (CDF)** is a mathematical function that calculates the probability that a random variable takes a value less than or equal to a specified value.

In simple words, CDF tells us the total accumulated probability from the smallest possible value up to a particular value.

CDF can be used for both:

1. Discrete random variables.
2. Continuous random variables.

### Example

Suppose we roll a fair dice.

Possible outcomes:

S = {1, 2, 3, 4, 5, 6}

Let's calculate cumulative probabilities.

- Probability of getting a value less than or equal to 1 = 1/6.
- Probability of getting a value less than or equal to 2 = 2/6.
- Probability of getting a value less than or equal to 3 = 3/6.
- Probability of getting a value less than or equal to 4 = 4/6.
- Probability of getting a value less than or equal to 5 = 5/6.
- Probability of getting a value less than or equal to 6 = 6/6.

Notice how the probability keeps accumulating.

## 4.2 CDF Formula

F_X(x) = P(X ≤ x)

### In Human-Readable Words

CDF at X = x is equal to the probability that the random variable X takes a value less than or equal to x.

### For Discrete Random Variables

F_X(x) = Σ P(X = t), for all t ≤ x

**In human-readable words:**

Add the probabilities of all possible values that are less than or equal to x.

### For Continuous Random Variables

F_X(x) = ∫ from -∞ to x f_X(t) dt

**In human-readable words:**

Calculate the total area under the PDF curve from negative infinity up to x.

## 4.3 Important Properties of CDF

### Property 1: CDF Values Always Lie Between 0 and 1

0 ≤ F_X(x) ≤ 1

### Property 2: CDF is Always Non-Decreasing

This means the cumulative probability can increase or remain constant, but it cannot decrease.

### Property 3: CDF Approaches 0 at Negative Infinity

lim F_X(x) = 0 as x approaches -∞

### Property 4: CDF Approaches 1 at Positive Infinity

lim F_X(x) = 1 as x approaches +∞

### Property 5: CDF Works for Both Discrete and Continuous Random Variables.

## 4.4 CDF Diagram

For a discrete random variable, CDF looks like a staircase.

```text
Cumulative Probability
1.0 |                       ______
    |                      |
5/6 |                  ____|
    |                 |
4/6 |             ____|
    |            |
3/6 |         ___|
    |        |
2/6 |     ___|
    |    |
1/6 | ___|
    |
0.0 |____________________________ X
       1   2   3   4   5   6

Each step represents accumulated probability.
```

Understanding the diagram:

- For discrete variables, CDF looks like a staircase.
- For continuous variables, CDF generally forms a continuous curve.
- Every step or increase represents accumulated probability.
- The final cumulative probability is 1.

## 4.5 Python Implementation

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

x = np.linspace(-4, 4, 1000)

cdf = norm.cdf(x, loc=0, scale=1)

plt.plot(x, cdf)

plt.xlabel("X values")
plt.ylabel("Cumulative Probability")
plt.title("Cumulative Distribution Function")

plt.show()
```

Here:

- norm.cdf() calculates cumulative probability.
- loc=0 represents the mean.
- scale=1 represents the standard deviation.

## 4.6 Example Problem

**Question:** A fair dice is rolled once. Find the cumulative probability when X = 4.

### Solution

Possible outcomes:

S = {1, 2, 3, 4, 5, 6}

We need:

F(4) = P(X ≤ 4)

Values less than or equal to 4:

{1, 2, 3, 4}

Each outcome has a probability of 1/6.

Therefore:

F(4) = 1/6 + 1/6 + 1/6 + 1/6

F(4) = 4/6

F(4) = 2/3

F(4) = 0.6667

**Final Answer: 66.67%**

### Interpretation

There is approximately a 66.67% probability of getting a value less than or equal to 4 when rolling a fair dice.

### Definition

A Cumulative Distribution Function is a mathematical function that gives the probability that a random variable takes a value less than or equal to a specified value.

---

# 5. Difference Between PMF, PDF, Cumulative Density and CDF

| Feature | PMF | PDF | Cumulative Density | CDF |
|---|---|---|---|---|
| Full Form | Probability Mass Function | Probability Density Function | Not a separate standard function | Cumulative Distribution Function |
| Used For | Discrete variables | Continuous variables | Informal terminology | Both |
| Main Purpose | Individual value probability | Probability density | Usually refers to accumulated probability | Accumulated probability |
| Output | Probability | Density | Depends on intended meaning | Probability from 0 to 1 |
| Example | Dice result | Student height | Often confused with CDF | Probability of X ≤ 5 |

---

# 6. Complete Comparison Through One Example

Let's take a dice with possible outcomes:

S = {1, 2, 3, 4, 5, 6}

| Dice Outcome (X) | PMF: P(X = x) | CDF: P(X ≤ x) |
|---|---|---|
| 1 | 1/6 | 1/6 |
| 2 | 1/6 | 2/6 |
| 3 | 1/6 | 3/6 |
| 4 | 1/6 | 4/6 |
| 5 | 1/6 | 5/6 |
| 6 | 1/6 | 6/6 |

### What Should You Understand From This Table?

- PMF gives the probability of getting an individual dice outcome.
- CDF gives the accumulated probability up to that outcome.

For example:

PMF at 4 = 1/6.

CDF at 4 = 4/6.

---

# 7. Overall Flowchart

```mermaid
flowchart TD
    A["Random Variable"] --> B{"Type of Variable"}

    B -->|"Discrete"| C["PMF"]
    B -->|"Continuous"| D["PDF"]

    C --> E["Probability of Individual Values"]
    D --> F["Probability Density"]

    E --> G["CDF"]
    F --> H["Integrate PDF"]

    H --> G

    G --> I["Cumulative Probability: P(X ≤ x)"]
```

---

# 8. Applications in Machine Learning

These concepts are useful in Machine Learning and Statistics.

## 8.1 Probability Mass Function

- Used when working with discrete data.
- Useful in Naive Bayes classification.
- Helps model categorical and count-based variables.

## 8.2 Probability Density Function

- Used to understand continuous data distributions.
- Useful in Gaussian Naive Bayes.
- Helps in anomaly detection and probabilistic modelling.

## 8.3 Cumulative Distribution Function

- Used to calculate probabilities below a particular threshold.
- Useful in statistical hypothesis testing.
- Helps calculate percentiles and quantiles.

## 8.4 Practical Applications

| Concept | Machine Learning Application |
|---|---|
| PMF | Discrete probability modelling |
| PDF | Continuous probability modelling |
| CDF | Percentile calculation |
| CDF | Statistical analysis |
| PDF and CDF | Distribution analysis and anomaly detection |

---

# 9. Important Points to Remember

1. PMF is used for discrete random variables.
2. PDF is used for continuous random variables.
3. PMF gives the probability of an individual value.
4. PDF gives probability density, not the probability of an exact value.
5. The total sum of PMF probabilities is 1.
6. The total area under a PDF curve is 1.
7. CDF gives accumulated probability.
8. CDF works for both discrete and continuous random variables.
9. CDF is always non-decreasing.
10. The final cumulative probability approaches 1.
11. Cumulative Density Function is not a separate standard function from CDF.

---

# 10. Interview Questions

**Q1. What is PMF?**

Answer: PMF is a function that calculates the probability of individual values of a discrete random variable.

**Q2. What is PDF?**

Answer: PDF is a function that describes the probability density of a continuous random variable. Probability over an interval is calculated using the area under the curve.

**Q3. What is CDF?**

Answer: CDF calculates the probability that a random variable takes a value less than or equal to a specified value.

**Q4. What is the difference between PMF and PDF?**

Answer: PMF calculates the probability of individual discrete values, whereas PDF describes the density of continuous values.

**Q5. Can PDF be greater than 1?**

Answer: Yes. A PDF value can be greater than 1 because it represents density, not probability. However, the total area under the PDF curve must be 1.

**Q6. Can CDF be used for both discrete and continuous variables?**

Answer: Yes. CDF is applicable to both discrete and continuous random variables.

**Q7. What is the difference between PDF and CDF?**

Answer: PDF describes probability density, whereas CDF calculates accumulated probability.

**Q8. What is the range of CDF?**

Answer: CDF always lies between 0 and 1.

**Q9. What is the relationship between PDF and CDF?**

Answer: For a continuous random variable, CDF is calculated by integrating PDF from negative infinity up to the specified value.

**Q10. What is Cumulative Density Function?**

Answer: It is sometimes used informally to refer to accumulated probability, but the standard term is Cumulative Distribution Function (CDF).

---

# 11. Final Definitions

### Probability Mass Function (PMF)

A mathematical function that assigns probabilities to individual possible values of a discrete random variable.

### Probability Density Function (PDF)

A mathematical function that describes the probability density of a continuous random variable. The probability over an interval is calculated using the area under the curve.

### Cumulative Density Function

An informal or non-standard term sometimes used to refer to cumulative probability. The correct standard term is Cumulative Distribution Function.

### Cumulative Distribution Function (CDF)

A mathematical function that calculates the probability that a random variable takes a value less than or equal to a specified value.

---

# 12. Most Important Formulas to Remember

## 1. PMF

Probability of X taking an individual value x:

P(X = x) = pX(x)

**Human-readable form:**

Probability that X takes the value x is equal to the probability assigned to that individual value.

## 2. PDF

Probability that X lies between a and b:

P(a ≤ X ≤ b) = ∫ from a to b fX(x) dx

**Human-readable form:**

Probability that X lies between a and b is equal to the area under the PDF curve between those two values.

## 3. CDF

Probability that X is less than or equal to x:

F_X(x) = P(X ≤ x)

**Human-readable form:**

CDF at x is equal to the accumulated probability of all values less than or equal to x.

## 4. CDF for a Continuous Variable

F_X(x) = ∫ from -∞ to x fX(t) dt

**Human-readable form:**

CDF is calculated by adding up the area under the PDF curve from negative infinity up to x.

---

## One-Line Trick to Remember

- PMF = Individual probability.
- PDF = Probability density.
- CDF = Accumulated probability.

**Important:** Cumulative Density Function is not a separate standard probability function. The correct statistical term is Cumulative Distribution Function (CDF).

----------------------------------------------------------------



# Types of Probability Distributions in Statistics and Machine Learning

# 1. Introduction to Probability Distributions

## 1.1 What is a Probability Distribution?

A **Probability Distribution** is a mathematical function that describes how the possible values of a random variable are distributed and how likely those values are to occur.

In simple words, a probability distribution tells us:

1. What values a random variable can take.
2. How frequently or how likely each value is.
3. Where most of the observations are concentrated.
4. How the data is spread across different values.

### Example

Suppose we toss a coin 10 times.

We may get:

- 0 Heads
- 1 Head
- 2 Heads
- ...
- 10 Heads

A probability distribution helps us understand the probability of getting each possible number of Heads.

## 1.2 Main Categories of Probability Distributions

Probability distributions are mainly classified into two categories.

### A. Discrete Probability Distribution

A discrete probability distribution is used when a random variable takes countable values.

Examples:

- Number of students in a classroom.
- Number of defective products.
- Number of customers visiting a shop.
- Number of Heads obtained when tossing a coin.

Some common discrete distributions:

1. Bernoulli Distribution.
2. Binomial Distribution.
3. Poisson Distribution.

### B. Continuous Probability Distribution

A continuous probability distribution is used when a random variable can take any value within a given interval.

Examples:

- Height of students.
- Weight of people.
- Temperature.
- Time taken to complete a task.

Some common continuous distributions:

1. Normal Distribution.
2. Log-Normal Distribution.
3. Uniform Distribution.
4. Power Law Distribution (continuous form).
5. Pareto Distribution.

### Classification Flowchart

```mermaid
flowchart TD
    A["Probability Distributions"] --> B["Discrete Distribution"]
    A --> C["Continuous Distribution"]

    B --> D["Bernoulli"]
    B --> E["Binomial"]
    B --> F["Poisson"]

    C --> G["Normal"]
    C --> H["Log-Normal"]
    C --> I["Uniform"]
    C --> J["Power Law"]
    C --> K["Pareto"]
```

Important:

Power Law and Pareto distributions can also have discrete versions. In this explanation, we will mainly discuss their continuous forms.

---

# 2. Bernoulli Distribution

## 2.1 What is Bernoulli Distribution?

A **Bernoulli Distribution** is a discrete probability distribution used for an experiment that has exactly two possible outcomes.

These outcomes are generally represented as:

- 1 = Success.
- 0 = Failure.

In simple words, Bernoulli Distribution is used when an experiment has only two possible outcomes.

### Examples

1. Tossing a coin:
   - Heads = 1.
   - Tails = 0.

2. Student examination:
   - Pass = 1.
   - Fail = 0.

3. Email classification:
   - Spam = 1.
   - Not Spam = 0.

4. Product quality:
   - Defective = 1.
   - Not Defective = 0.

## 2.2 Which Category Does It Belong To and Why?

**Category: Discrete Probability Distribution.**

Reason:

A Bernoulli random variable can take only two countable values:

X = {0, 1}

Therefore, it belongs to the discrete probability distribution category.

## 2.3 Bernoulli Distribution Formula

Let:

- p = Probability of success.
- 1 - p = Probability of failure.
- X = Random variable.

PMF Formula:

P(X = x) = p^x (1 - p)^(1 - x)

Where x can be either 0 or 1.

### In Human-Readable Words

Probability of an outcome = Probability of success raised to the outcome value multiplied by probability of failure raised to one minus the outcome value.

For the two possible outcomes:

P(X = 1) = p

P(X = 0) = 1 - p

## 2.4 Mean, Median and Mode

### Mean

Mean = p

In simple words:

The average value of a Bernoulli random variable is equal to the probability of success.

### Median

- If p < 0.5, median = 0.
- If p > 0.5, median = 1.
- If p = 0.5, both 0 and 1 are medians.

### Mode

- If p < 0.5, mode = 0.
- If p > 0.5, mode = 1.
- If p = 0.5, both 0 and 1 are modes.

## 2.5 Diagram of Bernoulli Distribution

Suppose the probability of success is 0.7.

```text
Probability
0.7 |             *
    |             |
0.3 |     *       |
    |     |       |
0.0 |_____|_______|________ X
          0       1

       Failure  Success
```

Here:

- Probability of failure = 0.3.
- Probability of success = 0.7.

## 2.6 Python Implementation

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import bernoulli

p = 0.7

x = [0, 1]
probabilities = bernoulli.pmf(x, p)

plt.bar(x, probabilities)

plt.xlabel("Outcome")
plt.ylabel("Probability")
plt.title("Bernoulli Distribution")

plt.show()
```

## 2.7 Example Problem

**Question:** A student has a 70% probability of passing an examination.

Find:

1. Probability of passing.
2. Probability of failing.
3. Mean.
4. Median.
5. Mode.

### Solution

Given:

p = 0.7

Probability of passing:

P(X = 1) = 0.7

Probability of failing:

P(X = 0) = 1 - 0.7

= 0.3

Mean:

Mean = p

= 0.7

Median:

Since p > 0.5:

Median = 1

Mode:

Since p > 0.5:

Mode = 1

### Final Answers

- Passing probability = 0.7.
- Failing probability = 0.3.
- Mean = 0.7.
- Median = 1.
- Mode = 1.

### Definition

Bernoulli Distribution is a discrete probability distribution that represents a random experiment with exactly two possible outcomes, generally called success and failure.

---

# 3. Binomial Distribution

## 3.1 What is Binomial Distribution?

A **Binomial Distribution** is a discrete probability distribution used to calculate the probability of getting a particular number of successes in a fixed number of independent trials.

In simple words, it tells us the probability of getting a specific number of successes when an experiment is repeated a fixed number of times.

### Example

Suppose we toss a coin 5 times.

We want to find the probability of getting exactly 3 Heads.

Here:

- Total number of trials = 5.
- Success = Getting Heads.
- Failure = Getting Tails.
- Required successes = 3.

Binomial Distribution helps us calculate this probability.

## 3.2 Which Category Does It Belong To and Why?

**Category: Discrete Probability Distribution.**

Reason:

The number of successes can take only countable integer values.

For example, in 5 trials:

X = {0, 1, 2, 3, 4, 5}

Therefore, it belongs to the discrete probability distribution category.

## 3.3 Conditions of Binomial Distribution

A binomial experiment must satisfy four conditions:

1. Fixed number of trials (n).
2. Every trial has only two possible outcomes.
3. Trials are independent.
4. Probability of success (p) remains the same for every trial.

## 3.4 Binomial Distribution Formula

P(X = x) = C(n, x) × p^x × (1 - p)^(n - x)

Where:

- n = Total number of trials.
- x = Number of required successes.
- p = Probability of success.
- 1 - p = Probability of failure.
- C(n, x) = Number of ways to select x successes from n trials.

### In Human-Readable Words

Probability of getting exactly x successes = Number of possible arrangements of those successes multiplied by the probability of success raised to x and the probability of failure raised to the remaining trials.

## 3.5 Mean, Median and Mode

### Mean

Mean = n × p

In simple words:

Average number of successes = Total trials multiplied by the probability of success.

### Median

The median is an integer value around n × p.

There is no single simple exact formula that applies to every binomial distribution.

It can be calculated using the cumulative probabilities of the distribution.

### Mode

Mode = Floor[(n + 1) × p]

This formula gives a mode when (n + 1) × p is not an integer.

If (n + 1) × p is an integer, there are two modes:

(n + 1) × p - 1

and

(n + 1) × p

## 3.6 Diagram of Binomial Distribution

Suppose:

- Number of trials = 10.
- Probability of success = 0.5.

```text
Probability
   |
   |              *
   |           *  *  *
   |        *  *  *  *  *
   |     *  *  *  *  *  *  *
   |  *  *  *  *  *  *  *  *
   |____________________________ X
      0  1  2  3  4  5  6  7  8  9  10

          Number of successes
```

The probability is concentrated around the middle because success and failure are equally likely.

## 3.7 Interactive Binomial Distribution

The following visualization allows you to change the number of trials and probability of success.

## 3.8 Python Implementation

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom

n = 10
p = 0.5

x = np.arange(0, n + 1)

probabilities = binom.pmf(x, n, p)

plt.bar(x, probabilities)

plt.xlabel("Number of Successes")
plt.ylabel("Probability")
plt.title("Binomial Distribution")

plt.show()
```

## 3.9 Example Problem

**Question:** A fair coin is tossed 5 times. Find the probability of getting exactly 3 Heads.

### Solution

Given:

n = 5

x = 3

p = 0.5

1 - p = 0.5

Formula:

P(X = x) = C(n, x) × p^x × (1 - p)^(n - x)

Substitute the values:

P(X = 3) = C(5, 3) × (0.5)^3 × (0.5)^2

C(5, 3) = 10

Therefore:

P(X = 3) = 10 × 0.125 × 0.25

P(X = 3) = 0.3125

### Mean

Mean = n × p

= 5 × 0.5

= 2.5

### Median

For this symmetric distribution:

Median = 2.5

### Mode

Mode = Floor[(n + 1) × p]

= Floor[6 × 0.5]

= 3

### Final Answers

- Probability of exactly 3 Heads = 0.3125.
- Mean = 2.5.
- Median = 2.5.
- Mode = 2 and 3.

Note: Since (n + 1) × p = 3 is an integer, the distribution has two modes, 2 and 3.

### Definition

Binomial Distribution is a discrete probability distribution used to calculate the probability of a specific number of successes in a fixed number of independent trials with the same probability of success.

---

# 4. Normal Distribution

## 4.1 What is Normal Distribution?

A **Normal Distribution** is a continuous probability distribution in which most observations are concentrated around the mean, while fewer observations occur farther away from the mean.

It is also called the Gaussian Distribution.

In simple words, most values are close to the average, and very high or very low values occur less frequently.

### Examples

1. Heights of people.
2. Measurement errors.
3. Examination scores (when approximately normally distributed).
4. Blood pressure measurements in a suitable population.
5. Manufacturing measurement variations.

## 4.2 Which Category Does It Belong To and Why?

**Category: Continuous Probability Distribution.**

Reason:

A normal random variable can take any real value within its range.

For example:

X = 165.2, 165.25, 165.256, etc.

Therefore, it belongs to the continuous probability distribution category.

## 4.3 Normal Distribution Formula

PDF Formula:

f(x) = [1 / (σ × √(2π))] × e^[-(x - μ)² / (2σ²)]

Where:

- x = Value of the random variable.
- μ = Mean.
- σ = Standard deviation.
- π = Mathematical constant.
- e = Euler's number.

### In Human-Readable Words

The Normal Distribution formula calculates the probability density at a particular value based on its distance from the mean and the standard deviation.

## 4.4 Mean, Median and Mode

For a perfectly normal distribution:

Mean = Median = Mode = μ

All three values are equal.

### Why?

Because the normal distribution is perfectly symmetric around its mean.

The highest point of the curve occurs at the mean, and half of the probability lies on either side.

## 4.5 Diagram of Normal Distribution

```text
Probability Density
       |
       |                 .
       |              .     .
       |            .         .
       |          .             .
       |        .                 .
       |______._____________________._____ X
                     |
              Mean = Median = Mode

                 Symmetric Curve
```

### Empirical Rule: 68-95-99.7 Rule

For a normal distribution:

- Approximately 68% of observations lie within 1 standard deviation of the mean.
- Approximately 95% lie within 2 standard deviations.
- Approximately 99.7% lie within 3 standard deviations.

```text
                 Normal Distribution

                     Mean
                      |
              ________|________
           .-'                 '-.
         .'                       '.
       .'                           '.
 _____|_______________________________|_____
   -3σ   -2σ   -1σ   μ   +1σ  +2σ  +3σ

       68% within μ ± 1σ
       95% within μ ± 2σ
       99.7% within μ ± 3σ
```

## 4.6 Python Implementation

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

mu = 50
sigma = 10

x = np.linspace(10, 90, 1000)

pdf = norm.pdf(x, mu, sigma)

plt.plot(x, pdf)

plt.xlabel("Values")
plt.ylabel("Probability Density")
plt.title("Normal Distribution")

plt.show()
```

## 4.7 Example Problem

**Question:** The examination marks of students follow a normal distribution with:

- Mean = 70.
- Standard deviation = 10.

Find the mean, median, and mode.

Also, approximately what percentage of students score between 60 and 80?

### Solution

Given:

Mean (μ) = 70

Standard deviation (σ) = 10

### Mean

Mean = 70

### Median

For a normal distribution:

Median = Mean

= 70

### Mode

For a normal distribution:

Mode = Mean

= 70

### Probability Between 60 and 80

60 = μ - σ

80 = μ + σ

According to the empirical rule:

Approximately 68% of observations lie within one standard deviation of the mean.

Therefore:

P(60 ≤ X ≤ 80) ≈ 68%

### Final Answers

- Mean = 70.
- Median = 70.
- Mode = 70.
- Percentage between 60 and 80 ≈ 68%.

### Definition

Normal Distribution is a continuous probability distribution that is symmetric and bell-shaped, with its mean, median, and mode equal to each other.

---

# 5. Poisson Distribution

## 5.1 What is Poisson Distribution?

A **Poisson Distribution** is a discrete probability distribution used to calculate the probability of a specific number of events occurring within a fixed interval of time, distance, area, or volume.

In simple words, it tells us how many times an event may occur in a particular interval.

### Examples

1. Number of customers visiting a shop per hour.
2. Number of phone calls received per minute.
3. Number of accidents occurring at a junction per month.
4. Number of website requests received per second.
5. Number of printing errors on a page.

## 5.2 Which Category Does It Belong To and Why?

**Category: Discrete Probability Distribution.**

Reason:

Poisson Distribution counts the number of events.

The number of events can be:

X = {0, 1, 2, 3, 4, ...}

These are countable integer values.

Therefore, it belongs to the discrete probability distribution category.

## 5.3 Conditions of Poisson Distribution

1. Events occur independently.
2. The average event rate remains constant over the interval.
3. Events occur one at a time in the idealized model.
4. The probability of multiple events occurring in a very small interval is negligible.

## 5.4 Poisson Distribution Formula

P(X = x) = (e^(-λ) × λ^x) / x!

Where:

- λ (Lambda) = Average number of events in the given interval.
- x = Required number of events.
- e = Euler's number.
- x! = Factorial of x.

### In Human-Readable Words

Probability of getting exactly x events = Exponential of negative average event rate multiplied by average event rate raised to x, divided by factorial of x.

## 5.5 Mean, Median and Mode

### Mean

Mean = λ

### Median

The median is an integer around λ.

It does not have a simple exact formula for every value of λ. It can be found using the cumulative probabilities.

### Mode

If λ is not an integer:

Mode = Floor(λ)

If λ is a positive integer:

There are two modes:

λ - 1 and λ.

## 5.6 Diagram of Poisson Distribution

Suppose the average number of customers arriving per hour is 4.

```text
Probability
    |
    |          *
    |       *  *  *
    |    *  *  *  *  *
    |  * *  *  *  *  *  *
    |_*________________________ X
      0 1 2 3 4 5 6 7 8

      Number of events
```

The shape depends on the value of λ.

## 5.7 Python Implementation

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

lam = 4

x = np.arange(0, 15)

probabilities = poisson.pmf(x, lam)

plt.bar(x, probabilities)

plt.xlabel("Number of Events")
plt.ylabel("Probability")
plt.title("Poisson Distribution")

plt.show()
```

## 5.8 Example Problem

**Question:** A shop receives an average of 4 customers per hour.

Find the probability that exactly 2 customers visit the shop in one hour.

Also find the mean, median, and mode.

### Solution

Given:

λ = 4

x = 2

Formula:

P(X = x) = (e^(-λ) × λ^x) / x!

Substitute:

P(X = 2) = (e^(-4) × 4²) / 2!

P(X = 2) = (0.018315 × 16) / 2

P(X = 2) = 0.1465

### Mean

Mean = λ

= 4

### Median

Median = 4

### Mode

Since λ = 4 is a positive integer:

Modes = 3 and 4.

### Final Answers

- Probability of exactly 2 customers ≈ 0.1465.
- Mean = 4.
- Median = 4.
- Mode = 3 and 4.

### Definition

Poisson Distribution is a discrete probability distribution used to model the number of events occurring within a fixed interval when events occur independently at a constant average rate.

---

# 6. Log-Normal Distribution

## 6.1 What is Log-Normal Distribution?

A **Log-Normal Distribution** is a continuous probability distribution in which the logarithm of the random variable follows a Normal Distribution.

In simple words, if we take the natural logarithm of a positively valued random variable and the resulting values follow a normal distribution, the original variable follows a log-normal distribution.

Mathematically:

If:

Y = ln(X)

and Y follows a Normal Distribution, then X follows a Log-Normal Distribution.

### Examples

1. Income and wealth in certain populations.
2. Stock prices under particular modelling assumptions.
3. House prices in some markets.
4. Product lifetime in some applications.
5. Biological measurements such as certain concentration levels.

## 6.2 Which Category Does It Belong To and Why?

**Category: Continuous Probability Distribution.**

Reason:

A log-normal random variable can take positive continuous values.

X > 0

It cannot take zero or negative values.

Therefore, it belongs to the continuous probability distribution category.

## 6.3 Log-Normal Distribution Formula

PDF Formula:

f(x) = [1 / (x × σ × √(2π))] × e^[-(ln(x) - μ)² / (2σ²)]

Where:

- x = Positive random variable.
- μ = Mean of the logarithm of X.
- σ = Standard deviation of the logarithm of X.
- ln(x) = Natural logarithm of x.

Important:

Here, μ and σ describe the normal distribution of ln(X), not the original X.

## 6.4 Mean, Median and Mode

For a log-normal distribution:

### Mean

Mean = e^(μ + σ²/2)

### Median

Median = e^μ

### Mode

Mode = e^(μ - σ²)

### Important Observation

For a non-degenerate log-normal distribution:

Mean > Median > Mode

This happens because the distribution is positively skewed.

## 6.5 Diagram of Log-Normal Distribution

```text
Probability Density
       |
       |       *
       |      * *
       |     *   *
       |    *     *
       |   *       *____
       |  *              '---------
       |_*__________________________ X
          Mode  Median     Mean

       Positively Skewed Distribution
```

The distribution has:

- A peak towards the left.
- A long tail towards the right.
- Only positive values.

## 6.6 Python Implementation

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import lognorm

mu = 1
sigma = 0.5

x = np.linspace(0.01, 15, 1000)

pdf = lognorm.pdf(x, s=sigma, scale=np.exp(mu))

plt.plot(x, pdf)

plt.xlabel("X values")
plt.ylabel("Probability Density")
plt.title("Log-Normal Distribution")

plt.show()
```

## 6.7 Example Problem

**Question:** Suppose X follows a log-normal distribution with:

μ = 1

σ = 0.5

Find its mean, median, and mode.

### Solution

Given:

μ = 1

σ = 0.5

σ² = 0.25

### Mean

Mean = e^(μ + σ²/2)

= e^(1 + 0.25/2)

= e^1.125

≈ 3.0802

### Median

Median = e^μ

= e^1

≈ 2.7183

### Mode

Mode = e^(μ - σ²)

= e^(1 - 0.25)

= e^0.75

≈ 2.1170

### Final Answers

- Mean ≈ 3.0802.
- Median ≈ 2.7183.
- Mode ≈ 2.1170.

### Definition

Log-Normal Distribution is a continuous probability distribution in which the natural logarithm of the random variable follows a Normal Distribution.

---

# 7. Uniform Distribution

## 7.1 What is Uniform Distribution?

A **Uniform Distribution** is a probability distribution in which all values within a specified range have the same probability density.

In simple words, every equally sized interval has the same probability of occurring.

There are two types:

1. Discrete Uniform Distribution.
2. Continuous Uniform Distribution.

### Example

Consider a fair six-sided dice.

Every outcome has the same probability:

P(X = 1) = P(X = 2) = ... = P(X = 6) = 1/6.

This is a Discrete Uniform Distribution.

Another example:

Suppose a random number is generated between 0 and 10, with equal density throughout the interval.

This is a Continuous Uniform Distribution.

## 7.2 Which Category Does It Belong To and Why?

**Category: Both Discrete and Continuous Probability Distribution.**

Reason:

Uniform Distribution can represent:

- Discrete values with equal individual probabilities.
- Continuous values with constant probability density over an interval.

## 7.3 Continuous Uniform Distribution Formula

PDF Formula:

f(x) = 1 / (b - a), for a ≤ x ≤ b

Outside this interval:

f(x) = 0

Where:

- a = Minimum value.
- b = Maximum value.

### In Human-Readable Words

Probability density = 1 divided by the length of the interval.

### Probability Formula

P(c ≤ X ≤ d) = (d - c) / (b - a)

Where:

a ≤ c ≤ d ≤ b.

## 7.4 Mean, Median and Mode

For a continuous uniform distribution:

### Mean

Mean = (a + b) / 2

### Median

Median = (a + b) / 2

### Mode

Every value within the interval has the same density.

Therefore, every point in the interval is a mode; there is no unique mode.

## 7.5 Diagram of Uniform Distribution

```text
Probability Density
       |
       |       ______________
       |      |              |
       |      |              |
       |______|______________|_______ X
              a              b

        Constant Probability Density
```

## 7.6 Python Implementation

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import uniform

a = 0
b = 10

x = np.linspace(-2, 12, 1000)

pdf = uniform.pdf(x, loc=a, scale=b-a)

plt.plot(x, pdf)

plt.xlabel("X values")
plt.ylabel("Probability Density")
plt.title("Uniform Distribution")

plt.show()
```

## 7.7 Example Problem

**Question:** A continuous random variable X follows a uniform distribution between 10 and 30.

Find:

1. Mean.
2. Median.
3. Mode.
4. Probability that X lies between 15 and 20.

### Solution

Given:

a = 10

b = 30

### Mean

Mean = (a + b) / 2

= (10 + 30) / 2

= 20

### Median

Median = (a + b) / 2

= 20

### Mode

Every value between 10 and 30 has the same probability density.

Therefore, every point in the interval is a mode.

### Probability Between 15 and 20

P(15 ≤ X ≤ 20) = (20 - 15) / (30 - 10)

= 5/20

= 0.25

### Final Answers

- Mean = 20.
- Median = 20.
- Mode = Every value between 10 and 30.
- Probability between 15 and 20 = 0.25 or 25%.

### Definition

Uniform Distribution is a probability distribution in which all possible discrete outcomes have equal probability or all values within a continuous interval have equal probability density.

---

# 8. Power Law Distribution

## 8.1 What is Power Law Distribution?

A **Power Law Distribution** is a probability distribution in which the frequency or probability of an event decreases according to a power of its size.

In simple words, small events occur frequently, while very large events occur less frequently, but large events are still possible.

It is commonly used to describe heavy-tailed data.

### Examples

1. Number of followers of social media accounts.
2. Popularity of websites.
3. Sizes of certain natural events.
4. Distribution of wealth in certain settings.
5. Number of connections in some networks.

### Simple Example

Consider social media followers.

- Many accounts have a small number of followers.
- Fewer accounts have thousands of followers.
- Very few accounts have millions of followers.

This type of pattern can sometimes be modelled using a power law.

## 8.2 Which Category Does It Belong To and Why?

**Category: Usually Continuous or Discrete, depending on the model.**

For the continuous power law:

The variable can take positive real values above a minimum threshold.

For the discrete power law:

The variable takes countable integer values.

In this explanation, we use the continuous version.

## 8.3 Power Law Distribution Formula

A common continuous power law PDF is:

f(x) = C × x^(-α)

for x ≥ xmin.

For a normalized power law with α > 1:

C = (α - 1) × xmin^(α - 1)

Therefore:

f(x) = (α - 1) × xmin^(α - 1) × x^(-α)

Where:

- x = Value of the random variable.
- xmin = Minimum allowed value.
- α = Power law exponent.
- C = Normalization constant.

### In Human-Readable Words

Probability density decreases as the value of X increases, according to a power determined by the exponent α.

## 8.4 Mean, Median and Mode

For the continuous power law described above:

### Mean

If α > 2:

Mean = [(α - 1) × xmin] / (α - 2)

If α ≤ 2:

The theoretical mean is infinite.

### Median

Median = xmin × 2^[1 / (α - 1)]

### Mode

Mode = xmin

Because the density decreases as X increases.

### Important Note

The mean and variance may not exist as finite values for every power law exponent.

For example:

- Mean is finite only when α > 2.
- Variance is finite only when α > 3.

## 8.5 Diagram of Power Law Distribution

```text
Probability Density
       |
       | *
       |  *
       |   *
       |    *
       |     *
       |      *____
       |           '______
       |                  '________
       |____________________________ X

       Rapidly decreasing density
       with a long right tail.
```

## 8.6 Python Implementation

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import pareto

alpha = 3
xmin = 1

x = np.linspace(xmin, 10, 1000)

pdf = pareto.pdf(x, b=alpha, scale=xmin)

plt.plot(x, pdf)

plt.xlabel("X values")
plt.ylabel("Probability Density")
plt.title("Power Law Distribution")

plt.show()
```

Note: This code uses a Pareto Type I distribution as a normalized continuous power law example.

## 8.7 Example Problem

**Question:** A continuous power law distribution has:

α = 3

xmin = 1

Find its mean, median, and mode.

### Solution

Given:

α = 3

xmin = 1

### Mean

Mean = [(α - 1) × xmin] / (α - 2)

= [(3 - 1) × 1] / (3 - 2)

= 2/1

= 2

### Median

Median = xmin × 2^[1 / (α - 1)]

= 1 × 2^[1 / 2]

= √2

≈ 1.4142

### Mode

Mode = xmin

= 1

### Final Answers

- Mean = 2.
- Median ≈ 1.4142.
- Mode = 1.

### Definition

Power Law Distribution is a probability distribution in which the probability density or frequency of an event decreases according to a power of the event's size, often producing a heavy right tail.

---

# 9. Pareto Distribution

## 9.1 What is Pareto Distribution?

A **Pareto Distribution** is a continuous probability distribution used to model situations where a small number of observations account for a large proportion of the total.

It is also known for the Pareto Principle, commonly called the 80/20 rule.

In simple words, a small percentage of causes may account for a large percentage of effects in some situations.

### Examples

1. A small percentage of customers may generate a large percentage of revenue.
2. A small percentage of products may contribute most of the sales.
3. A small percentage of websites may receive most of the traffic.
4. A small percentage of people may own a large proportion of wealth.

Important:

The 80/20 rule is an observation or approximation in some situations. It is not a mathematical requirement of every Pareto distribution.

## 9.2 Which Category Does It Belong To and Why?

**Category: Continuous Probability Distribution.**

Reason:

The standard Pareto Type I distribution takes positive real values greater than or equal to a minimum threshold.

X ≥ xm

Where xm is the minimum value.

Therefore, it belongs to the continuous probability distribution category.

## 9.3 Pareto Distribution Formula

PDF Formula:

f(x) = α × xm^α / x^(α + 1)

for x ≥ xm.

Where:

- α = Shape parameter.
- xm = Minimum value or scale parameter.
- x = Random variable.

### In Human-Readable Words

Probability density decreases as X increases, according to the shape parameter α, while xm represents the minimum possible value.

## 9.4 Mean, Median and Mode

For a Pareto Type I distribution:

### Mean

If α > 1:

Mean = (α × xm) / (α - 1)

If α ≤ 1:

The theoretical mean is infinite.

### Median

Median = xm × 2^(1/α)

### Mode

Mode = xm

### Important Note

Variance is finite only when α > 2.

If α ≤ 2, the theoretical variance is infinite.

## 9.5 Diagram of Pareto Distribution

```text
Probability Density
       |
       | *
       |  *
       |   *
       |    *
       |     *
       |      *____
       |           '______
       |                  '________
       |____________________________ X

        High concentration near xmin
        and a long right tail.
```

## 9.6 Python Implementation

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import pareto

alpha = 3
xm = 1

x = np.linspace(xm, 10, 1000)

pdf = pareto.pdf(x, b=alpha, scale=xm)

plt.plot(x, pdf)

plt.xlabel("X values")
plt.ylabel("Probability Density")
plt.title("Pareto Distribution")

plt.show()
```

## 9.7 Example Problem

**Question:** Suppose a Pareto distribution has:

α = 3

xm = 100

Find its mean, median, and mode.

### Solution

Given:

α = 3

xm = 100

### Mean

Mean = (α × xm) / (α - 1)

= (3 × 100) / (3 - 1)

= 300 / 2

= 150

### Median

Median = xm × 2^(1/α)

= 100 × 2^(1/3)

≈ 125.99

### Mode

Mode = xm

= 100

### Final Answers

- Mean = 150.
- Median ≈ 125.99.
- Mode = 100.

### Definition

Pareto Distribution is a continuous heavy-tailed probability distribution used to model situations where relatively few observations have very large values compared with the majority of observations.

---

# 10. Difference Between All Eight Distributions

| Distribution | Category | Main Purpose | Mean | Median | Mode |
|---|---|---|---|---|---|
| Bernoulli | Discrete | Two possible outcomes | p | Depends on p | 0 or 1 |
| Binomial | Discrete | Number of successes in fixed trials | np | Depends on n and p | Floor((n+1)p), with possible two modes |
| Normal | Continuous | Symmetric bell-shaped data | μ | μ | μ |
| Poisson | Discrete | Number of events in an interval | λ | Around λ | Floor(λ), with possible two modes |
| Log-Normal | Continuous | Positive, right-skewed data | e^(μ+σ²/2) | e^μ | e^(μ-σ²) |
| Uniform | Discrete or Continuous | Equal probabilities or density | (a+b)/2 for continuous | (a+b)/2 for continuous | Every point for continuous |
| Power Law | Discrete or Continuous | Heavy-tailed data | Depends on exponent | Depends on exponent | Minimum value in decreasing continuous form |
| Pareto | Continuous | Heavy-tailed data and inequality | αxm/(α-1), α>1 | xm × 2^(1/α) | xm |

Note: The mean, median, and mode formulas above refer to the specific standard versions described in each section. For discrete power laws, the formulas depend on the exact model and support.

---

# 11. Difference Between Power Law and Pareto Distribution

Power Law and Pareto distributions are closely related, but they are not exactly the same thing.

| Power Law Distribution | Pareto Distribution |
|---|---|
| A broad family of distributions. | A specific family of power law distributions. |
| Can be discrete or continuous. | Standard Pareto Type I is continuous. |
| Has different possible support and normalization forms. | Has a minimum threshold xm. |
| Uses a power exponent α. | Uses a shape parameter α. |
| Used for heavy-tailed data. | Used for wealth, income and other heavy-tailed quantities. |

### Important Relationship

The continuous Pareto Type I distribution is a particular normalized power law distribution.

Its PDF is proportional to:

f(x) ∝ x^(-(α+1))

This is why Pareto Distribution is considered a special case of a continuous power law distribution.

---

# 12. Overall Classification Flowchart

```mermaid
flowchart TD
    A["Probability Distributions"] --> B["Discrete"]
    A --> C["Continuous"]

    B --> D["Bernoulli"]
    B --> E["Binomial"]
    B --> F["Poisson"]

    C --> G["Normal"]
    C --> H["Log-Normal"]
    C --> I["Uniform"]
    C --> J["Power Law"]
    C --> K["Pareto"]

    J -.-> L["Can also have a discrete version"]
    I -.-> M["Also has a discrete version"]
```

---

# 13. Applications in Machine Learning

Probability distributions are important in Machine Learning because they help us understand and model the behavior of data.

## 13.1 Bernoulli Distribution

Applications:

- Binary classification.
- Spam or not-spam prediction.
- Pass or fail prediction.
- Binary outcome modelling.

## 13.2 Binomial Distribution

Applications:

- Predicting the number of successful outcomes.
- Conversion rate analysis.
- A/B testing.
- Modelling repeated binary experiments.

## 13.3 Normal Distribution

Applications:

- Statistical modelling.
- Gaussian Naive Bayes.
- Measurement error modelling.
- Standardization and z-scores.
- Understanding feature distributions.

## 13.4 Poisson Distribution

Applications:

- Customer arrival prediction.
- Website request analysis.
- Call centre traffic prediction.
- Event count modelling.

## 13.5 Log-Normal Distribution

Applications:

- Financial data modelling.
- Income and wealth analysis.
- Product lifetime modelling.
- Modelling positively skewed measurements.

## 13.6 Uniform Distribution

Applications:

- Random number generation.
- Random initialization.
- Simulation.
- Sampling and data generation.

## 13.7 Power Law Distribution

Applications:

- Social network analysis.
- Website popularity analysis.
- Network degree analysis.
- Heavy-tailed data modelling.

## 13.8 Pareto Distribution

Applications:

- Wealth distribution analysis.
- Revenue concentration analysis.
- Risk modelling.
- Business sales analysis.

---

# 14. Important Points to Remember

1. Bernoulli Distribution represents one experiment with two possible outcomes.
2. Binomial Distribution represents the number of successes in a fixed number of independent trials.
3. Normal Distribution is symmetric and bell-shaped.
4. Poisson Distribution represents the number of events occurring within a fixed interval.
5. Log-Normal Distribution is used when the logarithm of a positive random variable follows a normal distribution.
6. Uniform Distribution assigns equal probability to discrete outcomes or constant density across a continuous interval.
7. Power Law Distribution describes heavy-tailed relationships.
8. Pareto Distribution is a specific type of power law distribution.
9. Bernoulli, Binomial and Poisson are discrete distributions.
10. Normal, Log-Normal and Pareto Type I are continuous distributions.
11. Uniform and Power Law distributions can have both discrete and continuous versions.
12. Mean, median and mode are not always equal.
13. Normal Distribution has equal mean, median and mode.
14. Log-Normal, Power Law and Pareto distributions are commonly associated with right-skewed or heavy-tailed data.

---

# 15. Interview Questions

**Q1. What is a Probability Distribution?**

Answer: A probability distribution describes the possible values of a random variable and the probability associated with those values.

**Q2. What is Bernoulli Distribution?**

Answer: Bernoulli Distribution is a discrete probability distribution that represents an experiment with exactly two possible outcomes, success and failure.

**Q3. What is Binomial Distribution?**

Answer: Binomial Distribution calculates the probability of getting a specific number of successes in a fixed number of independent trials.

**Q4. What is the difference between Bernoulli and Binomial Distribution?**

Answer: Bernoulli represents one trial with two outcomes, whereas Binomial represents multiple independent Bernoulli trials.

**Q5. What is Normal Distribution?**

Answer: Normal Distribution is a symmetric, bell-shaped continuous probability distribution in which mean, median and mode are equal.

**Q6. What is Poisson Distribution?**

Answer: Poisson Distribution calculates the probability of a specific number of events occurring within a fixed interval.

**Q7. What is Log-Normal Distribution?**

Answer: Log-Normal Distribution is a continuous distribution in which the natural logarithm of the random variable follows a Normal Distribution.

**Q8. What is Uniform Distribution?**

Answer: Uniform Distribution assigns equal probabilities to discrete outcomes or equal probability density to values within a continuous interval.

**Q9. What is Power Law Distribution?**

Answer: Power Law Distribution describes a relationship in which event frequency or probability decreases according to a power of event size.

**Q10. What is Pareto Distribution?**

Answer: Pareto Distribution is a continuous heavy-tailed probability distribution used to model situations where a small number of observations account for a large proportion of the total.

**Q11. What is the difference between Power Law and Pareto Distribution?**

Answer: Power Law is a broad family of distributions, whereas Pareto is a specific type of continuous power law distribution.

**Q12. Which distribution is used for binary classification?**

Answer: Bernoulli Distribution is commonly used to model binary outcomes.

**Q13. Which distribution is used for counting events?**

Answer: Poisson Distribution is commonly used to model the number of events occurring within a fixed interval.

**Q14. Which distribution has equal mean, median and mode?**

Answer: Normal Distribution.

**Q15. Which distribution has a bell-shaped curve?**

Answer: Normal Distribution.

---

# 16. Final Definitions

### 1. Bernoulli Distribution

A discrete probability distribution that represents a random experiment with exactly two possible outcomes, success and failure.

### 2. Binomial Distribution

A discrete probability distribution used to calculate the probability of a specific number of successes in a fixed number of independent trials.

### 3. Normal Distribution

A continuous, symmetric, bell-shaped probability distribution in which the mean, median and mode are equal.

### 4. Poisson Distribution

A discrete probability distribution used to model the number of events occurring within a fixed interval at a constant average rate.

### 5. Log-Normal Distribution

A continuous probability distribution in which the natural logarithm of the random variable follows a Normal Distribution.

### 6. Uniform Distribution

A probability distribution in which all possible discrete outcomes have equal probability or all values within a continuous interval have equal probability density.

### 7. Power Law Distribution

A probability distribution in which the frequency or probability of an event decreases according to a power of its size.

### 8. Pareto Distribution

A continuous heavy-tailed probability distribution used to model situations where relatively few observations have very large values compared with the majority.

---

# 17. Quick Revision: Which Distribution Should I Use?

| Situation | Suitable Distribution |
|---|---|
| One coin toss | Bernoulli |
| Number of Heads in 10 tosses | Binomial |
| Height of students, approximately symmetric | Normal |
| Number of customers arriving per hour | Poisson |
| Positively skewed data whose logarithm is normal | Log-Normal |
| Random number between 0 and 1 | Uniform |
| Social network popularity with a heavy tail | Power Law |
| Wealth or income concentration model | Pareto |

## Final Memory Trick

- Bernoulli = One trial, two outcomes.
- Binomial = Multiple trials, count successes.
- Normal = Bell-shaped distribution.
- Poisson = Count events in an interval.
- Log-Normal = Logarithm follows Normal Distribution.
- Uniform = Equal probability or density.
- Power Law = Many small values, fewer large values.
- Pareto = A specific heavy-tailed power law model.

**Important:** Always identify whether your random variable is discrete or continuous before selecting a probability distribution.
