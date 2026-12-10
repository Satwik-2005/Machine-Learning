
# What is Streamlit?

## 1. In-depth Explanation

Streamlit is an open-source Python framework used to create interactive web applications, dashboards, and data science applications with minimal coding.

In simple words, Streamlit allows us to convert Python scripts into interactive web applications without requiring extensive knowledge of frontend technologies such as HTML, CSS, and JavaScript.

### Why do we need Streamlit?

Consider a scenario where we have developed a Machine Learning model using Python and Scikit-learn.

Our model can make predictions, but how can a normal user interact with it?

One approach is to develop a frontend using HTML, CSS, and JavaScript and connect it to a backend using Flask.

However, this requires additional development work.

Streamlit provides a simpler approach.

Using Streamlit, we can directly create:
- Text input fields.
- Buttons.
- Dropdown menus.
- Sliders.
- File upload components.
- Charts and graphs.
- Interactive dashboards.

All these components can be created using Python code.

### How does Streamlit work?

1. We develop a Python script containing our application logic.
2. We import the Streamlit library.
3. We create UI components using Streamlit functions.
4. We execute the script using the Streamlit command.
5. Streamlit starts a local web server.
6. The application is displayed in the browser.
7. Users interact with the application through the browser.
8. Streamlit executes the Python script and displays the updated results.

### Important Features of Streamlit

| Feature | Description |
|---|---|
| Python-based | Applications can be developed using Python. |
| Interactive UI | Provides buttons, sliders, text inputs, etc. |
| Data Visualization | Supports charts, graphs, and data visualization. |
| Machine Learning Integration | Easily integrates with Scikit-learn, TensorFlow, and PyTorch. |
| File Upload | Allows users to upload CSV, Excel, images, and other files. |
| Automatic Updates | Reruns the application script when users interact with widgets. |
| Deployment | Supports deploying applications through Streamlit Community Cloud and other hosting platforms. |

---

## 2. Flowchart Using Mermaid

```mermaid
flowchart TD
    A["Developer Writes Python Script"] --> B["Import Streamlit"]
    B --> C["Create UI Components"]
    C --> D["Run Streamlit Application"]
    D --> E["Streamlit Starts Local Web Server"]
    E --> F["Application Opens in Browser"]
    F --> G["User Interacts with UI"]
    G --> H["Python Script Reruns"]
    H --> I["Process User Input"]
    I --> J["Generate Output"]
    J --> K["Display Updated Result in Browser"]
```

### Flow Explanation

1. The developer writes Python code.
2. Streamlit provides functions to create user interface components.
3. The application is executed using the Streamlit command.
4. Streamlit starts a local web server.
5. The browser displays the application.
6. The user interacts with buttons, text fields, sliders, etc.
7. Streamlit reruns the Python script when widget interactions require an update.
8. The application processes the input and displays the updated output.

---

## 3. Definition of Streamlit

**Streamlit is an open-source Python framework used to create interactive web applications, dashboards, and Machine Learning applications directly from Python scripts without requiring extensive frontend development knowledge.**

---

## 4. Advantages of Streamlit

### 1. Easy to Learn and Use

Streamlit has a simple syntax and provides ready-made functions for creating UI components.

We can create web applications using Python without extensive HTML, CSS, or JavaScript knowledge.

### 2. Faster Development

Streamlit reduces the amount of code required to develop web applications.

We can quickly convert Python scripts into interactive applications.

### 3. No Separate Frontend Development Required

Unlike traditional web development, Streamlit allows us to create frontend components directly using Python.

For example:

```python
import streamlit as st

st.title("My Application")

st.write("Welcome to Streamlit")
```

We do not need to separately create HTML pages for this basic interface.

### 4. Excellent for Machine Learning Applications

Streamlit integrates easily with Machine Learning libraries such as:

- Scikit-learn
- TensorFlow
- PyTorch
- XGBoost
- Pandas
- NumPy

We can create interactive interfaces for trained ML models.

### 5. Interactive Components

Streamlit provides several built-in widgets.

Examples:

