
# Flask Framework

## 1. What is Flask Framework?

Flask is a lightweight, open-source Python web framework used to develop web applications and REST APIs.

In simple words, Flask acts as a bridge between the frontend (client) and the backend (server). It allows applications to communicate with Python code and perform operations such as processing data, accessing databases, and generating Machine Learning predictions.

### Why do we need Flask?

Consider a scenario where we have developed a Machine Learning model that predicts whether a person has diabetes.

We have trained our model using Python and Scikit-learn. Now, we want users to interact with our model through a web application.

This is where Flask comes into the picture.

Flask helps us:
1. Receive input from users.
2. Process the input data.
3. Pass the input to the trained Machine Learning model.
4. Generate predictions.
5. Return the predictions to the frontend.

### Why is Flask called a Micro Framework?

Flask is called a micro framework because it provides only the essential features required to build web applications.

It does not force developers to use a large collection of built-in tools. Developers can choose additional libraries and extensions according to their project requirements.

---

## 2. How Does Flask Work?

Flask follows the Client-Server Architecture.

### Important Components

| Component | Description |
|---|---|
| Client | The user or frontend application that sends requests. |
| Server | The Flask application that receives and processes requests. |
| Route | Defines a URL endpoint in the application. |
| View Function | A Python function executed when a particular route is accessed. |
| Request | Represents incoming data from the client. |
| Response | Data returned by Flask to the client. |
| API | Allows different applications to communicate. |
| HTTP Methods | GET, POST, PUT, DELETE, etc. |

### Flask Execution Flow

```mermaid
flowchart TD
    A["User / Client"] --> B["Send HTTP Request"]
    B --> C["Flask Application"]
    C --> D["URL Routing"]
    D --> E["View Function"]
    E --> F["Receive Input Data"]
    F --> G["Preprocess Input"]
    G --> H["Load / Access Trained ML Model"]
    H --> I["Generate Prediction"]
    I --> J["Flask Creates Response"]
    J --> K["Send HTTP Response"]
    K --> L["Display Result to User"]
```

### Step-by-Step Explanation

1. The user sends input through the frontend.
2. Flask receives the HTTP request.
3. Flask identifies the corresponding route.
4. The associated Python view function executes.
5. Input data is passed to the Machine Learning model.
6. The model generates a prediction.
7. Flask sends the prediction back to the client.

---

## 3. Definition of Flask

Flask is a lightweight, open-source Python web framework used to develop web applications and REST APIs. It provides essential features such as URL routing, request handling, and response generation, allowing developers to build flexible web applications.

---

## 4. Example: Creating a Simple Flask Application

### Step 1: Install Flask

```bash
pip install flask
```

### Step 2: Create a Python File

Create a file named `app.py`.

```python
from flask import Flask

# Create Flask application
app = Flask(__name__)

# Define a route
@app.route('/')
def home():
    return "Welcome to Flask Framework!"

# Run the application
if __name__ == '__main__':
    app.run(debug=True)
```

### Step 3: Execute the Application

Run the following command in the terminal:

```bash
python app.py
```

You will see an output similar to:

```text
 * Running on http://127.0.0.1:5000
```

### Step 4: Open the Application

Open the following URL in your browser:

http://127.0.0.1:5000

**Expected Output:**

```text
Welcome to Flask Framework!
```

### Understanding the Code

| Code | Explanation |
|---|---|
| `from flask import Flask` | Imports the Flask class. |
| `app = Flask(__name__)` | Creates a Flask application instance. |
| `@app.route('/')` | Maps the root URL to a Python function. |
| `def home()` | Function executed when the route is accessed. |
| `return` | Sends a response to the client. |
| `app.run(debug=True)` | Starts the development server with debugging enabled. |

---

## 5. Flask in Machine Learning Projects

Flask is commonly used to deploy trained Machine Learning models.

For example, consider a Diabetes Prediction System.

### Architecture

```mermaid
flowchart TD
    A["Frontend (HTML / Streamlit)"] --> B["Flask Backend"]
    B --> C["Receive User Input"]
    C --> D["Preprocess Input"]
    D --> E["Load Trained ML Model"]
    E --> F["Generate Prediction"]
    F --> G["Return Prediction Through Flask"]
    G --> H["Display Result to User"]
```

### Explanation

1. **Frontend:** Collects input from the user.
2. **Flask Backend:** Receives the input through an HTTP request.
3. **Preprocessing:** Converts the input into the format expected by the model.
4. **ML Model:** Uses the trained model to generate predictions.
5. **Flask Response:** Returns the prediction to the frontend.
6. **Output:** Displays the prediction to the user.

