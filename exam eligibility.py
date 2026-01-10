medical_cause=input("did you have a medical cause Y or N:")
atten=int(input("enter the attendance of the students:"))

if medical_cause=='Y':
    print("Your allowded")
else:
    if atten>=75:
        print("Allowded")
    else:
        print("not allowded")