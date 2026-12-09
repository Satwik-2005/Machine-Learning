# Jinja 2 Template

'''
    {{ }} first way to use jinja2 template...
          these are the expressions to print values in html
    
    {% ... %} second way to use jinja2 template...
              looping and conditions

    (# ... #) third way to use jinja2 template...
              these are the comments
'''




from flask import Flask , render_template , request , redirect , url_for
'''
    It creates an instance for flask class , 
    which will be your WSGI (Web Server Gateway Interface)
    Application.
'''

# Entry point of my WSGI application
app = Flask(__name__)

# just writing a decorator used to open a function

@app.route("/")
def welcome():
    return "<html> <h1> Welcome to the flask..... </h1> </html>"

@app.route("/index" , methods = ['GET'])
def index():
    # used to retrieve the information inside the html file
    # it should be created inside the templates folder
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('about.html')

# @app.route("/submit" , methods = ['GET' , 'POST'])
# def submit():
#     if request.method == 'POST':
#         name = request.form['name']
#         return f'Hello {name}!!!!'
#     return render_template('form.html')



## Variable Rules

@app.route("/success/<int:score>")
def success(score):
    res = ""
    if score >= 50:
        res = "PASSED"
    else:
        res = "FAILED"
    
    return render_template('result.html' , results = score)


@app.route("/successres/<int:score>")
def successres(score):
    res = ""
    if score >= 50: 
        res = "PASSED"
    else:
        res = "FAILED"
    
    expression = {'score' : score , 'result' : res}
    return render_template('result1.html' , results = expression)


@app.route("/ifPass/<int:score>")
def ifPass(score):
    return render_template('result.html' , results = score)

@app.route("/ifFail/<int:score>")
def ifFail(score):
    return render_template('result.html' , results = score)


@app.route('/submit' , methods = ['GET' , 'POST'])
def submit():
    total_score = 0
    if(request.method == 'POST'):
        science = float(request.form['science'])
        maths = float(request.form['maths'])
        c = float(request.form['c'])
        datascience = float(request.form['datascience'])

        total_score = (science + maths + c + datascience) / 4
    else:
        return render_template('getResult.html')

    return redirect(url_for('successres' , score = total_score ))


if __name__ == '__main__':
    app.run(debug=True) # used to update the content of the sever every time when we update the values