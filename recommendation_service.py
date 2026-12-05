from flask import Flask, request, jsonify

app = Flask(__name__)

recommendations = {
    "Cardio": [
        "Cycling",
        "Swimming",
        "Jump Rope"
    ],
    "Chest": [
        "Push Ups",
        "Incline Bench",
        "Dumbbell Flys"
    ],
    "Legs": [
        "Lunges",
        "Leg Press",
        "Deadlift"
    ]
}

@app.route("/recommend", methods=["POST"])
def recommend():

    category = request.json["category"]

    return jsonify({
        "recommendations":
        recommendations.get(category, ["Walking"])
    })


if __name__ == "__main__":
    app.run(port=5002)