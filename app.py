from flask import Flask, request
app = Flask(__name__)
@app.route('/')
def index():
    return "You are calling me from " + request.remote_addr
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)
