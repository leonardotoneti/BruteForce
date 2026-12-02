# App de login propositalmente vulneravel (estilo pagina "Brute Force" do DVWA).
# Sem rate-limiting, sem lockout, sem CAPTCHA, sem MFA.
from flask import Flask, request
app = Flask(__name__)

# Credencial valida (padrao do DVWA: admin/password)
VALID = {"admin": "password"}

LOGIN_FAIL = "Username and/or password incorrect."
LOGIN_OK   = "Welcome to the password protected area admin"

@app.route("/login", methods=["GET", "POST"])
def login():
    u = request.values.get("username", "")
    p = request.values.get("password", "")
    if u in VALID and VALID[u] == p:
        return LOGIN_OK
    return LOGIN_FAIL

@app.route("/")
def index():
    return '<form action="/login" method="POST">user/pass</form>'

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
