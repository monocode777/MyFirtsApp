from flask import Flask

app = Flask(__name__)


@app.route("/Español")
def saludo_españo():
    return"aja y tu que?"



@app.route("/ingles")
def saludo_españ():
    return"bro"


    
@app.route("/frances")
def saludo_espa():
    return"bon yo"



@app.route("/portugues")
def saludo_esp():
    return"bon dia"
if __name__ == "__main__":
    app.run(debug=True,host='0.0.0.0',port=53)

