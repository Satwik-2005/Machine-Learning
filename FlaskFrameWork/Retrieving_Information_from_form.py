from flask import Flask , render_template , request
'''
    It creates an instance for flask class , 
    which will be your WSGI (Web Server Gateway Interface)
    Application.
'''

# Entry point of my WSGI application
app = Flask(__name__)

# just writing a decorator used tyo open a function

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

@app.route("/form" , methods = ['GET' , 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        return f'Hello {name}!!!!'
    return render_template('form.html')

if __name__ == '__main__':
    app.run(debug=True) # used to update the content of the sever every time when we update the values