def main() :
    l,b=get_values()
    area=calculate_area(l,b)
    display(area)
def get_values() :
    l=int(input("enter length of rectangle : "))
    b=int(input("entere breadth of rectangle : "))
    return l,b
def calculate_area(l,b) :
    return l*b
def display(a) :
    print("area of the rectangle is : ",a)
main()