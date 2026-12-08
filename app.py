from flask import Flask, jsonify,request
from flask_cors import CORS

caller = Flask(__name__)

CORS(caller)

@caller.route('/user', methods=['GET', 'POST'])
def hello():
    return "Hello, World!"

@caller.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "User and password are required."}), 400


    print(f"Received login request with username: {username}")
    print(f"Received login request with username: {username} and password: {password}")



    return jsonify({"message": "Login successful!"})

@caller.route('/user/1')
def hellouser1():
    return jsonify({"names": "Tomiwa!", "age": 30, "email": "tomiwa@example.com"})


@caller.route('/user/2')
def hellouser2():
    return jsonify({"names": "saunt!", "age": 33, "email": "saunt@example.com"})

@caller.route('/user/3')
def hellouser3():
    return jsonify({"names": "gat!", "age": 54, "email": "gat@example.com"})



if __name__ == '__main__':
    caller.run(debug=True)