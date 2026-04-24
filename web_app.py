# web_app.py
"""代码测试 Web 界面"""
import logging
from pathlib import Path

from flask import Flask, render_template, request

logging.getLogger("werkzeug").setLevel(logging.ERROR)

# 显式指定模板路径，避免加载错误的模板
TEMPLATE_DIR = Path(__file__).resolve().parent / "templates"
app = Flask(__name__, template_folder=str(TEMPLATE_DIR))


@app.route("/")
def index():
    return render_template("index.html")


@app.after_request
def add_no_cache(response):
    path = getattr(request, "path", "")
    if path == "/":
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)
