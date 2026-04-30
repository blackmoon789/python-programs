try :
    f=open("student_registration.txt","r")
    print(f.readlines())
except FileNotFoundError :
    print("The file is not found")
finally :
    print("The code is cleaned and can not be found")