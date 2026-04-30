#1.	Write a lambda function to add two numbers.
a,b=map(int,input("enter two numbers : ").split())
add = lambda x,y:x+y
print("addition : ",add(a,b))
#2.	Write a lambda function to find the square of a number.
a=int(input("enter a number : "))
square = lambda x:x**2
print(square(3))
#3.	Write a lambda function to find the cube of a number.
cube = lambda x: x**3
#4.	Write a lambda function to check whether a number is even or odd.
check = lambda x: "even" if x%2==0 else "odd"
print(check(3)) 
#5.	Write a lambda function to find the maximum of two numbers.
max = lambda x,y : x if x>y else y
print(max(3,4))
#6.	Use lambda with map() to add 5 to each element in a list.
s=(input("enter space seperated numbers : "))
num=list(map(int,s.split()))
print(list(map(lambda x:x+5,num)))
#7.	Use lambda with map() to multiply corresponding elements of two lists.
s1=(input("enter space seperated numbers for list 1 : "))
s2=(input("enter space seperated numbers for list 2 : "))
num1=list(map(int,s1.split()))
num2=list(map(int,s2.split()))
print(list(map(lambda x,y:x*y,num1,num2)))
#8.	Use lambda with filter() to extract even numbers from a list.
#9. Use lambda with filter() to extract odd numbers from a list.
#10. Use lambda with reduce() to find the minimum element in a list.
#11. Use lambda with reduce() to concatenate a list of strings.
#12. Sort numbers in descending order using lambda
#13. Use lambda to reverse each string in a list.