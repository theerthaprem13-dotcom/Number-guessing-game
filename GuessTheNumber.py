# #THE RANDOM NUMBER
secret=49
# #start the programme

attempt=5

while True:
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
    print("<3" *attempt)
    attempt=attempt-1
    
    if attempt==0:
        print("You have no more gusses left")
    break

        


#  n= 5
#  secret=49
#  attempt=0
#  while True:
#     guess = int(input("Enter your guess"))
#     if guess != secret:
#         print("Try again")
#         print("<3" * n)
#         n -= 1
#         attempt += 1 
#     if guess == secret:
#         print("You got it")
#         return False
#     if guess == 5:
#         print("You exceeded max guessees")
#             return False

        