**Important:** Flask does not automatically train Machine Learning models. It helps deploy an already-trained model and make it accessible through web applications and APIs.

---

## 6. Flask vs Django

| Flask | Django |
|---|---|
| Lightweight micro framework. | Full-fledged web framework. |
| Minimal built-in features. | Provides many built-in features. |
| Highly flexible. | Follows a more structured approach. |
| Suitable for small applications and APIs. | Suitable for larger, feature-rich applications. |
| Developers choose additional libraries. | Includes ORM, authentication, admin panel, etc. |

---

## 7. Key Takeaways

- Flask is a Python web framework.
- Flask is classified as a micro framework.
- Flask is used to develop web applications and REST APIs.
- Flask supports URL routing and HTTP request handling.
- Flask can connect frontend applications with backend Python code.
- Flask is commonly used to deploy Machine Learning models.
- Flask does not train ML models; it provides an interface to access their predictions.

## 8. Interview Question

**Q: What is Flask, and why is it used in Machine Learning projects?**

**Answer:**

Flask is a lightweight Python web framework used to develop web applications and REST APIs. In Machine Learning projects, Flask is used to deploy trained models by creating API endpoints that accept user input, pass it to the model, and return predictions to the client.

-----------------------------------------------------------------------------------

# How to Integrate HTML with Flask?

## 1. In-depth Explanation

HTML and Flask can be integrated to create dynamic web applications.

Let's understand their individual responsibilities first.

- **HTML:** Used to create the structure of a web page. It defines elements such as headings, buttons, forms, input fields, tables, etc.
- **Flask:** Used as the backend framework. It handles user requests, processes data using Python, communicates with databases, and returns responses.

### How do HTML and Flask communicate?

Suppose we want to create a simple application where a user enters their name, clicks a Submit button, and Flask displays a welcome message.

The process works like this:

1. The user opens the Flask application in a browser.
2. Flask sends an HTML page to the browser.
3. The user enters their name in an HTML input field.
4. When the user clicks Submit, the HTML form sends the data to Flask.
5. Flask receives the submitted data using Python.
6. Flask processes the data.
7. Flask sends a response back to the browser.

### Important Flask concepts used for HTML integration

| Concept | Purpose |
|---|---|
| `templates` | Folder used to store HTML files. |
| `render_template()` | Renders and returns an HTML file. |
| `request` | Accesses data submitted by the user. |
| `@app.route()` | Defines application URLs. |
| `methods` | Specifies allowed HTTP methods such as GET and POST. |
| `url_for()` | Generates URLs for Flask routes. |

### Understanding the templates folder

Flask follows a predefined folder structure for HTML templates.

By default, Flask looks for HTML files inside a folder named `templates`.

**Project Structure:**

```text
FlaskProject/
│
├── app.py
│
└── templates/
    ├── index.html
    └── result.html
```

- `app.py`: Contains the Flask backend code.
- `templates/`: Stores HTML files.
- `index.html`: Displays the input form.
- `result.html`: Displays the output received from Flask.

---

## 2. Flowchart Using Mermaid

```mermaid
flowchart TD
    A["User opens website"] --> B["Flask Server"]
    B --> C["render_template(index.html)"]
    C --> D["HTML page displayed in browser"]
    D --> E["User enters name"]
    E --> F["Clicks Submit"]
    F --> G["HTML Form sends POST Request"]
    G --> H["Flask receives data using request.form"]
    H --> I["Python processes the data"]
    I --> J["render_template(result.html)"]
    J --> K["Result displayed in browser"]
```

### Flow Explanation

1. Flask receives a GET request from the browser.
2. Flask uses `render_template()` to return the HTML page.
3. The user enters information into the HTML form.
4. The form submits the information using the POST method.
5. Flask receives the information using `request.form`.
6. Flask processes the information using Python.
7. Flask returns another HTML page containing the result.

---

## 3. Definition

**HTML-Flask Integration** is the process of connecting HTML frontend pages with a Python Flask backend, allowing users to interact with web applications through HTML forms while Flask handles requests, processes data, and returns dynamic responses.

---

## 4. Practical Example

Let's develop a simple application that accepts a user's name and displays a welcome message.

### Step 1: Create the Project Structure

```text
FlaskProject/
│
├── app.py
│
└── templates/
    ├── index.html
    └── result.html
```

