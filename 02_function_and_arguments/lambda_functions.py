# lambda is a small anonymous function
# syntax lambda args:expression no def
square = lambda x: x**2
print(f"square(5): {square(5)}")
add = lambda a,b: a + b
print(f"add(3,4): {add(3,4)}")

# lambda with map and filtered
nums = [1,2,3,4,5]
print(f"square {nums} using map: {list(map(square, nums))}")
print(f"filter even {nums} using filter: {list(filter(lambda x: x%2==0, nums))}")

# lambda with sorted
employees = [
    {"name": "John", "department": "Engineering", "salary": 50000},
    {"name": "Alice", "department": "HR", "salary": 70000},
    {"name": "Bob", "department": "Engineering", "salary": 60000},
    {"name": "David", "department": "HR", "salary": 55000}
]

sortby = lambda emp: (emp["department"], emp["salary"])

result = sorted(employees, key=sortby)
result_reverse = sorted(employees, key=sortby, reverse=True)

def print_dict(mydict):
    for val in mydict:
        print(val)

print_dict(result)
print_dict(result_reverse)
