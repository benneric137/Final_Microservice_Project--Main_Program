from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/validate", methods=["POST"])
def validate():

    data = request.json

    errors = []

    required_fields = [
        "exercise",
        "category",
        "duration",
        "calories"
    ]

    for field in required_fields:

        if field not in data or str(data[field]).strip() == "":
            errors.append(f"{field} is required")

    try:
        int(data["duration"])
    except:
        errors.append("duration must be numeric")

    try:
        int(data["calories"])
    except:
        errors.append("calories must be numeric")

    if errors:
        return jsonify({
            "status": "invalid",
            "errors": errors
        })

    return jsonify({
        "status": "valid"
    })


if __name__ == "__main__":
    app.run(port=5003)