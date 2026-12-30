unit = input("Enter unit of temp in C or F : ")
temp = float(input("enter temp : "))
if unit == "C":
    temp = temp * 9/5 +32
    print(temp)

elif unit == "F":
    temp = (temp - 32) * 5/9
    print(temp)

else:
    print("enter valid unit")    