import csv
with open("filebook.csv","w",newline="") as file :
    writer = csv.writer(file)
    writer.writerow(["name","age","city"]) #header
    writer.writerow(["shinchan","5","tokyo"])
    writer.writerow(["doremon","17","city near tokyo"])