- `st.button()` - Creates a button.
- `st.text_input()` - Accepts text input.
- `st.number_input()` - Accepts numerical input.
- `st.selectbox()` - Creates a dropdown menu.
- `st.slider()` - Creates a slider.
- `st.file_uploader()` - Uploads files.

### 6. Data Visualization

Streamlit supports different types of charts and graphs.

We can use:
- Matplotlib
- Seaborn
- Plotly
- Altair
- Streamlit's built-in chart functions.

### 7. Easy Deployment

Streamlit applications can be deployed using Streamlit Community Cloud and other hosting platforms.

This makes it easier to share our Machine Learning applications with other people.

### 8. Automatic Script Rerun

Whenever a user interacts with a widget, Streamlit normally reruns the Python script from top to bottom.

This helps update the application based on user interactions.

---

## 5. Practical Example: Creating a Simple Streamlit Application

Let's create a simple application that accepts a user's name and displays a welcome message.

### Step 1: Install Streamlit

Open the terminal and execute:

```bash
pip install streamlit
```

### Step 2: Create a Python File

Create a file named `app.py`.

### Step 3: Write the Following Code

```python
import streamlit as st

# Display the application title
st.title("My First Streamlit Application")

# Display some information
st.write("Welcome to Streamlit!")

# Get user input
name = st.text_input("Enter your name")

# Create a button
if st.button("Submit"):

    if name:
        st.success(f"Welcome, {name}!")

    else:
        st.warning("Please enter your name")
```

### Step 4: Run the Application

Execute the following command:

```bash
streamlit run app.py
```

### Step 5: Open the Application

Streamlit automatically opens the application in your default browser.

Usually, the local URL is:

```text
http://localhost:8501
```

### Expected Output

The browser displays:

```text
My First Streamlit Application

Welcome to Streamlit!

Enter your name: [____________]

[Submit]
```

If the user enters:

```text
Satwik
```

And clicks Submit, the application displays:

```text
Welcome, Satwik!
```

---

## 6. Streamlit in Machine Learning Projects

Streamlit is particularly useful when we want to create an interactive interface for our trained Machine Learning model.

Consider a House Price Prediction application.

### Architecture

```mermaid
flowchart TD
    A["User Opens Streamlit Application"] --> B["Display Input Components"]
    B --> C["User Enters House Details"]
    C --> D["Collect Input Using Streamlit"]
    D --> E["Preprocess Input Data"]
    E --> F["Load Trained ML Model"]
    F --> G["Generate House Price Prediction"]
    G --> H["Display Prediction Using Streamlit"]
```

### Explanation

1. Streamlit displays input fields for house details.
2. The user enters details such as area, bedrooms, and location.
3. Streamlit collects the input.
4. Python preprocesses the input.
5. The trained Machine Learning model generates a prediction.
6. Streamlit displays the predicted house price.

**Important:** Streamlit does not automatically train Machine Learning models. It provides an interactive interface through which users can interact with trained models.

---

## 7. Difference Between Streamlit and Flask

| Streamlit | Flask |
|---|---|
| Python framework for building interactive data applications. | Python micro web framework for building web applications and APIs. |
| Mainly used for ML applications, dashboards, and data visualization. | Used for web applications, backend development, and REST APIs. |
| Provides built-in UI components. | HTML, CSS, and JavaScript are commonly used for frontend development. |
| Minimal frontend coding required. | More flexibility over frontend implementation. |
| Automatically reruns scripts based on widget interactions. | Uses routes and request-response handling. |
| Ideal for ML prototypes and dashboards. | Suitable for custom backend services and API development. |

---

## 8. Key Takeaways

1. Streamlit is an open-source Python framework.
2. It is used to create interactive web applications.
3. It requires minimal frontend development knowledge.
4. It provides built-in widgets such as buttons, sliders, and text inputs.
5. It integrates easily with Machine Learning libraries.
6. It supports data visualization.
7. It can be used to create ML dashboards and prediction applications.
8. It can be executed using `streamlit run app.py`.
9. The default local development port is usually 8501.
10. It is especially useful for quickly converting Python scripts into interactive web applications.

