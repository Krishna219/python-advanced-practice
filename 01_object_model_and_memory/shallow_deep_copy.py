# not all copies are same
from copy import deepcopy

original = [[1, 2], [3, 4]]
alias = original # referecing same object
shallow = original.copy() # duplicate outer object while referencing the same inner object
deep = deepcopy(original) # recursively copy nested objects

def print_memory(lst):
    return f"lst Memory: {hex(id(lst))} list[0]: {hex(id(lst[0]))}"

print(f"Original {print_memory(original)}")
print(f"Alias {print_memory(alias)}")
print(f"Shallow {print_memory(shallow)}")
print(f"Deep {print_memory(deep)}")
