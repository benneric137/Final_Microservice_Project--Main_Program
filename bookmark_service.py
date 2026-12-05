from flask import Flask, request, jsonify

app = Flask(__name__)

bookmarks = []

@app.route("/bookmark", methods=["POST"])
def bookmark():

    exercise = request.json["exercise"]

    bookmarks.append(exercise)

    return jsonify({
        "status": "saved",
        "bookmark_count": len(bookmarks)
    })


@app.route("/bookmarks", methods=["GET"])
def get_bookmarks():

    return jsonify({
        "bookmarks": bookmarks
    })


if __name__ == "__main__":
    app.run(port=5004)