### Step 2: Create the HTML Page (index.html)

Inside the `templates` folder, create `index.html`.

```html
<!DOCTYPE html>
<html>
<head>
    <title>Flask Application</title>
</head>
<body>

    <h1>Welcome to Flask</h1>

    <form action="/submit" method="POST">

        <label>Enter Your Name:</label>

        <input type="text" name="username" required>

        <button type="submit">Submit</button>

    </form>

</body>
</html>
```

### Understanding the HTML Code

- `<form>`: Creates a form to collect user input.
- `action="/submit"`: Sends form data to the `/submit` Flask route.
- `method="POST"`: Sends data through an HTTP POST request.
- `name="username"`: Identifies the input field so Flask can retrieve its value.
- `<button>`: Submits the form.

### Step 3: Create the Flask Backend (app.py)

```python
from flask import Flask, render_template, request

# Create Flask application
app = Flask(__name__)

# Display HTML page
@app.route('/')
def home():
    return render_template('index.html')


# Handle form submission
@app.route('/submit', methods=['POST'])
def submit():

    # Get data from HTML form
    name = request.form['username']

    # Send data to result.html
    return render_template('result.html', username=name)


# Run Flask application
if __name__ == '__main__':
    app.run(debug=True)
```

### Understanding the Flask Code

| Code | Explanation |
|---|---|
| `Flask` | Imports the Flask framework. |
| `render_template` | Loads and renders HTML files. |
| `request` | Accesses incoming request data. |
| `@app.route('/')` | Defines the home page URL. |
| `render_template('index.html')` | Displays the HTML page. |
| `methods=['POST']` | Allows POST requests on this route. |
| `request.form['username']` | Retrieves the submitted username. |
| `render_template('result.html', username=name)` | Passes Python data to the HTML template. |

### Step 4: Create result.html

Inside the `templates` folder, create `result.html`.

```html
<!DOCTYPE html>
<html>
<head>
    <title>Result Page</title>
</head>
<body>

    <h1>Form Submitted Successfully!</h1>

    <h2>Welcome, {{ username }}!</h2>

</body>
</html>
```

### Understanding Jinja2 Template Expressions

`{{ username }}` is a Jinja2 template expression.

Flask uses the Jinja2 template engine to insert Python variables into HTML pages.

For example:

```python
render_template('result.html', username="Satwik")
```

The HTML expression:

```html
{{ username }}
```

Will be replaced with:

```text
Satwik
```

### Step 5: Install Flask

```bash
pip install flask
```

### Step 6: Run the Application

Execute the following command in the terminal:

```bash
python app.py
```

You will see output similar to:

```text
* Running on http://127.0.0.1:5000
```

### Step 7: Open the Application

Open the following URL in your browser:

http://127.0.0.1:5000/

**Expected Output:**

Initially, the browser displays:

```text
Welcome to Flask

Enter Your Name: [____________]

[Submit]
```

Suppose the user enters:

```text
Satwik
```

After clicking Submit, Flask processes the request and displays:

```text
Form Submitted Successfully!

Welcome, Satwik!
```

---

## 5. Important Concepts to Remember

### Difference Between GET and POST

| GET | POST |
|---|---|
| Used to retrieve information. | Used to submit information. |
| Data is generally sent through URL parameters. | Data is sent in the request body. |
| Commonly used to display pages. | Commonly used for form submissions. |
| Example: Opening a homepage. | Example: Submitting a registration form. |

### Difference Between render_template() and redirect()

**render_template():**
- Loads an HTML file.
- Renders the HTML using Jinja2.
- Returns the rendered HTML as a response.

**redirect():**
- Redirects the browser to another URL.
- Commonly used after form submissions or successful operations.

### Where Should CSS and JavaScript Files Be Stored?

Flask uses a separate `static` folder for CSS, JavaScript, and images.

Updated project structure:

```text
FlaskProject/
│
├── app.py
│
├── templates/
│   ├── index.html
│   └── result.html
│
└── static/
    ├── style.css
    ├── script.js
    └── images/
```

To connect CSS with HTML:

```html
<link rel="stylesheet"
      href="{{ url_for('static', filename='style.css') }}">
```

---

## 6. Application in Machine Learning Projects

When developing an ML application, HTML and Flask work together as follows:

- **HTML:** Collects input from the user.
- **Flask:** Receives the input.
- **Python:** Preprocesses the input.
- **Machine Learning Model:** Generates predictions.
- **Flask:** Sends predictions back to HTML.
- **HTML:** Displays the prediction result.

