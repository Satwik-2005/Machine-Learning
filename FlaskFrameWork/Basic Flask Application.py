from flask import Flask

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
    return "Welcome to the best Flask app! . This will be Amazing..."

@app.route("/index")
def index():
    return "This is the index page"

if __name__ == '__main__':
    app.run(debug=True) # used to update the content of the sever every time when we update the values