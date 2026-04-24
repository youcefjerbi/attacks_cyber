from flask import Flask, abort, redirect, render_template, request, url_for
from markupsafe import escape

app = Flask(__name__)

# In-memory storage keeps the lab ephemeral and local.
comments = []


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/reflected/vulnerable")
def reflected_vulnerable():
    q = request.args.get("q", "")
    return render_template("reflected_vulnerable.html", query=q)


@app.get("/reflected/safe")
def reflected_safe():
    q = request.args.get("q", "")
    safe_q = escape(q)
    return render_template("reflected_safe.html", query=safe_q)


@app.get("/stored")
def stored():
    return render_template("stored.html", comments=comments)


@app.post("/stored/add")
def stored_add():
    text = request.form.get("comment", "")
    if len(text) > 500:
        abort(400, "Comment too long")
    comments.append(text)
    return redirect(url_for("stored"))


@app.post("/stored/reset")
def stored_reset():
    comments.clear()
    return redirect(url_for("stored"))


@app.get("/stored/safe")
def stored_safe():
    safe_comments = [escape(item) for item in comments]
    return render_template("stored_safe.html", comments=safe_comments)


if __name__ == "__main__":
    # Bind only to localhost to reduce accidental exposure.
    app.run(host="127.0.0.1", port=5000, debug=True)
