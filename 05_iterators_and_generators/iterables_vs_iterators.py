numbers = [10, 20, 30]

# create iterator
iterator1 = iter(numbers)
iterator2 = iter(numbers)

# each creates a fresh object
print(f"iterator1  memory: {hex(id(iterator1))}")
print(f"iterator2  memory: {hex(id(iterator2))}")
print(f"iterator1 is iterator2: {iterator1 is iterator2}")

# manual navigation of iterator
print(f"next iter1: {next(iterator1)}")
print(f"next iter1: {next(iterator1)}")
print(f"next iter1: {next(iterator1)}")
#print(next(iterator1)) # StopIteration

print(f"next iter2: {next(iterator2)}")

# use iterator in for
iterator3 = iter(numbers)
for number in iterator3:
    print(number, end=", ")
print()

# use iterator with while
iterator4 = iter(numbers)

while True:
    try:
        number = next(iterator4)
        print(number, end=", ")
    except StopIteration:
        print()
        break

        