---

## 9. Interview Questions

**Q1. What is Streamlit?**

Answer: Streamlit is an open-source Python framework used to create interactive web applications, dashboards, and Machine Learning applications with minimal frontend development.

**Q2. Why do we use Streamlit in Machine Learning?**

Answer: Streamlit allows us to create interactive user interfaces for trained ML models, collect user input, generate predictions, and display results without developing a separate frontend.

**Q3. Does Streamlit require HTML, CSS, and JavaScript?**

Answer: No. Streamlit provides built-in Python functions to create UI components, so extensive frontend coding is not required.

**Q4. How do you execute a Streamlit application?**

Answer: We execute a Streamlit application using:

```bash
streamlit run app.py
```

**Q5. What happens when a user interacts with a Streamlit widget?**

Answer: Streamlit normally reruns the Python script from top to bottom when a widget interaction changes its value. Session State and caching can help preserve information and optimize execution.

**Q6. Can we deploy Machine Learning models using Streamlit?**

Answer: Yes. We can load trained Machine Learning models and create interactive web interfaces through which users can provide inputs and obtain predictions.

**Q7. What is the default port used by Streamlit?**

Answer: Streamlit generally uses port `8501` for its local development server.

---

## 10. Final Definition

**Streamlit is an open-source Python framework that enables developers and data scientists to build interactive web applications, dashboards, and Machine Learning interfaces directly using Python, without requiring extensive knowledge of frontend technologies such as HTML, CSS, and JavaScript.**

---------------------------------------------------------------------------------------------------------------------------------------



# Widgets in Streamlit

## 1. In-depth Explanation

### What are Widgets in Streamlit?

Widgets in Streamlit are interactive UI components that allow users to interact with a web application and provide input dynamically.

In simple words, widgets are the elements through which users communicate with our Python application.

For example:
- A text box allows users to enter their names.
- A button allows users to trigger an operation.
- A slider allows users to select numerical values.
- A dropdown allows users to select an option.
- A file uploader allows users to upload datasets.

Streamlit provides built-in widget functions, so we do not need to write separate HTML, CSS, or JavaScript code to create these components.

### Why do we need Widgets?

Consider a Machine Learning application that predicts house prices.

We need to collect the following information from users:

- Area of the house.
- Number of bedrooms.
- Number of bathrooms.
- Location of the house.

Instead of manually entering these values inside Python code, we can use Streamlit widgets to collect the inputs dynamically.

The collected values can then be passed to our trained Machine Learning model to generate predictions.

### How do Widgets Work?

1. The developer creates widgets using Streamlit functions.
2. Streamlit displays those widgets in the browser.
3. The user interacts with the widgets.
4. The selected or entered values are stored in Python variables.
5. Streamlit reruns the script when widget values change.
6. The application processes the new values.
7. Updated results are displayed in the browser.

---

## 2. Flowchart Using Mermaid

```mermaid
flowchart TD
    A["Developer Writes Python Code"] --> B["Create Streamlit Widgets"]
    B --> C["Display Widgets in Browser"]
    C --> D["User Interacts with Widgets"]
    D --> E["Collect User Input"]
    E --> F["Store Values in Python Variables"]
    F --> G["Execute Application Logic"]
    G --> H["Generate Output"]
    H --> I["Display Updated Result"]
```

### Flow Explanation

1. We create widgets using Streamlit functions.
2. Streamlit displays them in the browser.
3. Users enter values or select options.
4. The selected values are assigned to Python variables.
5. Python processes the input.
6. The output is displayed in the application.

---

## 3. Types of Widgets in Streamlit

Streamlit provides different types of widgets depending on the kind of user interaction required.

### A. Button Widget

**Function:** `st.button()`

Used to create a clickable button that triggers an operation when pressed.

Example:

```python
import streamlit as st

if st.button("Click Me"):
    st.success("Button Clicked!")
```

Explanation:

- `st.button()` creates a button.
- When the user clicks it, the function returns `True` for that interaction.
- The code inside the if block executes.

