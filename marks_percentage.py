# Program to Calculate Total, Percentage and Average

a= int(input("hindi:"))
b= int(input("science:"))
c= int(input("sst:"))
d= int(input("maths:"))
e= int(input("english:"))

total= a+b+c+d+e
average= total/5
percentage= 500 * 100/total

print("Total =", total)
print("Average =", average)
print("Percentage =", percentage, "%")