### Machine Learning Application Architecture

```mermaid
flowchart TD
    A["Frontend - HTML / CSS"] --> B["Flask Backend"]
    B --> C["Receive User Input"]
    C --> D["Preprocess Input"]
    D --> E["Load Trained ML Model"]
    E --> F["Generate Prediction"]
    F --> G["Return Prediction Through Flask"]
    G --> H["Display Result to User"]
```

**Important:** Flask does not automatically train Machine Learning models. It helps deploy an already-trained model and make it accessible through web applications and APIs.

---

## 7. Key Takeaways

1. HTML is used to create the frontend structure.
2. Flask is used to develop the Python backend.
3. Flask stores HTML files inside the `templates` folder by default.
4. `render_template()` is used to display HTML pages.
5. `request.form` is used to retrieve HTML form data.
6. HTML forms can communicate with Flask using GET and POST methods.
7. Jinja2 allows Python variables to be displayed dynamically in HTML.
8. Flask uses the `static` folder for CSS, JavaScript, and images.
9. Flask is commonly used to deploy Machine Learning models.

---

## 8. Interview Questions

**Q1. How do you integrate HTML with Flask?**

**Answer:** HTML can be integrated with Flask by storing HTML files inside the `templates` folder and using the `render_template()` function to display them. HTML forms send user data to Flask routes, where the backend processes the data using Python.

**Q2. What is the purpose of the templates folder?**

**Answer:** The templates folder stores HTML files that Flask renders and returns to the browser using `render_template()`.

**Q3. What is Jinja2?**

**Answer:** Jinja2 is a template engine used by Flask to dynamically generate HTML pages by inserting Python variables and evaluating template expressions.

**Q4. How do you retrieve form data in Flask?**

**Answer:** We use the `request` object. For POST forms, `request.form` retrieves the submitted form fields.

**Q5. Can Flask be used to deploy Machine Learning models?**

**Answer:** Yes. Flask can create REST API endpoints that accept input data, pass it to a trained Machine Learning model, and return the prediction to the frontend.

---

## 9. Final Definition

**HTML-Flask Integration** is the process of connecting an HTML-based frontend with a Python Flask backend to create interactive web applications. HTML handles the user interface, while Flask processes user requests, executes Python logic, interacts with Machine Learning models, and returns dynamic responses.

----------------------------------------------------------------------------------------------------


# Jinja2 Template and WSGI in Flask

# 1. What is Jinja2 Template?

## 1. In-depth Explanation

Jinja2 is a Python-based template engine used by Flask to dynamically generate HTML pages.

In simple words, Jinja2 acts as a bridge between Python code and HTML.

Normally, HTML contains static content. For example:

```html
<h1>Welcome Satwik</h1>
```

Here, the name is fixed. If we want to display different names based on user input, manually changing the HTML every time is not practical.

This is where Jinja2 comes into the picture.

Jinja2 allows us to pass Python variables into HTML and dynamically display their values.

### Why do we need Jinja2?

Consider a Flask application where users enter their names.

We want to display a personalized welcome message.

Instead of creating separate HTML files for every user, we can create one HTML file and dynamically insert the username using Jinja2.

### How does Jinja2 work?

1. The user sends a request to the Flask application.
2. Flask executes the corresponding Python function.
3. The Python function prepares the required data.
4. Flask passes the data to an HTML template using `render_template()`.
5. Jinja2 processes the template and replaces the expressions with actual values.
6. Flask returns the generated HTML page to the browser.

### Important Jinja2 Syntax

Jinja2 provides different types of syntax.

#### A. Variable Expression: {{ }}

Used to display variables or expressions.

Example:

```html
<h1>Welcome {{ username }}</h1>
```

If the Python variable contains:

```python
username = "Satwik"
```

Output:

```html
<h1>Welcome Satwik</h1>
```

#### B. Statement: {% %}

Used for programming logic such as conditions and loops.

Example: If condition

```html
{% if marks >= 40 %}
    <h2>Pass</h2>
{% else %}
    <h2>Fail</h2>
{% endif %}
```

Example: For loop

```html
{% for name in names %}
    <h3>{{ name }}</h3>
{% endfor %}
```

#### C. Comment: {# #}

Used to write comments inside templates.

Example:

```html
{# This is a Jinja2 comment #}
```

These comments are not displayed in the final HTML output.

---

## 2. Flowchart Using Mermaid

