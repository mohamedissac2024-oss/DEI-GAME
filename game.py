import random

while True:
    # loop
    choice = input('Roll the dice? (y/n): ')

    if choice == 'y' or choice == 'Y':
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f'({die1}, {die2})')

    elif choice == 'n' or 'N':
        print('Thanks for playing!')
        break

    else:
        print('Invalid choice')


#ask: roll the dice
#if user enters y
#generate two random numbers
#print them
#if user enters n
#print thank you message
#terminate
#else
#print invalid choice

