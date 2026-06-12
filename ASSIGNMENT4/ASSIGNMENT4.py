products = [
{"name": "Laptop", "stock": 5},
{"name": "Mouse", "stock": 8},
{"name": "Keyboard", "stock": 8},
{"name": "Monitor", "stock": 1},
{"name": "USB Cable", "stock": 3},
{"name": "Headphones", "stock": 6},
{"name": "Webcam", "stock": 3},
]

print("Products with stock less than 10:\n")

for product in products:
if product["stock"] < 10:
print("Product Name:", product["name"], "| Stock:", product["stock"])