```mermaid
flowchart TD
    A["User Request"] --> B["Flask Application"]
    B --> C["Python View Function"]
    C --> D["Prepare Python Data"]
    D --> E["render_template()"]
    E --> F["Jinja2 Template Engine"]
    F --> G["Replace Variables and Process Logic"]
    G --> H["Generate Final HTML"]
    H --> I["Send HTML to Browser"]
```

### Flow Explanation

1. The user sends a request.
2. Flask executes the corresponding Python function.
3. Python prepares the required data.
4. `render_template()` passes the data to the HTML template.
5. Jinja2 processes variables, conditions, and loops.
6. Jinja2 generates the final HTML.
7. Flask sends the generated HTML to the browser.

---

## 3. Definition of Jinja2

**Jinja2 is a Python-based template engine used by Flask to dynamically generate HTML pages by inserting Python variables and processing programming logic such as conditions and loops inside HTML templates.**

---

## 4. Practical Example of Jinja2

Let's create a Flask application that displays a username and marks dynamically.

### Project Structure

```text
FlaskProject/
│
├── app.py
│
└── templates/
    └── index.html
```

### Step 1: Create app.py

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():

    username = "Satwik"
    marks = 85

    return render_template(
        'index.html',
        username=username,
        marks=marks
    )

if __name__ == '__main__':
    app.run(debug=True)
```

### Step 2: Create index.html

Inside the templates folder:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Jinja2 Example</title>
</head>
<body>

    <h1>Welcome {{ username }}</h1>

    <h2>Your Marks: {{ marks }}</h2>

    {% if marks >= 40 %}
        <h3>Result: Pass</h3>
    {% else %}
        <h3>Result: Fail</h3>
    {% endif %}

</body>
</html>
```

### Step 3: Run the Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000/
```

### Expected Output

```text
Welcome Satwik

Your Marks: 85

Result: Pass
```

### Understanding the Code

| Code | Explanation |
|---|---|
| `render_template()` | Loads and renders an HTML template. |
| `username=username` | Passes the Python username variable to HTML. |
| `{{ username }}` | Displays the value of the username variable. |
| `{% if marks >= 40 %}` | Checks whether marks are at least 40. |
| `{% else %}` | Executes when the condition is false. |
| `{% endif %}` | Ends the if condition. |

---

# 2. What is WSGI?

## 1. In-depth Explanation

WSGI stands for **Web Server Gateway Interface**.

WSGI is a standard interface that allows Python web applications and web servers to communicate with each other.

In simple words, WSGI acts as a communication bridge between a web server and a Python web application such as Flask.

### Why do we need WSGI?

Consider a situation where a user wants to access a Flask application through a browser.

The browser sends an HTTP request.

However, the web server needs a standard way to communicate with the Python application and obtain its response.

WSGI provides this standard communication mechanism.

Without an interface such as WSGI, web servers and Python web frameworks would need their own custom communication mechanisms.

### How does WSGI work?

Let's understand the complete process:

1. A user opens a website through a browser.
2. The browser sends an HTTP request.
3. The web server receives the request.
4. The WSGI server passes the request information to the Flask application.
5. Flask processes the request using Python code.
6. Flask generates an HTTP response.
7. The WSGI server sends the response back through the web server to the browser.

### Important Components of WSGI

**1. Web Server**

A web server receives HTTP requests from clients and handles communication with the outside world.

Examples:
- Nginx
- Apache

**2. WSGI Server**

A WSGI server acts as the intermediary between the web server and the Python application.

Examples:
- Gunicorn
- uWSGI
- Waitress

**3. Python Web Application**

This is the actual application developed using Flask or another WSGI-compatible framework.

Example:

```python
app = Flask(__name__)
```

In Flask, the `app` object is a WSGI application.

### Important Point

Flask is a WSGI application, but Flask's built-in development server is not intended for production deployment.

For production, we generally use a production WSGI server such as Gunicorn or Waitress.

---

## 2. Flowchart Using Mermaid

```mermaid
flowchart TD
    A["Client / Browser"] --> B["HTTP Request"]
    B --> C["Web Server (Nginx / Apache)"]
    C --> D["WSGI Server (Gunicorn / Waitress)"]
    D --> E["Flask Application"]
    E --> F["Execute Python Logic"]
    F --> G["Generate HTTP Response"]
    G --> D
    D --> C
    C --> H["Client / Browser"]
