# #THE RANDOM NUMBER
secret=49
# #start the programme

attempt=5

while True:
    print("<3" *attempt)
    print()
    num=int(input("Enter your guess:"))

    if num==secret:
         print("You got it!")
         break
    elif num>=44 and num<=50:
         print("Hot!")
    elif num>=34 and num<35:
         print("Warm!")
    elif num>=20:
         print("Cold!")
    else:
      print("Ice cold!")
    
    print("Try again")
    attempt=attempt-1
    
    if attempt==0:
        print("You have no more gusses left")
        break

        





        






