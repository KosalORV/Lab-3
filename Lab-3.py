#1
for i in range (1,11):
    print(i)

#3
for i in range(1,51):
  if i%2==0:
   print(i)
   
#7
for i in range(1,21):
  if i%2==0:
   print(i)
   
#8
i=1
while i<=10:
   print(i)
   i+=1

#9
i=1
while i<=20:
   print(i)
   i+=1
   
#10
for i in range (10,0,-1):
  print(i)



#6
for i in range(1,4):
    for j in range(i):
        print("*",end="")
    print()


#4
n=5
total=1
for i in range (1,n+1):
    total*=i
print("factorial:",total)





#5
a=333
b=0
t=a
while t>0:
    d=t%10
    b=(b*10)+d
    t=t//10
    print(b)



# 2 multiplication
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
