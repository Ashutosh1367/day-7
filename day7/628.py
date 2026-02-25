num=[0,1,2,3,4]
num.sort()
product1=num[-1]*num[-2]*num[-3]
product2=num[0]*num[1]*num[-1]
print(max(product1,product2))
