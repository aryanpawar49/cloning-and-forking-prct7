marks = int(input("Enter your marks: "))

if marks >= 40:
    print("You passed!")
    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("Second Class")
    else:
        print("Pass Class")
else:
    print("You failed.")
