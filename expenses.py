month=input('Enter the month:')
year=input('Enter the year:')
if month=='jan':
    days=31
elif month=='feb':
    days=28
    if (int(year)%100==0 and int(year)%400==0) or (int(year)%100!=0 and int(year)%4==0):
        days=29
elif month=='march':
    days=31
elif month=='april':
    days=30
elif month=='may':
    days=31
elif month=='june':
    days=30
elif month=='july':
    days=31
elif month=='aug':
    days=31
elif month=='sep':
    days=30
elif month=='oct':
    days=31
elif month=='nov':
    days=30
else:
    days=31
food=[]
travelling=[]
shopping=[]
personal_care=[]
salary=int(input('Enter the salary:'))
rent_currentbill_waterbill=int(input('Enter the other expenses:'))
for i in range(days):
    food.append(input('Enter the money kept on food:'))
for i in range(days):
    travelling.append(input('Enter the expenses for travelling:'))
for i in range(days):
    shopping.append(input('Enter the money expended on shopping:'))
for i in range(days):
    personal_care.append(input('Enter the expenses kept on personal care:'))

expenses=[]
salary=salary-(rent_currentbill_waterbill)
for i in range(days):
    salary=salary-(int(food[i])+int(travelling[i])+int(shopping[i])+int(personal_care[i]))
    expense.append(rent_currentbill_waterbill+int(food[i])+int(travelling[i])+int(shopping[i])+int(personal_care[i]))


total_money_remaining=salary
total_expenses=0

print(total_money_remaining)
for i in range(days):
    total_expenses=total_expenses+expenses[i]

print(total_expenses)
