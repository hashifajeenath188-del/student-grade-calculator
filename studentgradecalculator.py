name = input("Enter student name: ")

m1 = int(input("Enter mark for Subject 1: "))
m2 = int(input("Enter mark for Subject 2: "))
m3 = int(input("Enter mark for Subject 3: "))
m4 = int(input("Enter mark for Subject 4: "))
m5 = int(input("Enter mark for Subject 5: "))

total = m1 + m2 + m3 + m4 + m5
average = total / 5

print("\n----- Student Result -----")
print("Name:", name)
print("Total Marks:", total)
print("Average:", average)

if min(m1, m2, m3, m4, m5) < 0 or max(m1, m2, m3, m4, m5) > 100:
    print("Invalid marks")
elif min(m1, m2, m3, m4, m5) < 35:
    print("Result: Fail")
    print("Grade: F")
elif average >= 90:
    print("Result: Pass")
    print("Grade: A")
elif average >= 75:
    print("Result: Pass")
    print("Grade: B")
elif average >= 50:
    print("Result: Pass")
    print("Grade: C")
else:
    print("Result: Pass")
    print("Grade: D")