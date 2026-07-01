from flask import Flask, request, make_response, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "super-secret-key-change-this"  # needed for sessions to sign the cookie

@app.route("/")
def index():
    return "<h1>This is the base route</h1>"


# ---------- COOKIES (slide 4-5) ----------
@app.route("/set-cookie")
def set_cookie():
    resp = make_response("Cookie set! Theme = dark")
    resp.set_cookie("theme", "dark", max_age=60*60*24*7)  # 7 days
    return resp

@app.route("/get-cookie")
def get_cookie():
    theme = request.cookies.get("theme", "not set")
    return f"Your theme preference is: {theme}"

# ---------- SESSIONS (slide 6-7, 9) ----------
@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    # server creates the session, stores data server-side
    session["user"] = username
    session["role"] = "student"
    return redirect(url_for("dashboard"))

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login_page"))
    return f"Welcome {session['user']}, role: {session['role']}"

@app.route("/logout")
def logout():
    session.clear()  # kills the session
    return "Logged out"

@app.route("/login-page")
def login_page():
    return '''
        <form method="POST" action="/login">
            <input name="username" placeholder="username">
            <button type="submit">Login</button>
        </form>
    '''

if __name__ == "__main__":
    app.run(debug=True)