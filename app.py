from flask import Flask, request, jsonify

app = Flask(__name__)


@app.post("/search")
def search_entries():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify(success=False, error="Send a JSON object."), 400

    entries = data.get("entries")
    search_term = data.get("search_term")

    if not isinstance(entries, list):
        return jsonify(success=False, error="Entries must be a list."), 400

    if not isinstance(search_term, str):
        return jsonify(success=False, error="Search term must be a string."), 400

    search_term = search_term.lower()

    matches = []

    for entry in entries:
        if not isinstance(entry, dict):
            return jsonify(success=False, error="Each entry must be an object."), 400

        title = entry.get("title", "")
        content = entry.get("content", "")

        if search_term in title.lower() or search_term in content.lower():
            matches.append(entry)

    return jsonify(
        success=True,
        matches=matches
    ), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5005, debug=True)