```

### Flow Explanation

1. The browser sends an HTTP request.
2. The web server receives the request.
3. The web server forwards the request to the WSGI server.
4. The WSGI server communicates with the Flask application.
5. Flask executes the required Python code.
6. Flask generates a response.
7. The response travels back through the WSGI server and web server.
8. The browser receives the response.

---

## 3. Definition of WSGI

**WSGI (Web Server Gateway Interface) is a Python standard interface that defines how web servers communicate with Python web applications and frameworks such as Flask, allowing them to receive HTTP requests and return HTTP responses.**

---

## 4. Practical Example of WSGI

Let's understand how Flask works as a WSGI application.

### Step 1: Create a Flask Application

Create a file named `app.py`.

```python
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Flask WSGI Application!"

if __name__ == '__main__':
    app.run()
```

### Step 2: Understand the WSGI Application Object

```python
app = Flask(__name__)
```

Here:

- `Flask(__name__)` creates the Flask application.
- `app` represents the WSGI application callable.
- A compatible WSGI server can use this object to communicate with the application.

### Step 3: Install Gunicorn (Linux / macOS)

```bash
pip install gunicorn
```

### Step 4: Run Flask Using Gunicorn

```bash
gunicorn app:app
```

Understanding this command:

- First `app`: Name of the Python file (`app.py`).
- Second `app`: Name of the Flask application object inside that file.

Gunicorn acts as the WSGI server and communicates with the Flask application.

**Note:** Gunicorn is commonly used on Linux-based production environments. For Windows, Waitress is a suitable alternative.

Install Waitress:

```bash
pip install waitress
```

Run the application:

```bash
waitress-serve --host=127.0.0.1 --port=5000 app:app
```

Now Waitress serves the Flask application through the WSGI interface.

---

# 3. Difference Between Jinja2 and WSGI

| Jinja2 | WSGI |
|---|---|
| Jinja2 is a template engine. | WSGI is a communication standard. |
| Used to generate dynamic HTML pages. | Used to connect Python applications with web servers. |
| Works with HTML templates. | Works with HTTP requests and responses. |
| Supports variables, loops, and conditions. | Defines the interface between servers and applications. |
| Example: `{{ username }}` | Example: Gunicorn communicating with Flask. |

---

# 4. How Jinja2 and WSGI Work Together in Flask

Both technologies serve different purposes in a Flask application.

- WSGI handles communication between the web server and Flask.
- Flask handles application logic and requests.
- Jinja2 generates dynamic HTML pages.
- The final HTML response is returned to the browser.

### Complete Architecture

```mermaid
flowchart TD
    A["User / Browser"] --> B["HTTP Request"]
    B --> C["Web Server"]
    C --> D["WSGI Server"]
    D --> E["Flask Application"]
    E --> F["Python View Function"]
    F --> G["render_template()"]
    G --> H["Jinja2 Template Engine"]
    H --> I["Generate Dynamic HTML"]
    I --> J["Flask HTTP Response"]
    J --> D
    D --> C
    C --> K["Browser Displays HTML"]
