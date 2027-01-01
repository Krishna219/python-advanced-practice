# A common python pitfall
# Default argument objects are created when the function is defined
# A mutable default can change between calls
def add_items_unsafe(item, items=[]):
    print(f"item: {item}, memory: {hex(id(item))}")
    print(f"items: {items} memory: {hex(id(items))}" )
    items.append(item)
    return items

print(add_items_unsafe("A"))
print(add_items_unsafe("B"))

def add_items_safe(item, items=None):
    if items is None:
        items = []
    print(f"item: {item}, memory: {hex(id(item))}")
    print(f"items: {items} memory: {hex(id(items))}" )
    items.append(item)
    return items

print(add_items_safe("A"))
print(add_items_safe("B"))
