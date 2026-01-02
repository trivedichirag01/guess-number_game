from random import randint

n = randint(1,500)

a = -1

guess = 1
while(a != n):
    a = int(input("Guess the number: "))

    if(a>n):
        print("Lower number please")
        guess += 1
    elif(a<n):
        print("Higher number please")
        guess += 1
    
print(f"Congrats! you guessed the right number {n} in {guess} attempts")





