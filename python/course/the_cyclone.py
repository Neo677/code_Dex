credits = int(input('what your actual credits ? '))
height = int(input('what is your height ? '))

if credits >= 10 and height >= 137:
    print('Enjoy the ride!')
elif credits >= 10 and height < 137:
    print('You are not tall enough to ride.')
elif credits < 10 and height >= 137:
    print('You don\'t have enough credits.')
else:
    print('You have not met either requirement.')