a={1,3,4,6,8,2}
b={"ola","amigo","halo",1,2}
c={1,3,4,6,8,2}
print("og :",a)
a.add(0)
print("after adding :",a)
a.remove(4)
print("after removing :",a)
a.discard(98)
print("after discarding :",a)
a=b.copy()
print("after copying :",a)
a.pop()
print("after popping :",a)
c.update(b)
print("after updating :",c)