### B. Text Input Widget

**Function:** `st.text_input()`

Used to collect a single-line text input from the user.

Example:

```python
import streamlit as st

name = st.text_input("Enter Your Name")

if name:
    st.write("Welcome", name)
```

Explanation:

- Displays a text input field.
- The entered value is stored in the `name` variable.
- We can use that value in our Python application.

### C. Text Area Widget

**Function:** `st.text_area()`

Used to collect multiple lines of text.

Example:

```python
import streamlit as st

message = st.text_area("Enter Your Message")

if message:
    st.write("Your Message:", message)
```

Use cases:
- Feedback forms.
- Comments.
- Text classification.
- Sentiment analysis.

### D. Number Input Widget

**Function:** `st.number_input()`

Used to collect numerical values from users.

Example:

```python
import streamlit as st

age = st.number_input(
    "Enter Your Age",
    min_value=1,
    max_value=100,
    value=21
)

st.write("Your Age:", age)
```

Use cases:
- Age prediction.
- Salary prediction.
- House price prediction.

### E. Slider Widget

**Function:** `st.slider()`

Allows users to select a value within a specified range.

Example:

```python
import streamlit as st

marks = st.slider(
    "Select Your Marks",
    min_value=0,
    max_value=100,
    value=50
)

st.write("Selected Marks:", marks)
```

Use cases:
- Selecting model parameters.
- Selecting age ranges.
- Adjusting thresholds.

### F. Selectbox Widget

**Function:** `st.selectbox()`

Used to create a dropdown menu where users can select one option.

Example:

```python
import streamlit as st

course = st.selectbox(
    "Select Your Course",
    ["CSE", "ECE", "EEE", "IT"]
)

st.write("Selected Course:", course)
```

Use cases:
- Selecting a city.
- Selecting a product category.
- Choosing an ML algorithm.

### G. Multiselect Widget

**Function:** `st.multiselect()`

Allows users to select multiple options from a list.

Example:

```python
import streamlit as st

skills = st.multiselect(
    "Select Your Skills",
    ["Python", "Java", "SQL", "Machine Learning"]
)

st.write("Selected Skills:", skills)
```

Use cases:
- Selecting multiple features.
- Selecting multiple categories.
- Choosing multiple filters.

### H. Radio Widget

**Function:** `st.radio()`

Allows users to select exactly one option from multiple choices.

Example:

```python
import streamlit as st

gender = st.radio(
    "Select Gender",
    ["Male", "Female", "Other"]
)

st.write("Selected Option:", gender)
```

### I. Checkbox Widget

**Function:** `st.checkbox()`

Creates a checkbox that allows users to select or deselect an option.

Example:

```python
import streamlit as st

agree = st.checkbox("I Agree")

if agree:
    st.success("You Agreed!")
```

### J. Date Input Widget

**Function:** `st.date_input()`

Allows users to select a date.

Example:

```python
import streamlit as st

date = st.date_input("Select a Date")

st.write("Selected Date:", date)
```

### K. Time Input Widget

**Function:** `st.time_input()`

Allows users to select a time.

Example:

```python
import streamlit as st

time = st.time_input("Select Time")

st.write("Selected Time:", time)
```

### L. File Uploader Widget

**Function:** `st.file_uploader()`

Allows users to upload files into the Streamlit application.

Example:

```python
import streamlit as st

file = st.file_uploader(
    "Upload a CSV File",
    type=["csv"]
)

if file is not None:
    st.write("File Uploaded Successfully!")
```

Use cases:
- Uploading datasets.
- Uploading images.
- Uploading documents.
- Performing data analysis.

### M. Color Picker Widget

**Function:** `st.color_picker()`

Allows users to select a color.

Example:

```python
import streamlit as st

color = st.color_picker(
    "Choose a Color",
    "#00f900"
)

st.write("Selected Color:", color)
```

### N. Download Button Widget

**Function:** `st.download_button()`

Allows users to download data or files from a Streamlit application.

Example:

```python
import streamlit as st

data = "Hello, Welcome to Streamlit!"

st.download_button(
    label="Download File",
    data=data,
    file_name="message.txt",
    mime="text/plain"
)
```

