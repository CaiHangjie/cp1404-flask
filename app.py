from flask import Flask
from markupsafe import escape

app = Flask(__name__)


@app.route("/")
def hello_world():
    """Display the home page."""
    return "<h1>Hello World :)</h1>"


@app.route("/greet")
@app.route("/greet/<name>")
def greet(name=""):
    """Greet the visitor by name if one is given."""
    return f"Hello {escape(name)}".rstrip()


def convert_celsius_to_fahrenheit(celsius):
    """Convert a Celsius temperature to Fahrenheit."""
    return celsius * 9 / 5 + 32


@app.route("/f/<celsius>")
def show_fahrenheit(celsius):
    """Display the Celsius temperature and its Fahrenheit equivalent."""
    try:
        degrees = float(celsius)
    except ValueError:
        return "Enter a number, for example /f/100.2", 400

    fahrenheit = convert_celsius_to_fahrenheit(degrees)
    return f"{degrees:g} °C = {fahrenheit:.2f} °F"


if __name__ == "__main__":
    app.run()
