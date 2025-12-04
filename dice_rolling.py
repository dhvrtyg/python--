#Loop
import random
while True:
  choice = input("Roll the dice? (y/n):  ").lower()
  if choice == 'y':
    die1 = random.randomint(1,6)
    die2 = random.randomint(1,6)
    print(f"You rolled a {die1} and a {die2}.")
  elif choice == 'n':
    print("THank you for playing!")
    break
  else:
    print("Invalid choice. Please enter 'y' or 'n'.")


 
#Ask roll the dice? 
#if user enters y
#generate two random numbers between 1 and 6
# print the numbers
#if user enter n 
#print thank you message
#Terminate the program
#else
#print invalid choice
