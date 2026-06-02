from flask import Flask
app=Flask(__name__)
users=[]
@app.route("/")
def home():
    return "hello"

@app.route("/users", methods=["GET"])
def get_users():
    return (users)
if __name__=="__main__":
    app.run(debug=True)