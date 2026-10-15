name = "Alice"
greeting = f"Hello, {name}!"
print(greeting)  # Output: Hello, Alice!

name = "Alice"
age = 25
height = 1.756

# Basic placeholder
print("My name is {} and I am {} years old.".format(name, age))
# Output: My name is Alice and I am 25 years old.

# Float formatting
print("My height is {:.2f} meters.".format(height))
# Output: My height is 1.76 meters
# {:.2f} → 2 decimal places

# Multiple floats
weight = 68.4567
print("Height: {:.1f} m, Weight: {:.2f} kg".format(height, weight))
# Output: Height: 1.8 m, Weight: 68.46 kg
