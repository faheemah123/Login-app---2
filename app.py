from flask import Flask, render_template,request,redirect

app = Flask(__name__)

users = {}

@app.route("/")
def home():
    return redirect("/login")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password:
            return redirect(f"/welcome?user={username}")
        else:
            return render_template("login.html",error="Invalid username or password")
    return render_template("login.html")

@app.route("/register",method=["GET","POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users:
          return render_template("register.html",error="User already exists")
        users[username] = password
        return redirect("/login")
    return render_template("register.html")
        



@app.route("/welcome")
def welcome():
    username = request.args.get("user","User")
    return render_template("welcome.html",username=username)

if __name__ == "__main__":
   app.run(debug=True)


from flask import Flask, render_template,request,redirect
from database import get_connection

app = Flask(__name__)

@app.route("/")
def home():
    return redirect("/login")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT * FROM users WHERE email=%s AND password=%s", (email,password))
        user = cur.fetchone

        if user:
            return render_template("welcome,html",name=user[1])



