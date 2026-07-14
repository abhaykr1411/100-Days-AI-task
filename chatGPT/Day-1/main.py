from random import randint

random_num = int(input('Enter a random number b/w 0 to 100: '))

guess = -1
a = 0
b = 100
while True:
    guess = randint(a, b)
    print(guess)
    review = input('is it lower(l), higher(h), correct(c): ')
    if(review.lower() == 'l'):
        a = guess + 1
    elif(review.lower() == 'h'):
        b = guess - 1
    elif(review.lower() == 'c'):
        break

print('Computer got it')