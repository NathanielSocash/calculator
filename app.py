import math
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

SAFE_NAMES = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
SAFE_NAMES["abs"] = abs
SAFE_NAMES["round"] = round

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    expression = data.get("expression", "")
    try:
        result = eval(expression, {"__builtins__": {}}, SAFE_NAMES)
        if isinstance(result, float):
            result = round(result, 10)
        return jsonify({"result": result})
    except ZeroDivisionError:
        return jsonify({"result": "Error: Div by 0"})
    except Exception:
        return jsonify({"result": "Error"})

if __name__ == "__main__":
    app.run(debug=True)
