# Inventory Management System

This is an inventory management system allowing employees to add, edit, view, and delete inventory items and fetch real-time product data from an external API to supplement product details.

## Installation & Setup

Follow these instructions to clone the repository, install necessary dependencies, and run the project locally.

### 1. Clone the Repository
Clone the repository from GitHub and navigate into the project directory:
```bash
git clone <github-repo-url>
cd inventory-management-system
```

### 2. Virtual Environment Setup
Install  project dependencies:
```bash
pipenv install --dev
```
Activate the virtual environment:
```
# Activate the virtual environment
pipenv shell
```



## Running the Application

To interact with the portal, you will need to open two terminals, one to run the backend API server and one to run the CLI frontend interface.

### Step 1: Start the Backend API Server (Terminal 1)
Run the Flask server to handle requests:
```bash
python app.py
```
The server will boot and listen locally on: `http://localhost:5000`

### Step 2: Launch the CLI Interface (Terminal 2)
Open a new terminal window and run `pipenv shell` to enter the virual environment

Start the interface:
```bash
python cli.py
```



## How to Use the CLI Interface

Once `cli.py` is running, you will be presented with a menu. Enter a number from `1-6` to manage your inventory items:

**`1` - List Items:** Displays all current items in your inventory including their ID, name, brand, and stock amounts.

**`2` - Add Item:** Allows you to input custom product details to append a new item entry.

**`3` - Update Item:** Allows you to edit product details or add a new field.

**`4` - Delete Item:** Removes a product entry from the inventory using its id.

**`5` - Fetch External:** Populates entries by connecting directly to the OpenFoodFacts global network. Searches for a product using its barcode, and allows you to append current prices and counts.

**`6` - Exit:** closes the active CLI interface.



## Running Tests

The test suite validates both API route behaviors and mock external database connections. Run the tests using `pytest`:

```bash
pytest tests/ -v
```