---

## 4. Practical Example: Combining Multiple Widgets

Let's create one application that uses different Streamlit widgets.

### Python Code

```python
import streamlit as st

st.title("Student Information System")

# Text Input
name = st.text_input("Enter Your Name")

# Number Input
age = st.number_input(
    "Enter Your Age",
    min_value=1,
    max_value=100,
    value=21
)

# Selectbox
department = st.selectbox(
    "Select Department",
    ["CSE", "ECE", "EEE", "IT"]
)

# Slider
marks = st.slider(
    "Select Your Marks",
    0,
    100,
    50
)

# Radio
gender = st.radio(
    "Select Gender",
    ["Male", "Female", "Other"]
)

# Checkbox
agree = st.checkbox("Confirm Details")

# Button
if st.button("Submit"):

    if name and agree:

        st.success("Details Submitted Successfully!")

        st.write("Name:", name)
        st.write("Age:", age)
        st.write("Department:", department)
        st.write("Marks:", marks)
        st.write("Gender:", gender)

    else:
        st.warning("Enter your name and confirm details.")
```

### Execute the Application

Install Streamlit:

```bash
pip install streamlit
```

Run the application:

```bash
streamlit run app.py
```

The application opens in the browser, usually at:

```text
http://localhost:8501
```

---

## 5. Important Difference Between Widgets

| Widget | Function | Purpose |
|---|---|---|
| Button | `st.button()` | Trigger an action |
| Text Input | `st.text_input()` | Collect single-line text |
| Text Area | `st.text_area()` | Collect multiple lines |
| Number Input | `st.number_input()` | Collect numerical values |
| Slider | `st.slider()` | Select a value from a range |
| Selectbox | `st.selectbox()` | Select one dropdown option |
| Multiselect | `st.multiselect()` | Select multiple options |
| Radio | `st.radio()` | Select one option |
| Checkbox | `st.checkbox()` | Select or deselect an option |
| Date Input | `st.date_input()` | Select a date |
| Time Input | `st.time_input()` | Select a time |
| File Uploader | `st.file_uploader()` | Upload files |
| Color Picker | `st.color_picker()` | Select a color |
| Download Button | `st.download_button()` | Download files or data |

---

## 6. Advantages of Streamlit Widgets

1. **Easy to Use:** Widgets can be created using simple Python functions.
2. **No Frontend Coding:** No need to write separate HTML, CSS, or JavaScript for standard widgets.
3. **Interactive Applications:** Users can interact with applications dynamically.
4. **Faster Development:** Reduces the time required to develop application interfaces.
5. **Machine Learning Integration:** Makes it easy to collect input and pass it to ML models.
6. **Data Collection:** Allows developers to collect different types of user input.
7. **Built-in Components:** Provides ready-made UI components.

---

## 7. Application of Widgets in Machine Learning

Consider a House Price Prediction application.

We can use:

- `st.number_input()` to collect the area of the house.
- `st.selectbox()` to select the location.
- `st.slider()` to select the number of bedrooms.
- `st.button()` to trigger the prediction.
- `st.success()` to display the predicted price.

### Architecture

```mermaid
flowchart TD
    A["User Opens ML Application"] --> B["Streamlit Widgets"]
    B --> C["Collect House Details"]
    C --> D["Preprocess Input"]
    D --> E["Trained ML Model"]
    E --> F["Generate Prediction"]
    F --> G["Display Prediction Using Streamlit"]
```

---

## 8. Key Takeaways

1. Widgets are interactive UI components in Streamlit.
2. They allow users to provide input to Python applications.
3. Streamlit provides built-in widgets for text, numbers, selections, dates, files, etc.
4. Widget values can be stored in Python variables.
5. Streamlit normally reruns the script when widget values change.
6. Widgets are particularly useful for developing Machine Learning applications and dashboards.

---

## 9. Interview Questions

**Q1. What are widgets in Streamlit?**

Answer: Widgets are interactive UI components that allow users to interact with Streamlit applications and provide inputs dynamically.

