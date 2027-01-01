# What a variable really stores
# Shared references explain many unexpected list and dictionary changes
x = [1, 2, 3]
y = x

print(f"x id: {id(x)} hex_id: {hex(id(x))}")
print(f"y id: {id(y)} hex_id: {hex(id(y))}")
print(f"same object: {x is y}")

y.append(4)
print(f"x:{x}")
print(f"y:{y}")

