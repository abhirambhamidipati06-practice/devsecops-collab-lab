from flask import Flask, jsonify

app = Flask(_name_)


@app.route("/")
def home():
    return "<h1>DevSecOps Collaboration Lab</h1><p>Sample service for the incident response exercise.</p>"


@app.route("/health")
def health():
    return jsonify(status="ok")


if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000)
