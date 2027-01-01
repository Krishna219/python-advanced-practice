# Two different questions
# Equality compared values; identity compares object references
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"Memory a: {hex(id(a))}")
print(f"Memory b: {hex(id(b))}")
print(f"Memory c: {hex(id(c))}")
print(f"a == b: {a == b}")
print(f"a is b: {a is b}")
print(f"a == c: {a == c}")
print(f"a is c: {a is c}")

