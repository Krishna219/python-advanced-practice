# Can the existing object change?
# Mutable: list, dictionary and set
# Immutable: integer, float, boolean, string and tuple
# Example 1: immutable string
text = "Python"
before = hex(id(text)) # consider this hex id representation similar to memory address as in C/C++
print(f"Before Text: {text}; Memory: {before}")
text += " training"
after = hex(id(text))
print(f"After Text: {text}; Memory: {after}; \nIs this same as before modification? {before == after}\n")

# Example 2: mutable list
nums = [1, 2, 3]
before = hex(id(nums))
print(f"Before Nums: {nums}; Memory: {before}")
nums.append(4)
after = hex(id(nums))
print(f"After Nums: {nums}; Memory: {after};\nIs this same as before modiication? {before == after}\n")
