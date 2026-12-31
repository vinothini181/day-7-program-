name = input("Enter Student Name: ")

m1 = int(input("Enter Tamil Mark: "))
m2 = int(input("Enter English Mark: "))
m3 = int(input("Enter Maths Mark: "))
m4 = int(input("Enter Science Mark: "))
m5 = int(input("Enter Social Mark: "))

total = m1 + m2 + m3 + m4 + m5
average = total / 5

print("\n--- Student Result ---")
print("Name:", name)
print("Total:", total)
print("Average:", average)

if m1 >= 35 and m2 >= 35 and m3 >= 35 and m4 >= 35 and m5 >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: D")