**Q2. What is the difference between selectbox and multiselect?**

Answer: `st.selectbox()` allows users to select only one option, whereas `st.multiselect()` allows users to select multiple options.

**Q3. What is the difference between text_input and text_area?**

Answer: `st.text_input()` accepts single-line text, whereas `st.text_area()` accepts multiple lines of text.

**Q4. Which widget is used to upload files?**

Answer: `st.file_uploader()` is used to upload files into a Streamlit application.

**Q5. Which widget is used to select a value within a range?**

Answer: `st.slider()` is used to select a value within a specified range.

**Q6. What happens when a user interacts with a Streamlit widget?**

Answer: Streamlit normally reruns the Python script from top to bottom when a widget value changes, updating the application based on the new value.

---

## 10. Final Definition

**Streamlit Widgets** are built-in interactive user interface components that allow users to provide inputs, select options, upload files, and trigger actions within Streamlit applications using simple Python functions.

------------------------------------------------------------------------------------------------------------



# Decorators in Streamlit

## 1. In-depth Explanation

### What are Decorators in Streamlit?

Decorators in Streamlit are Python functions that modify or extend the behaviour of other functions without changing their original implementation.

Streamlit provides several built-in decorators that help improve application performance, manage execution, cache data, and control how functions behave.

Before understanding Streamlit decorators, let's understand the basic concept of a Python decorator.

### What is a Python Decorator?

A decorator is a function that takes another function as an argument, adds additional functionality to it, and returns the modified function.

Example:

```python
def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def greet():
    print("Hello World")


greet()
```

Output:

```text
Before function execution
Hello World
After function execution
```

### How does @my_decorator work?

The following code:

```python
@my_decorator
def greet():
    print("Hello World")
```

Is equivalent to:

```python
def greet():
    print("Hello World")

greet = my_decorator(greet)
```

The `@` symbol is used to apply a decorator to a function.

### Why do we need Decorators in Streamlit?

Streamlit applications rerun their Python scripts when users interact with widgets.

Suppose we have a Machine Learning application that loads a large dataset or trains a model.

If the same expensive operation executes repeatedly, it can increase execution time.

Streamlit decorators help us avoid unnecessary computations by caching results or controlling execution.

---

## 2. Flowchart Using Mermaid

### Working of a Decorator

```mermaid
flowchart TD
    A["Original Function"] --> B["Pass Function to Decorator"]
    B --> C["Decorator Receives Function"]
    C --> D["Add Additional Functionality"]
    D --> E["Return Modified Function"]
    E --> F["Execute Decorated Function"]
    F --> G["Get Final Output"]
```

### Working of Streamlit Caching

```mermaid
flowchart TD
    A["Call Decorated Function"] --> B["Check Cache"]
    B --> C{"Result Already Cached?"}
    C -->|Yes| D["Return Cached Result"]
    C -->|No| E["Execute Function"]
    E --> F["Store Result in Cache"]
    F --> G["Return Result"]
```

---

## 3. Important Decorators in Streamlit

Streamlit provides several decorators. The most important ones are:

| Decorator | Purpose |
|---|---|
| `@st.cache_data` | Caches data and function results. |
| `@st.cache_resource` | Caches shared resources such as ML models and database connections. |
| `@st.dialog` | Defines a dialog or modal window. |
| `@st.fragment` | Allows part of an application to rerun independently. |
| `@st.cache` | Legacy caching decorator; deprecated in modern Streamlit versions. |

Let's understand each decorator individually.

---

## 4. @st.cache_data

### Explanation

`@st.cache_data` is used to cache the results of functions that return data.

When a function is called for the first time, Streamlit executes it and stores its result.

When the same function is called again with the same arguments and unchanged dependencies, Streamlit can return the cached result instead of executing the function again.

This improves application performance.

### Why do we use @st.cache_data?

Consider a situation where we have a CSV dataset containing one million records.

Reading the dataset repeatedly can consume unnecessary execution time.

Using `@st.cache_data`, we can cache the loaded dataset and reuse the cached result.

