name = "hidan"
power = "immortality"
# fstring
print(f"my name is {name} and my power is {power}")
# by using format (type 1)
print("my name is {} and my power is {}".format(name,power))
# by using format (type 2)
print("my name is {0} and my power is {1}".format(name,power))
# by using format specifier (type 1)
print("my name is {n} and my power is {p}".format(n=name,p=power))
# by using format specifier (type 2)
print("my name is %s and my power is %s"%(name,power))