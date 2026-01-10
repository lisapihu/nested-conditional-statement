permission_cause=input("do you have permission Y or N:")
atten=int(input("enter your age :"))

if permission_cause=='Y':
    print("Your allowd to come in the vip room")
else:
    if age>=10:
        print("Allowded")
    else:
        print("not allowded")