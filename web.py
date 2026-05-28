from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🔥 MASTER IMBAR SERVER 🔥</h1>
    <p>Website berjalan dari Termux 😎</p>
    <p>Python + Flask + Android</p>
    """

@app.route("/about")
def about():
    return """
    <h1>Tentang</h1>
    <p>Ini website pertamaku dari HP 🚀</p>
    """

app.run(host="0.0.0.0", port=5000)
