from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/search", methods=["POST"])
def search():

    data = request.json["data"]
    search_term = request.json["search_term"].lower()

    results = []

    for item in data:

        if search_term in item["category"].lower():
            results.append(item)

    return jsonify({
        "results": results,
        "count": len(results)
    })


if __name__ == "__main__":
    app.run(port=5001)