```

---

# 5. Key Takeaways

### Jinja2

1. Jinja2 is a Python template engine.
2. It is integrated with Flask.
3. It is used to generate dynamic HTML pages.
4. `{{ }}` is used to display variables and expressions.
5. `{% %}` is used for statements such as loops and conditions.
6. `{# #}` is used for comments.
7. `render_template()` is used to render Jinja2 templates.

### WSGI

1. WSGI stands for Web Server Gateway Interface.
2. It is a standard interface for Python web applications.
3. It allows web servers to communicate with Python applications.
4. Flask is a WSGI-compatible web framework.
5. Gunicorn, uWSGI, and Waitress are examples of WSGI servers.
6. Production Flask applications commonly use a production WSGI server.

---

# 6. Interview Questions

**Q1. What is Jinja2?**

Jinja2 is a Python-based template engine used by Flask to dynamically generate HTML pages using Python variables, conditions, and loops.

**Q2. What is the purpose of render_template()?**

`render_template()` is a Flask function used to load and render HTML files stored in the templates directory.

**Q3. What is WSGI?**

WSGI stands for Web Server Gateway Interface. It is a standard interface that allows Python web servers and applications to communicate.

**Q4. Is Flask a WSGI application?**

Yes. Flask is a WSGI-compatible web framework. Its application object can be served by WSGI servers such as Gunicorn and Waitress.

**Q5. What is Gunicorn?**

Gunicorn is a production-grade WSGI HTTP server commonly used to run Python web applications.

**Q6. What is the difference between Flask and Gunicorn?**

Flask is a Python web framework used to develop applications, whereas Gunicorn is a WSGI server used to serve Flask applications in production.

**Q7. What is the difference between Jinja2 and HTML?**

HTML defines the structure of a web page, whereas Jinja2 extends HTML templates with dynamic variables, conditions, loops, and other template features.

---

# 7. Final Definitions

**Jinja2:** Jinja2 is a Python-based template engine used to dynamically generate HTML pages by inserting Python variables and processing conditions and loops inside HTML templates.

**WSGI:** WSGI (Web Server Gateway Interface) is a standard interface that defines how web servers communicate with Python web applications such as Flask, enabling them to process HTTP requests and return HTTP responses.

----------------------------------------------------------------------------------

# What is jsonify() in Flask?

## 1. In-depth Explanation

`jsonify()` is a built-in helper function provided by Flask that converts Python data into a JSON (JavaScript Object Notation) HTTP response.

In simple words, `jsonify()` helps Flask send Python data to another application in JSON format.

### First, what is JSON?

JSON stands for **JavaScript Object Notation**.

It is a lightweight data-interchange format used to exchange information between different applications.

JSON represents data using key-value pairs.

Example:

```json
{
    "name": "Satwik",
    "age": 21,
    "department": "CSE"
}
```

Here:
- `name`, `age`, and `department` are keys.
- `Satwik`, `21`, and `CSE` are their corresponding values.

### Why do we need jsonify()?

Consider a scenario where we have developed a Machine Learning model using Python.

The model predicts whether an email is spam or not spam.

Now, we want to send the prediction result to a frontend application such as:
- HTML and JavaScript
- React
- Angular
- Streamlit
- Mobile applications

Different applications need a standard format to exchange data.

JSON is commonly used for this purpose.

This is where Flask's `jsonify()` function becomes useful.

It converts Python data into a JSON response that can be understood by different applications.

### How does jsonify() work?

1. A client sends an HTTP request to Flask.
2. Flask executes the corresponding Python function.
3. Python generates the required data.
4. `jsonify()` converts the Python data into a JSON response.
5. Flask sends the response to the client.
6. The client receives and processes the JSON data.

### Python Data Types Supported by JSON

| Python Data Type | JSON Data Type |
|---|---|
| Dictionary | Object |
| List | Array |
| String | String |
| Integer | Number |
| Float | Number |
| Boolean | Boolean |
| None | null |

Note: JSON does not support every Python data type directly. For example, custom objects and datetime objects need appropriate serialization.

---

## 2. Flowchart Using Mermaid

```mermaid
flowchart TD
    A["Client / Frontend"] --> B["Send HTTP Request"]
    B --> C["Flask Application"]
    C --> D["Execute Python Function"]
    D --> E["Generate Python Data"]
    E --> F["jsonify()"]
    F --> G["Convert Python Data into JSON"]
    G --> H["Create HTTP Response"]
    H --> I["Send Response to Client"]
    I --> J["Client Processes JSON Data"]
```

### Flow Explanation

1. The client sends a request to the Flask API.
2. Flask receives the request.
3. The corresponding Python function executes.
4. Python generates data in the form of a dictionary or list.
5. `jsonify()` converts that data into JSON.
6. Flask creates an HTTP response with the appropriate JSON content type.
7. The response is sent to the client.
8. The frontend processes the JSON data.

---

## 3. Definition of jsonify()

**`jsonify()` is a Flask helper function used to serialize Python data structures such as dictionaries and lists into JSON-formatted HTTP responses, allowing different applications to exchange data through REST APIs.**

---

## 4. Practical Examples

### Example 1: Basic Usage of jsonify()

Create a file named `app.py`.

```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():

    student = {
        "name": "Satwik",
        "age": 21,
        "department": "CSE"
    }

    return jsonify(student)


if __name__ == '__main__':
    app.run(debug=True)
```

### Execute the Application

```bash
python app.py
```

Open the following URL:

```text
http://127.0.0.1:5000/
```

### Expected Output

```json
{
    "age": 21,
    "department": "CSE",
    "name": "Satwik"
}
```

### Understanding the Code

| Code | Explanation |
|---|---|
| `from flask import jsonify` | Imports the jsonify function. |
| `student = {}` | Creates a Python dictionary. |
| `jsonify(student)` | Converts the dictionary into a JSON HTTP response. |
| `return` | Sends the response to the client. |

---

### Example 2: Returning Multiple Records Using jsonify()

We can also return a list of dictionaries.

```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/students')
def students():

    data = [
        {
            "id": 1,
            "name": "Satwik",
            "department": "CSE"
        },
        {
            "id": 2,
            "name": "Rahul",
            "department": "ECE"
        },
        {
            "id": 3,
            "name": "Kiran",
            "department": "IT"
        }
    ]

    return jsonify(data)


if __name__ == '__main__':
    app.run(debug=True)
```

### Expected Output

```json
[
    {
        "department": "CSE",
        "id": 1,
        "name": "Satwik"
    },
    {
        "department": "ECE",
        "id": 2,
        "name": "Rahul"
    },
    {
        "department": "IT",
        "id": 3,
        "name": "Kiran"
    }
]
```

---

### Example 3: Using jsonify() in a Machine Learning Project

Suppose we have developed a Machine Learning model that predicts whether an email is spam or not.

We want Flask to return the prediction in JSON format.

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():

    data = request.get_json()

    email = data['email']

    # Sample prediction logic
    if "offer" in email.lower():
        prediction = "Spam"
    else:
        prediction = "Not Spam"

    result = {
        "email": email,
        "prediction": prediction
    }

    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True)
