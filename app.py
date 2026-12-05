from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Workout Tracker</title>
</head>
<body>
    <h1>Workout Tracking App</h1>

    <form method="POST">
        Exercise:
        <input type="text" name="exercise"><br><br>

        Category:
        <input type="text" name="category"><br><br>

        Duration:
        <input type="number" name="duration"><br><br>

        Calories:
        <input type="number" name="calories"><br><br>

        <input type="submit" value="Save Workout">
    </form>

    <hr>

    {% if message %}
        <h3>{{ message }}</h3>
    {% endif %}

    {% if recommendations %}
        <h3>Recommendations</h3>
        <ul>
        {% for item in recommendations %}
            <li>{{ item }}</li>
        {% endfor %}
        </ul>
    {% endif %}

    {% if bookmarks %}
        <h3>Bookmarks</h3>
        <ul>
        {% for item in bookmarks %}
            <li>{{ item }}</li>
        {% endfor %}
        </ul>
    {% endif %}
</body>
</html>
"""

workouts = []

@app.route("/", methods=["GET", "POST"])
def home():

    recommendations = None
    bookmarks = None
    message = ""

    if request.method == "POST":

        workout = {
            "exercise": request.form["exercise"],
            "category": request.form["category"],
            "duration": request.form["duration"],
            "calories": request.form["calories"]
        }

        validation_response = requests.post(
            "http://localhost:5003/validate",
            json=workout
        )

        validation_result = validation_response.json()

        if validation_result["status"] == "invalid":
            message = str(validation_result["errors"])

        else:
            workouts.append(workout)

            recommendation_response = requests.post(
                "http://localhost:5002/recommend",
                json={"category": workout["category"]}
            )

            recommendations = recommendation_response.json()["recommendations"]

            bookmark_response = requests.post(
                "http://localhost:5004/bookmark",
                json={"exercise": workout["exercise"]}
            )

            message = "Workout Saved"

    return render_template_string(
        HTML,
        message=message,
        recommendations=recommendations,
        bookmarks=bookmarks
    )


@app.route("/search/<category>")
def search(category):

    response = requests.post(
        "http://localhost:5001/search",
        json={
            "data": workouts,
            "search_term": category
        }
    )

    return response.json()


@app.route("/bookmarks")
def bookmarks():

    response = requests.get(
        "http://localhost:5004/bookmarks"
    )

    return response.json()


if __name__ == "__main__":
    app.run(port=3000, debug=True)