from flask import Blueprint, jsonify, request
from db import get_db

items_bp = Blueprint("items", __name__)


@items_bp.route("/api/items", methods=["GET"])
def get_items():
    db = get_db()
    rows = db.execute("SELECT id, name FROM items").fetchall()
    return jsonify([{"id": row["id"], "name": row["name"]} for row in rows])


@items_bp.route("/api/items", methods=["POST"])
def create_item():
    data = request.get_json()
    name = data.get("name")
    if not name:
        return jsonify({"error": "name is required"}), 400
    db = get_db()
    cursor = db.execute("INSERT INTO items (name) VALUES (?)", (name,))
    db.commit()
    return jsonify({"id": cursor.lastrowid, "name": name}), 201


@items_bp.route("/api/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    db = get_db()
    db.execute("DELETE FROM items WHERE id = ?", (item_id,))
    db.commit()
    return "", 204
