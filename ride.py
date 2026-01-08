print("select your ride:")
print("1.bike")
print("2.car")
choice=int(input("enter your choice"))
if(choice==1):
    print("what type oof bike")
    print("1.scooty")
    print("2.scooter")
    choice2=int(input("enter your choice2"))
    if choice2==1:
     print("you have selected scooty")
    else:
      print("you have selected scooter")
elif(choice==2):
    print("what type of car")
    print("1.Sedan")
    print("2.SUV")
    choice3=int(input("enter your choice3"))
    if choice3==1:
     print("you have selected Sedan")
    else:
      print("you have selected SUV")
else:
    print("wrong choice!")
