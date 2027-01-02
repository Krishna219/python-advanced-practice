def number_sequence(limit):
    current = 1

    while current <= limit:
        yield current
        current += 1

numbers = number_sequence(3)

print(next(numbers))
print(next(numbers))
print(next(numbers))

gen1 = number_sequence(3)

a = next(gen1)
b = next(gen1)

print(a, b)

gen2 = number_sequence(5)

print(next(gen2))
print(next(gen1))

gen1.close()
gen2.close()

# list comprehension
squares_list = [ x*x for x in range(5)]

# generator expression
squares_gen = ( x*x for x in range(5))

print(next(squares_gen))
print(next(squares_gen))
print(list(squares_gen))

# yield from
def numbers():
    yield 1
    yield 2

def values():
    yield 10
    yield from numbers()
    yield 20

gen = values()

for val in gen:
    print(val, end=",")
print()

# using send()
def receiver():
    value = yield "Ready"
    yield f"Received: {value}"

gen = receiver()

print(next(gen))
print(gen.send(100))

# yield with try and finally
def generator():
    try:
        yield 10
        yield 20
    finally:
        print("Cleanup")

gen = generator()

print(next(gen))
gen.close()
