numbers=[20,30,50,60.70,80]
total=0
print(numbers)
for number in numbers:
    total=total + number
    print(f'the  total is {total}')

print(f'the final total is {total}')

#password guessing
password='uncommon'
guessed='dz team'

if password==guessed:
    print('try again')

else:
    print('successfully')
