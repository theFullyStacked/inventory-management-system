import requests

BASE_URL = "http://localhost:5000"

def list_items():
    for item in requests.get(f"{BASE_URL}/inventory").json():
        print(item)

def add_item():
    name = input("Name: ")
    brand = input("Brand: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    print(requests.post(f"{BASE_URL}/inventory", json={"name": name, "brand": brand, "price": price, "quantity": quantity}).json())

def update_item():
    item_id = input("ID: ")
    field = input("Field to update: ")
    value = input("New value: ")
    print(requests.patch(f"{BASE_URL}/inventory/{item_id}", json={field: value}).json())
    
def delete_item():
    item_id = input("ID: ")
    requests.delete(f"{BASE_URL}/inventory/{item_id}")
    print("Deleted")

def fetch_item():
    barcode = input("Barcode: ")
    print(requests.post(f"{BASE_URL}/inventory/fetch", json={"barcode": barcode}).json())

def main():
    options = {"1": list_items, "2": add_item, "3": update_item, "4": delete_item, "5": fetch_item}
    while True:
        choice = input("1-List 2-Add 3-Update 4-Delete 5-Fetch 6-Exit: ")
        if choice == "6":
            break
        options.get(choice, lambda: print("Invalid"))()

if __name__ == "__main__":
    main()