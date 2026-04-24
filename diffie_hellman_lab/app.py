import secrets

from flask import Flask, render_template, request

app = Flask(__name__)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def safe_int(value: str, default: int) -> int:
    try:
        return int(value)
    except Exception:
        return default


@app.get("/")
def home():
    return render_template("index.html")


@app.route("/exchange", methods=["GET", "POST"])
def exchange():
    p = 23
    g = 5
    a = 6
    b = 15
    error = None
    result = None

    if request.method == "POST":
        p = safe_int(request.form.get("p", "23"), 23)
        g = safe_int(request.form.get("g", "5"), 5)
        a = safe_int(request.form.get("a", "6"), 6)
        b = safe_int(request.form.get("b", "15"), 15)

        if not is_prime(p):
            error = "p must be prime for this lab exercise."
        elif g <= 1 or g >= p:
            error = "g must be in range 2..p-1."
        elif a <= 0 or b <= 0:
            error = "Private values a and b must be positive integers."
        else:
            # Public values exchanged over insecure channel.
            alice_public = pow(g, a, p)
            bob_public = pow(g, b, p)

            # Shared secret computed independently by each side.
            alice_shared = pow(bob_public, a, p)
            bob_shared = pow(alice_public, b, p)

            result = {
                "alice_public": alice_public,
                "bob_public": bob_public,
                "alice_shared": alice_shared,
                "bob_shared": bob_shared,
                "match": alice_shared == bob_shared,
            }

    return render_template("exchange.html", p=p, g=g, a=a, b=b, error=error, result=result)


@app.get("/random-example")
def random_example():
    # Small prime for classroom demonstration only.
    p = 7919
    g = 10
    a = secrets.randbelow(p - 2) + 2
    b = secrets.randbelow(p - 2) + 2
    alice_public = pow(g, a, p)
    bob_public = pow(g, b, p)
    alice_shared = pow(bob_public, a, p)
    bob_shared = pow(alice_public, b, p)
    return render_template(
        "random_example.html",
        p=p,
        g=g,
        a=a,
        b=b,
        alice_public=alice_public,
        bob_public=bob_public,
        alice_shared=alice_shared,
        bob_shared=bob_shared,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5007, debug=True)
