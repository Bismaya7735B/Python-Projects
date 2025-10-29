import random
def guess(x):
  random_number = random.randint(1, x)
  guess = 0
  while guess !=random_number:
       guess = int(input(f"Guess a number between 1 & {x}: "))
       if guess < random_number:
          print(f"Sorry your guess is too low,guess again")
       elif guess > random_number:
           print("Sorry,your  guess is to high, guess again ")
  print(f"Congrats!,Your guess {random_number} is correct")
def main():
    guess(10)
if __name__=="__main__":
    main()