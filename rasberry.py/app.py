from flask import Flask,render_template,request,session
from gpiozero import LED
import random 

app = Flask(__name__)
app.secret_key = "Goon"


led = LED(24)
visitas = 0

@app.route('/')
def index():
    global visitas
    visitas = visitas +1
    curiosidade_selecionada= ["eu gosto de goon", " eu tenho 15 anos", " eu adoro pessoas gulosas"]
    
    curiosidade = random.choice(curiosidade_selecionada)

    return render_template("index.html",
                           user=session.get("login"),
                           led_status=led.is_lit,
                           curiosidade=curiosidade )

@app.route('/led/<string:status>')
def led_page(status):

    global led

    if status == "ON":
        led.on()
        return "GOON!"
    if status == "OFF":
        led.off()
        return "GOOFF"
    else:
        return" ERROR", 404


@app.route("/login", methods = ["GET", "POST"])
def login():
    if request.method == "POST":
       login = request.form["name"]
       password = request.form["password"]

       connection=sqlite3.connect("db.sqlite")
       cursor = connection.cursor()

       command = " SELECT * FROM User WHERE login = ? AND password = ?"
       data = (login, password)

       cursor.execute(command, data)
       user = cursor.fetchone()

       connection.close()

       if user:
           session["login"]
           return redirect("/")
       return "Invalid Login!" 

    return render_template("login.html")

app.run(host="0.0.0.0", port=8080, debug=True, use_reloader=False)