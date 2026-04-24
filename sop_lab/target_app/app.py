from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/secret")
def api_secret():
    # Intentionally no CORS header: cross-origin JS cannot read this response.
    return jsonify(
        {
            "account_owner": "alice",
            "balance": 4200,
            "note": "Sensitive account data from target origin only",
        }
    )


@app.get("/api/public")
def api_public():
    response = jsonify({"message": "Public data intentionally exposed with CORS"})
    # Deliberately open CORS so learners can compare with /api/secret.
    response.headers["Access-Control-Allow-Origin"] = "*"
    return response


@app.get("/profile")
def profile():
    user = request.args.get("user", "alice")
    return render_template("profile.html", user=user)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5003, debug=True)
