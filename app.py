from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Project Python Flask - Ngo Kien Thanh (DH52201448)</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)