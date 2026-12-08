a=int(input())
b=input()
if(a>=5000):
    discount=20
elif (a>=3000):
    discount=10
else:
    discount=0
if(b=='yes'):
    discount+=5
final_amount=a-(a*discount/100)
print('Discount:',discount,"%")
print('Final payable amount : Rs.',final_amount)