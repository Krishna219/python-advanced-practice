# Positional arguments matched by order
# Named keyword arguments matched by name
# Mixing of both, positional before keyword
# Named arguments make calls self doccumenting and avoid mistakes when function has
# many parameters
def greet(name, greetings="Hello"):
    print(f"{greetings}, {name}!")

# 1) positional - matched by order
greet("Alice", "Hi")

# 2) named - mached by name (any order)
greet(greetings="Hi", name="Alice")

# 3) use defaut (skip greeting)
greet("Bob")

# 4) Mix positional FIRST then named
greet("Bob", greetings="Welcome")

# 5) Not allowed, keyword before positional
# greet(name="Bob", "Hi") -> syntax error


