# *args many positional arguments
# **kwargs many named keyword arguments

def add_numbers(*args):
    # arg is a tuple
    print(f"Args:{args}")
    print(f"Args type: {type(args)}")
    total = 0
    for num in args:
        total += num
    return total

def min_max(*args):
    return (min(args), max(args))

mylst = [1,2,3,4,5]
print(f"Sum {mylst} : {add_numbers(*mylst)}")
print(f"min, max {mylst} : {min_max(*mylst)}")

def display_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_details(name="Joe", age=25, role="Engineer")

def describe(animal, name):
    print(f"{name} is a {animal}")

my_pets = {'animal':['Cat', 'Dog'], 'name': ['Silver', 'Tommy'] }

for animal, name in zip(my_pets['animal'], my_pets['name']):
    describe(**{'animal':animal,'name':name}) # more direct describe(animal,name)


