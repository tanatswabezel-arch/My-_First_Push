computer_choice=['rock','paper','scissors']
choice= ('random.choice(computer_choice')
print(choice)

me=input('lets play rock,paper,scissors,what do you choose')

print('computer_choice',choice)

if choice==me:
    print('draw')
elif me==me and choice:
    print('won')
elif choice=='paper'and me=='rock':
    print('you lost')
else:
    print('lost')
