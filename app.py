from flask import Flask, render_template, request, redirect, url_for, jsonify
import json
with open("data.json", "r") as file:
    users = json.load(file)
POSTrequests = []
app = Flask(__name__)
logging_user = None
@app.route('/')
def index():
    return render_template("index.html")
@app.route('/urlreader/')
def urlreader():
    return render_template("urlreader.html")
@app.route('/urlreader/<path:url>/')
def urlreadertyped(url):
    return render_template("urlreaded.html", url=url)
@app.route("/signintest/")
def signintest():
    return render_template("signintest.html")
@app.route('/commingsoon/')
def commingsoon():
    return render_template("cmgsoon.html")
@app.route("/signintest/profile/")
def profile():
    global logging_user
    return render_template("profile.html", logging_user=logging_user)
@app.route("/signintest/signup/", methods=["POST", "GET"])
def signup():
    global logging_user
    errtxt = ""
    color = "green"
    with open("data.json", "r") as file:
        users = json.load(file)
    if request.method == "POST":
        typed_user = request.form.get("username")
        typed_password = request.form.get("password")
        new_user = {"username": typed_user,"password": typed_password}
        for user in users:
            if user["username"] == typed_user:
                errtxt = "This account already exists"
                color = "red"
                return render_template("signup.html", errtxt=errtxt, color=color)
        logging_user = new_user
        users.append(new_user)
        with open("data.json", "w") as file:
            json.dump(users, file, indent=4)
        return redirect(url_for("profile"))
    return render_template("signup.html", errtxt=errtxt, color=color)
@app.route("/signintest/login/", methods = ["POST", "GET"])
def login():
    global logging_user
    logcolor = ""
    errtxtlog = ""
    with open("data.json", "r") as file:
        users = json.load(file)
    if request.method == "POST":
        loggedin_user = request.form.get("username")
        loggedin_password = request.form.get("password")
        logging_user = {"username": loggedin_user, "password": loggedin_password}
        for user in users:
              if user['username'] == loggedin_user and user['password'] == loggedin_password:
                  errtxtlog = "Arent you supposed to log in?"
                  logcolor = "green"
                  return redirect(url_for("profile"))
        else:
            logging_user.clear()
            errtxtlog = "Incorrect username or password"
            logcolor = "red"
    return render_template("login.html", errtxtlog=errtxtlog, logcolor=logcolor)
@app.route("/api/", methods = ['GET', 'POST'])
def api_route():
    global POSTrequests
    api = {
        "Message": "This is a API page and you can use it for testing requests like GET or POST or others",
        "Requests": POSTrequests
        }
    if request.method == "POST":
        data = request.get_json(force=True)
        POSTrequests.append(data)
        return f"""
        =assercoder2015.pythonanywhere.com/api/=
        You sent us: {data} and its added to our api page
        =Thnx for using our site and knowing it=
        """
    return jsonify(api)
if __name__ == "__main__":
    app.run(debug=True, port=8080)
