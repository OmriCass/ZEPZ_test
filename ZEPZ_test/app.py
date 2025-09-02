from flask import Flask, request
import string
import random

app = Flask(__name__)

@app.route("/short/<longLink>", methods=["POST", "GET"])
def short(longLink : str ):
    shortLink = "".join(random.choice(string.ascii_letters) for i in range(5))
    
    return "http://localhost:5000/" + shortLink

if __name__ == ("__main__"):
    app.run()