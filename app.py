from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

inventory = [
    {"id": 1, "name": "Almond Milk", "brand": "Silk", "price": 3.99, "quantity": 25},
    {"id": 2, "name": "Whole Wheat Bread", "brand": "Dave's Killer Bread", "price": 5.49, "quantity": 15}
]

def find_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            return item
    return None

@app.route("/")
def home():
    return f'Inventory Management System'

@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory)

@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = find_item(item_id)
    if not item:
        return jsonify({"error": "Not found"}), 404
    return jsonify(item)

@app.route("/inventory", methods=["POST"])
def create_item():
    data = request.get_json()
    if not data or "name" not in data:
        return jsonify({"error": "Name is required"}), 400
    new_id = max((i["id"] for i in inventory), default=0) + 1
    item = {"id": new_id, "name": data["name"], "brand": data.get("brand", ""), "price": data.get("price", 0), "quantity": data.get("quantity", 0)}
    inventory.append(item)
    return jsonify(item), 201

@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    item = find_item(item_id)
    if not item:
        return jsonify({"error": "Not found"}), 404
    item.update(request.get_json())
    return jsonify(item)

@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    item = find_item(item_id)
    if not item:
        return jsonify({"error": "Not found"}), 404
    inventory.remove(item)
    return "", 204

@app.route("/inventory/fetch", methods=["POST"])
def fetch_item():
    barcode = request.get_json().get("barcode")
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"
    result = requests.get(url).json()
    if result.get("status") != 1:
        return jsonify({"error": "Product not found"}), 404
    product = result["product"]
    new_id = max((i["id"] for i in inventory), default=0) + 1
    item = {"id": new_id, "name": product.get("product_name", "Unknown"), "brand": product.get("brands", ""), "price": 0, "quantity": 0}
    inventory.append(item)
    return jsonify(item), 201

if __name__ == "__main__":
    app.run(debug=True)