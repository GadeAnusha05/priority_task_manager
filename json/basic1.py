import json

# Example: Convert Python dict to JSON string
data = {"name": "Anusha", "age": 23, "city": "Chennai"}
json_str = json.dumps(data)
print(json_str)

# Example: Convert JSON string back to dict
parsed = json.loads(json_str)
print(parsed["name"])
