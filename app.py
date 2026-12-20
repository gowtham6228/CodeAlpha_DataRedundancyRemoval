import hashlib, os, re
from flask import Flask, request, jsonify
from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError

app = Flask(__name__)
client = MongoClient(os.environ["MONGO_URI"])
col = client["codealpha"]["records"]
col.create_index("hash", unique=True)  # DB level lo duplicate block

def normalize(t):
    return re.sub(r"\s+", " ", t.strip().lower())

def is_valid(t):
    return len(t) >= 3 and re.search(r"[a-z0-9]", t)

@app.route("/add", methods=["POST"])
def add():
    text = (request.json or {}).get("data", "")
    clean = normalize(text)
    if not is_valid(clean):
        return jsonify(status="rejected", reason="false positive"), 400
    h = hashlib.sha256(clean.encode()).hexdigest()
    if col.find_one({"hash": h}):
        return jsonify(status="rejected", reason="duplicate"), 409
    try:
        col.insert_one({"hash": h, "content": text})
    except DuplicateKeyError:
        return jsonify(status="rejected", reason="duplicate"), 409
    return jsonify(status="added"), 201

@app.route("/records")
def records():
    return jsonify([d["content"] for d in col.find({}, {"_id": 0, "content": 1})])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)