### Example

```python
import streamlit as st
import pandas as pd

@st.cache_data
def load_data():

    print("Loading Dataset...")

    df = pd.read_csv("data.csv")

    return df


df = load_data()

st.dataframe(df)
```

### Explanation

1. `@st.cache_data` decorates the `load_data()` function.
2. When the function is called for the first time, the CSV file is loaded.
3. Streamlit stores the returned DataFrame in its cache.
4. On subsequent calls with the same cache key, Streamlit reuses the cached result.
5. The dataset does not need to be read from the file again unless the cache is invalidated.

### Applications

- Loading CSV files.
- Data preprocessing.
- Performing expensive calculations.
- Fetching data from APIs.
- Generating reports.

---

## 5. @st.cache_resource

### Explanation

`@st.cache_resource` is used to cache resources that are expensive to create and should be reused across reruns.

Unlike `@st.cache_data`, which is intended for data results, `@st.cache_resource` is designed for shared resources.

Examples include:

- Machine Learning models.
- Deep Learning models.
- Database connections.
- Expensive shared objects.

### Why do we use @st.cache_resource?

Suppose we have trained a Machine Learning model and saved it using Pickle.

Loading the model repeatedly can be expensive.

We can use `@st.cache_resource` to load the model once and reuse the same resource across application reruns.

### Example

```python
import streamlit as st
import pickle

@st.cache_resource
def load_model():

    with open("model.pkl", "rb") as file:

        model = pickle.load(file)

    return model


model = load_model()

st.success("Machine Learning Model Loaded Successfully!")
```

### Explanation

1. `@st.cache_resource` decorates the `load_model()` function.
2. The model is loaded during the first function execution.
3. Streamlit caches the model object.
4. During subsequent reruns, the cached model is reused.
5. This avoids repeatedly loading the model from disk.

**Important:** Cached resources may be shared across users and sessions. Be careful with mutable objects and thread safety.

---

## 6. Difference Between @st.cache_data and @st.cache_resource

This is one of the most important Streamlit interview questions.

| @st.cache_data | @st.cache_resource |
|---|---|
| Used to cache data results. | Used to cache shared resources. |
| Returns cached data values. | Returns the same cached resource object. |
| Uses serialization for cached values. | Does not use the same data-copying behaviour. |
| Suitable for DataFrames and calculations. | Suitable for ML models and database connections. |
| Cached data is generally returned as a copy. | Cached resources can be shared and mutated. |

### Simple Example

```python
import streamlit as st

@st.cache_data
def calculate_sum(a, b):

    return a + b


@st.cache_resource
def create_resource():

    return {"model": "Machine Learning Model"}


result = calculate_sum(10, 20)

resource = create_resource()

st.write(result)

st.write(resource)
```

---

## 7. @st.dialog

### Explanation

`@st.dialog` is used to create dialog boxes or modal windows in Streamlit.

A dialog is a small window that appears over the main application.

It is useful for displaying messages, collecting additional information, or confirming user actions.

### Example

```python
import streamlit as st

@st.dialog("Login")
def login():

    username = st.text_input("Enter Username")

    if st.button("Submit"):

        st.success(f"Welcome {username}!")


if st.button("Open Login"):

    login()
```

### Applications

- Login windows.
- Confirmation messages.
- Feedback forms.
- Displaying additional information.

---

## 8. @st.fragment

### Explanation

`@st.fragment` is used to create a section of a Streamlit application that can rerun independently.

Normally, when a widget changes, Streamlit reruns the entire application script.

However, using `@st.fragment`, we can isolate a particular section so that interactions inside that fragment can rerun only that section.

This can improve efficiency in applications containing multiple independent components.

### Example

```python
import streamlit as st

st.title("Streamlit Fragment Example")

@st.fragment
def counter():

    if "count" not in st.session_state:
        st.session_state.count = 0

    if st.button("Increment"):

        st.session_state.count += 1

    st.write("Count:", st.session_state.count)


counter()

st.write("This is outside the fragment.")
```

### Explanation

