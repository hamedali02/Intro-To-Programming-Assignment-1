# Set default values
name = "Hamed"
hometown = "Abu Dhabi"
age = 24

# Store in dictionary
bio = {
    "Name": name,
    "Hometown": hometown,
    "Age": age
}

# Print all key-value pairs
for key, value in bio.items():
    print(f"{key}: {value}")