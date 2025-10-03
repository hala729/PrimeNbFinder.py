stored_user = "admin"
stored_pass = "1234"
logged_in = False
for attempt in range (1, 4):
    user_name = input("Enter your username: ")
    passward = input("Enter your passward: ")
    if user_name == stored_user and passward == stored_pass:
        logged_in =  True
        print("Continue to the next part")
        break
    else:
        print("Incorrect login. Remaining Attempts = ", 3 - attempt)
if not logged_in:
        print("Account locked")
        exit()        
N = int(input("Enter any N number: "))  
print("Prime numbers between 2 and N is: ")    
for i in range(2, N+1):
    is_prime = True
    for j in range(2, i // 2 + 1):
      if i % j == 0:
        is_prime = False
        break
    if is_prime:
       print(i, end= " ")  