1. `@st.fragment` decorates the counter function.
2. The counter function becomes an independently rerunnable fragment.
3. Clicking the Increment button reruns the fragment.
4. The application section outside the fragment does not need to rerun because of that fragment interaction.

---

## 9. @st.cache

### Explanation

`@st.cache` was an older caching decorator provided by Streamlit.

It was previously used for caching data and resources.

However, it has been deprecated and replaced by two separate decorators:

- `@st.cache_data`
- `@st.cache_resource`

Therefore, modern Streamlit applications should generally use these newer decorators.

---

## 10. Practical Example: Using Decorators in a Machine Learning Application

Suppose we are developing a Machine Learning application that predicts house prices.

We have:
- A trained Machine Learning model saved as `model.pkl`.
- A dataset saved as `houses.csv`.
- A Streamlit frontend.

We can use decorators to optimize our application.

### Project Structure

```text
ML_Project/
│
├── app.py
├── model.pkl
└── houses.csv
```

### Python Code

```python
import streamlit as st
import pandas as pd
import pickle

st.title("House Price Prediction")

# Cache dataset
@st.cache_data
def load_data():

    return pd.read_csv("houses.csv")


# Cache ML model
@st.cache_resource
def load_model():

    with open("model.pkl", "rb") as file:

        model = pickle.load(file)

    return model


# Load dataset and model
data = load_data()

model = load_model()

st.subheader("Enter House Details")

area = st.number_input("Enter Area")

bedrooms = st.number_input(
    "Enter Number of Bedrooms",
    min_value=1,
    value=2
)

# Prediction
if st.button("Predict Price"):

    input_data = [[area, bedrooms]]

    prediction = model.predict(input_data)

    st.success(f"Predicted House Price: {prediction[0]}")
```

### Explanation

1. `@st.cache_data` caches the loaded dataset.
2. `@st.cache_resource` caches the trained ML model.
3. The user enters the house details.
4. Streamlit collects the input values.
5. The model generates the prediction.
6. Streamlit displays the predicted price.

Note: The input features, preprocessing steps, and their order must match the training pipeline of the actual model.

---

## 11. Key Takeaways

1. Decorators are used to modify or extend the behaviour of functions.
2. Streamlit provides built-in decorators for caching and controlling execution.
3. `@st.cache_data` is used for caching data and computation results.
4. `@st.cache_resource` is used for caching shared resources such as ML models.
5. `@st.dialog` is used to create modal dialog windows.
6. `@st.fragment` allows independent reruns of application sections.
7. `@st.cache` is deprecated and should generally be avoided in new applications.
8. Decorators are especially useful for improving the performance of Machine Learning applications.

---

## 12. Interview Questions

**Q1. What is a decorator in Python?**

Answer: A decorator is a function that takes another function as an argument, extends its functionality, and returns the modified function without changing the original function's implementation.

**Q2. What are decorators in Streamlit?**

Answer: Streamlit decorators are built-in function decorators used to add functionality such as caching, resource management, dialogs, and independent application execution.

**Q3. What is @st.cache_data?**

Answer: It is used to cache the results of data-processing functions so that repeated calls with the same cache key can reuse previously computed results.

**Q4. What is @st.cache_resource?**

Answer: It is used to cache shared resources such as Machine Learning models and database connections so they can be reused across application reruns.

**Q5. What is the difference between @st.cache_data and @st.cache_resource?**

Answer: `@st.cache_data` is intended for caching data results, whereas `@st.cache_resource` is intended for caching shared resource objects.

**Q6. Why do we use @st.fragment?**

Answer: It allows a particular section of a Streamlit application to rerun independently instead of rerunning the entire script for interactions within that fragment.

**Q7. Is @st.cache still recommended?**

Answer: No. It is deprecated. Modern Streamlit applications should use `@st.cache_data` and `@st.cache_resource`.

---

## 13. Final Definition

**Streamlit Decorators** are Python function decorators provided by Streamlit to extend function behaviour and manage application execution. They are commonly used for caching data, reusing Machine Learning models, creating dialog windows, and independently rerunning application sections.
