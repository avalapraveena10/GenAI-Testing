
import json

# Test cases
test_cases = [
    {
        "id": "TC_001",
        "title": "verify login success",
        "Preconditions": "chrome browser",
        "steps": "open the URL - click on login page - enter data - click login",
        "expected": "Login Success"
    },
    {
        "id": "TC_002",
        "title": "add to cart",
        "Preconditions": "website",
        "steps": "open the website - click product - add to cart",
        "expected": "Product added to cart"
    },
    {
        "id": "TC_003",
        "title": "quantity update",
        "Preconditions": "product should be in cart",
        "steps": "open the website - update the quantity",
        "expected": "Quantity updated"
    }
]

# Store data in JSON file
with open("test.json", "w") as f:
    json.dump(test_cases, f, indent=2)

print("Data Saved!")

# Load data from JSON file
with open("test.json", "r") as f:
    test = json.load(f)

# Display data
print("ID:", test[0]["id"])
print("Title:", test[0]["title"])
print("complete",test[2])
