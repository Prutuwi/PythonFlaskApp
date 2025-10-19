from flask import Flask, jsonify

app = Flask(__name__, static_folder="public", static_url_path="/public")

# @app.get("/")
# def index():
#     return "Welcome to my REST API!"
#
# if __name__ == "__main__":
#     app.run(host="127.0.0.1", port=3000, debug=True)


cat = {"cat_id":1, "name":"Puss in boots","birthdate":"2000/09/20", "weight":45, "Owner":"sdsjk","image":"/public/cat.jpeg"}

@app.route('/')
def index():
    return 'Index Page'

@app.route('/hello')
def hello():
    return 'Hello, World'

@app.route('/api/v1/cat', methods=['GET'])
def get_cat():
    return jsonify(cat)


if __name__ == "__main__":
     app.run(host="127.0.0.1", port=3000, debug=True)