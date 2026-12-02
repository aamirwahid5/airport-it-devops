from flask import Flask, render_template
import platform
import datetime

app = Flask(__name__)

@app.route("/")
def dashboard():
    return render_template(
        "index.html",
        version="1.0.0",
        hostname=platform.node(),
        deployment_time=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

@app.route("/health")
def health():
    return {
        "status": "UP",
        "service": "Airport IT Service Monitor"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)