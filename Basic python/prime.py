n=int(input("enter a number"))
t=1
m=int(n/2)
for i in range(2,m+1):
    if n%i==0:
       t=0
    break
if t==1:

    print(n,"is prime")
else:
    print(n,"is not prime")
   