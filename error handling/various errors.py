# 1. ZeroDivisionError
try:
    print(10 / 0)
except ZeroDivisionError:
    print("ZeroDivisionError: Cannot divide by zero")

# 2. IndexError
try:
    lst = [1, 2, 3]
    print(lst[5])
except IndexError:
    print("IndexError: Index out of range")

# 3. KeyError
try:
    d = {"a": 1}
    print(d["b"])
except KeyError:
    print("KeyError: Key not found")

# 4. ValueError
try:
    x = int("abc")
except ValueError:
    print("ValueError: Invalid conversion")

# 5. TypeError
try:
    print("2" + 2)
except TypeError:
    print("TypeError: Unsupported operand types")

# 6. NameError
try:
    print(a)
except NameError:
    print("NameError: Variable not defined")

# 7. AttributeError
try:
    x = 10
    x.append(5)
except AttributeError:
    print("AttributeError: Attribute not found")

# 8. FileNotFoundError
try:
    f = open("nofile.txt", "r")
except FileNotFoundError:
    print("FileNotFoundError: File does not exist")

# 9. ImportError / ModuleNotFoundError
try:
    import nonexistingmodule
except ModuleNotFoundError:
    print("ModuleNotFoundError: Module not found")

# 10. AssertionError
try:
    assert 2 > 5
except AssertionError:
    print("AssertionError: Assertion failed")

# 11. Custom Exception using raise
try:
    x = -5
    if x < 0:
        raise ValueError("Negative not allowed")
except ValueError as e:
    print("Custom Error:", e)

#  12. Finally Block
try:
    print("Trying something...")
    print(10 / 2)
except Exception:
    print("Error occurred")
finally:
    print("Finally: Cleanup done")