```

### Send Request Using Postman

**URL:**

```text
http://127.0.0.1:5000/predict
```

**Method:**

```text
POST
```

**Body → Raw → JSON:**

```json
{
    "email": "Congratulations! You won an offer"
}
```

### Expected Response

```json
{
    "email": "Congratulations! You won an offer",
    "prediction": "Spam"
}
```

Note: This example uses simple keyword-based logic to demonstrate JSON communication. In a real ML application, we would pass the preprocessed input to our trained model and return its actual prediction.

---

## 5. Difference Between jsonify() and json.dumps()

Both are used to convert Python data into JSON, but they serve different purposes.

| jsonify() | json.dumps() |
|---|---|
| Provided by Flask. | Provided by Python's built-in json module. |
| Creates a Flask HTTP response. | Creates a JSON-formatted string. |
| Automatically sets the JSON response content type. | Does not create an HTTP response. |
| Commonly used in Flask API endpoints. | Used for general JSON serialization. |

### Example Using json.dumps()

```python
import json

student = {
    "name": "Satwik",
    "age": 21
}

result = json.dumps(student)

print(result)
```

Output:

```json
{"name": "Satwik", "age": 21}
```

### Example Using jsonify()

```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():

    student = {
        "name": "Satwik",
        "age": 21
    }

    return jsonify(student)
```

Here, Flask returns an HTTP response containing JSON data.

**Important:** `jsonify()` is generally preferred when returning JSON from Flask API endpoints.

---

## 6. Key Takeaways

1. JSON stands for JavaScript Object Notation.
2. JSON is used for exchanging data between different applications.
3. `jsonify()` is a Flask helper function.
4. It converts Python dictionaries and lists into JSON HTTP responses.
5. It automatically sets the response Content-Type to `application/json`.
6. It is commonly used while developing REST APIs.
7. It is useful for connecting Flask backend applications with frontend technologies.
8. In Machine Learning projects, it is used to return model predictions to clients in JSON format.

---

## 7. Interview Questions

**Q1. What is jsonify() in Flask?**

Answer: `jsonify()` is a Flask helper function used to convert Python data structures into JSON-formatted HTTP responses.

**Q2. Why do we use jsonify()?**

Answer: We use `jsonify()` to send Python data to frontend applications and other clients in a standard JSON format.

**Q3. What is JSON?**

Answer: JSON stands for JavaScript Object Notation. It is a lightweight data-interchange format used to exchange information between applications.

**Q4. What is the difference between jsonify() and json.dumps()?**

Answer: `jsonify()` creates a Flask HTTP response containing JSON data, whereas `json.dumps()` converts Python data into a JSON-formatted string.

**Q5. Can jsonify() return a Python dictionary?**

Answer: Yes. We can pass a Python dictionary to `jsonify()`, and Flask converts it into a JSON HTTP response.

**Q6. Where is jsonify() used in Machine Learning projects?**

Answer: It is used in Flask-based ML APIs to return predictions and other model-related information to frontend applications in JSON format.

---

## 8. Final Definition

**jsonify()** is a built-in Flask helper function that converts Python data structures such as dictionaries and lists into JSON-formatted HTTP responses. It is commonly used in REST API development to exchange data between backend and frontend applications.

--------------------------------------------------------------------