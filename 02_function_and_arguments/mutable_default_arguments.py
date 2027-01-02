# A common python pitfall
# Default argument objects are created when the function is defined
# A mutable default can change between calls
def add_items_unsafe(item, items=[]):
    #print(f"item: {item}, memory: {hex(id(item))}")
    #print(f"items: {items} memory: {hex(id(items))}\n")
    items.append(item)
    return items

def add_items_safe(item, items=None):
    if items is None:
        items = []
    #print(f"item: {item}, memory: {hex(id(item))}")
    #print(f"items: {items} memory: {hex(id(items))}\n")
    items.append(item)
    return items

def test_mutable_defaults(func):
    a = func("A")
    print(f"a:{a}")
    print(f"{func.__name__} defaults: {func.__defaults__}")
    b = func("B")
    print(f"b:{b}")
    print(f"{func.__name__} defaults: {func.__defaults__}")
    print(f"a is b: {a is b}")
    print(f"hex_id(a): {hex(id(a))}")
    print(f"hex_id(b): {hex(id(b))}")

test_mutable_defaults(add_items_unsafe)
test_mutable_defaults(add_items_safe)
