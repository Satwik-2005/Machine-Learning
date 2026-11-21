**FLASK**

1.  It is a end to end web design framework used to develop End to End Web Applications.

2.  So flask uses 2 techniques to develop web applications:\
     a. It uses Jinja2 template engine to render HTML pages.\
     b. It uses Werkzeug as a WSGI utility library.

3.  WSGI (Web Server Gateway Interface) protocol is used to communicate with the response
    and request between the web server and the web application.

4.  With the help of 2 tools\
     a. Jinja2 template engine\
     b. Werkzeug WSGI utility library

    we can create dynamic web applications.

5.  Flask Syntax:\
     from flask import Flask\

    app = Flask(_**name**_)\

    ----- These lines are for ececution\
     ----- These lines are for ececution\
     ----- These lines are for ececution\

    if _**name**_ == '_**main**_':\
     app.run()


6. *__Basic Flow of flask application is as follows:__*

              Browser

                ↓ HTTP Request

          Flask Application

                ↓

            @app.route()

                ↓

          Python Function

                ↓

          Response / HTML

                ↓

             Browser

__@app.route() command__

1. Here there is a line of code starts with <span style="color:#00F0FF">**@app.route("_URL_")**</span> which is a decorator.
   It is used to bind a url dynamically.

2. Browser Executes the function code when the url is given as shown **debug = True**

3. It is used to automatically update the following page and also can be used to display the following webpage content.

4. This was the syntax for the following usecase: <span style="color:#00F0FF">**app.run(debug=True)**</span>

5. It is used to display the error messages in the webpage.

### To get the reference of the above topics refer App.py file in the folder provided.

**Render Template**

1. It is used to integrate the HTML pages with the python code.

2. We can write the html code inside the function but it can't be readable so we use render template function to integrate the HTML pages
   with the python code.

3. **Render Template** is responsible to redirect to the particular HTML page when the url is given in the browser.

4. Syntax:\
    <span style="color:#00F0FF"> return **render_template("HTML page name")** </span>

5. Import statement is as follows:\
    **from flask import render_template**

6. So to create a **HTML Page** we should create a folder named **templates** in the same directory where the python file exists.

7. Create a HTML page inside the **templates** and then we can use the render_template function to redirect to that particular
   HTML page when the url is given in the browser.

**To get the reference of the above topics refer main.py file in the folder provided.**

**HTTP Methods (GET and POST)**

1. Verbs include get, post, put, delete are used inside the route function to perform operations on the data.

2. Default method is **GET** which is used to fetch the data from the server.

3. It works as follows:\
    a. When the url is given in the browser it fetches the data from the server and displays it in the browser.\
    b. It retrieves information automatically if any method is not specifies in the route function.

4. **POST** method is used to send the data to the server.

5. It works as follows:\
    a. When the URL is given in the browser it sends the data to the server and displays the response in the browser.\
    b. Used to send the data and store it in the database or server or perform any operation on the data.

6. Syntax to use the HTTP methods:\
    <span style="color:#00F0FF">**@app.route("URL", methods = ['GET', 'POST'])**</span>

7. In the Flask framework, the **request** object is used to **access and process incoming HTTP requests** data sent by a client to your server.

#### To get the reference of the above topics refer getPost.py file in the folder provided.


__Jinja 2 Template__

1. It is used to build URL dynamically

2. It allows you to embed variables and expressions directly into your HTML templates,
   making it easy to generate dynamic content.

### To get the reference of the above topics refer Jinja2Template.py file in the folder provided.

#### To undertand the URL building dynamically refer to the following code snippet:
            **__api.py__**