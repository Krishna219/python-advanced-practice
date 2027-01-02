------------------------------------------------------------------------

# 01 --- Object model and memory

## 1. Object identity and references

``` python
x = [1, 2, 3]
y = x

print(f"x id: {id(x)} hex_id: {hex(id(x))}")
print(f"y id: {id(y)} hex_id: {hex(id(y))}")
print(f"same object: {x is y}")

y.append(4)
print(f"x: {x}")
print(f"y: {y}")
```

`y = x` does not copy the list. Both variables refer to the same object.
Mutating through either reference is visible through the other.

`id()` returns an object's identity. In CPython it commonly corresponds
to the object's memory address during its lifetime, but Python code
should not depend on it being a physical address. `hex(id(obj))` is a
convenient hexadecimal representation.

## 2. Equality versus identity

``` python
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
```

-   `==` asks whether two objects compare equal in value.
-   `is` asks whether two references identify the exact same object.
-   `a` and `b` have equal contents but are separate lists.
-   `c` is another reference to the object referenced by `a`.

## 3. Mutable and immutable objects

``` python
# Immutable string
text = "Python"
before = hex(id(text))
print(f"Before text: {text}; identity: {before}")

text += " training"

after = hex(id(text))
print(f"After text: {text}; identity: {after}")
print(f"Same identity? {before == after}")

# Mutable list
nums = [1, 2, 3]
before = hex(id(nums))
print(f"Before nums: {nums}; identity: {before}")

nums.append(4)

after = hex(id(nums))
print(f"After nums: {nums}; identity: {after}")
print(f"Same identity? {before == after}")
```

A string is immutable, so `text += " training"` produces a new string
and rebinds `text`. A list is mutable, so `nums.append(4)` changes the
existing list object.

## 4. Aliasing, shallow copy, and deep copy

``` python
from copy import deepcopy

original = [[1, 2], [3, 4]]
alias = original
shallow = original.copy()
deep = deepcopy(original)

def print_memory(lst):
    return f"outer id: {hex(id(lst))}; first inner id: {hex(id(lst[0]))}"

print(f"Original: {print_memory(original)}")
print(f"Alias:    {print_memory(alias)}")
print(f"Shallow:  {print_memory(shallow)}")
print(f"Deep:     {print_memory(deep)}")

print("original is alias:", original is alias)
print("original is shallow:", original is shallow)
print("original[0] is shallow[0]:", original[0] is shallow[0])
print("original[0] is deep[0]:", original[0] is deep[0])

shallow[0].append(99)
print("After modifying shallow[0]:")
print("original:", original)
print("shallow:", shallow)
print("deep:", deep)

deep[1].append(88)
print("After modifying deep[1]:")
print("original:", original)
print("deep:", deep)
```

An alias is another reference to the same outer object. A shallow copy
creates a new outer container but retains references to nested objects.
A deep copy recursively copies nested objects. Thus, a nested mutation
through the shallow copy is visible through the original, while a nested
mutation in the deep copy is independent.

## 5. `+` versus `+=` with lists

### Example A --- in-place addition

``` python
a = [1, 2]
b = a

b += [3]

print(a, b, a is b)
```

Expected output:

``` text
[1, 2, 3] [1, 2, 3] True
```

For lists, `+=` extends the existing list in place. Both variables
continue to refer to that object.

### Example B --- addition and rebinding

``` python
a = [10, 20]
b = a

a = a + [30]

print(a, b)
```

Expected output:

``` text
[10, 20, 30] [10, 20]
```

The `+` operation creates a new list. Assignment rebinds `a`; `b` still
refers to the original list.

### Example C --- aliasing, copying, and mutation together

``` python
a = [1, 2]
b = a
c = a.copy()

a += [3]
b = b + [4]
c.append(5)

print(a)
print(b)
print(c)

print(a is b)
print(a is c)
print(b is c)
```

Expected output:

``` text
[1, 2, 3]
[1, 2, 3, 4]
[1, 2, 5]
False
False
False
```

There are three list objects at the end. `a` refers to the original
list, mutated by `a += [3]`. `b` refers to a new list created by
`b + [4]`. `c` refers to the independent shallow copy.

## 6. `*` versus `*=` with lists

``` python
a = [1, 2]
b = a

a = a * 2
b *= 2

print(a, b, a is b)
```

Expected output:

``` text
[1, 2, 1, 2] [1, 2, 1, 2] False
```

`a * 2` creates a new list and rebinds `a`. For a list, `b *= 2` repeats
the existing list in place. The values are equal, but the objects are
distinct.

## 7. Object model quizzes

### Quiz 1 --- foundations

For each quiz, predict the result before reading the answer or running
the code.

**Q1. Rebinding**

``` python
a = [1, 2]
b = a
b = [3, 4]
print(a, b)
```

**Q2. Equality versus identity**

``` python
a = [1, 2]
b = [1, 2]
print(a == b, a is b)
```

**Q3. Mutability**

``` python
value = (10, [20, 30])
value[1].append(40)
print(value)
```

Does this raise an error? What is printed?

**Q4. Shallow copy**

``` python
a = [[1], [2]]
b = a.copy()
a[0].append(99)
print(a, b)
```

**Q5. Identity**

If two variables refer to the same object while that object is alive,
what can you conclude about their `id()` values?

### Quiz 1 --- answers

1.  `[1, 2] [3, 4]` --- rebinding `b` does not change the list
    originally referenced by `a`.
2.  `True False` --- equal contents, different list objects.
3.  No error; `(10, [20, 30, 40])` --- the tuple is immutable, but its
    contained list is mutable.
4.  `[[1, 99], [2]] [[1, 99], [2]]` --- the shallow copy shares the
    nested list.
5.  Their `id()` values must be equal while they refer to the same live
    object.

### Quiz 2 --- mutation, rebinding, and copying

**Q1. Predict the output**

``` python
a = [10, 20]
b = a
a = a + [30]
print(a, b)
```

**Q2. Predict the output**

``` python
value = ([1, 2],)
value[0].append(3)
print(value)
```

**Q3. Select every true statement**

``` python
from copy import deepcopy

a = [[1], [2]]
b = a.copy()
c = deepcopy(a)
```

-   A. `a is b` is `False`.
-   B. `a[0] is b[0]` is `True`.
-   C. `a[0] is c[0]` is `True`.
-   D. Appending to `a[0]` is visible through `b[0]`.

**Q4. Predict the output**

``` python
a = [1, 2]
b = a
b += [3]
print(a, b, a is b)
```

**Q5. Identity reasoning**

Two independently created lists have equal contents. While both objects
remain alive, can they have the same `id()`?

### Quiz 2 --- answers

1.  `[10, 20, 30] [10, 20]` --- `+` creates a new list; `a` is rebound
    while `b` retains the original.
2.  `([1, 2, 3],)` --- the tuple cannot be changed, but its contained
    list can.
3.  A, B, and D. The shallow copy has a separate outer list but shares
    nested lists. The deep copy has independent nested lists.
4.  `[1, 2, 3] [1, 2, 3] True` --- list `+=` mutates the existing
    object.
5.  No. Two distinct live objects cannot have the same identity.

### Additional challenge A

``` python
a = [1, 2]
b = a
c = a.copy()

a += [3]
b = b + [4]
c.append(5)

print(a)
print(b)
print(c)

print(a is b)
print(a is c)
print(b is c)
```

Explain the final values, the number of list objects, and which
operations mutate versus create/rebind.

### Additional challenge B

``` python
a = [1, 2]
b = a

a = a * 2
b *= 2

print(a, b, a is b)
```

Explain why `*` and `*=` produce different identity behaviour for lists.
