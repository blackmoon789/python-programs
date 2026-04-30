# reading whole
f=open("example1.txt","r")
print(f.read(),"\n")
f.close()
# reading line
f=open("example1.txt","r")
print(f.readline())
f.close()
# reading lines 
f=open("example1.txt","r")
print(f.readlines(),"\n")
f.close()
# using seek
f=open("example1.txt","r")
(f.seek(2))
print(f.read(),"\n")
f.close()
# using tell
f=open("example1.txt","r")
print(f.readline())
print(f.tell())
f.close()