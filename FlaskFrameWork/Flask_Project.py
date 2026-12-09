### put and delete --> HTTP verbs
### working with API's --> JSON

from flask import Flask , jsonify , request

app = Flask(__name__)

## Initial Data to my todo list
items = [
    {'Id' : 1 , 'name' : 'Item1' , 'description' : 'This is item 1'},
    {'Id' : 2 , 'name' : 'Item2' , 'description' : 'This is item 2'}
]

#Creating Home Page
@app.route('/')
def home():
    return "Welcome to my simple TODO list app"



# Getting or Retrieving the information of the TODO list
@ app.route('/items' , methods = ['GET'])
def get_items():
    return jsonify(items)



# get : Retrieve a specific item with the help of ID
@app.route('/items/<int:item_id>' , methods = ['GET'])
def get_item(item_id):
    item = next((item for item in items if item["Id"] == item_id) , None)
    if item is None:
        return jsonify({'Error' : 'Item not found'})
    
    return jsonify(item)



# POST : create a new item in TODO List
@app.route('/items' , methods = ['POST'])
def create_item():
    if not request.json or 'name' not in request.json:
        return jsonify({'Error' : 'Item not found'})
    
    new_item = {
        "Id" : items[-1]["Id"] + 1 if items else 1 ,
        "name" : request.json['name'] , 
        "description" : request.json["description"]
    }

    items.append(new_item)
    return jsonify(new_item)



# PUT : update an existing item in the TODO list
@app.route('/items/<int:item_id>' , methods = ['PUT'])
def update_item(item_id):
    item = next((item for item in items if item["Id"] == item_id) , None)
    if item is None:
        return jsonify({'Error' : 'Item not found'})
    
    item["name"] = request.json.get("name" , item["name"])
    item["description"] = request.json.get("description" , item["description"])
    return jsonify(item)



# DELETE : delete an item from the TODO list
@app.route('/items/<int:item_id>' , methods = ['DELETE'])
def delete_item(item_id):
    global items
    items = [item for item in items if item["Id"] != item_id]
    return jsonify({"Result" : "Item deleted successfully"})



if(__name__ == '__main__'):
    app.run(debug = True)