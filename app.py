from flask import Flask


app = Flask(__name__)


@app.route("/")
def bosh():
    return f'bosh sahifa'

@app.route("/time")
def time():
    return f"hozirgi vaqt 18:00"

@app.route("/day")
def day():
    return f"bugun dushamba"

@app.route("/wea")
def weather():
    return f"bugun havo quyoshli"


@app.route("/temp")
def temprarure():
    return f"Harorat 25°C"





if __name__ == "__main__":
    app.run(debug=True)
