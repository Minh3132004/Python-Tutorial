n = 10 

for i in range(n):
    print(i)

#Vidu tinh tong tu 0 -> x - 1
x = int(input("Nhap vao gia tri cua x : "))
tong = 0 
for i in range(x) :
    tong = tong + i
print(tong)

print('---------------------------------------------')

#Vong lap for , co buoc tang tuy chinh 
for i in range(0 , 10 , 2) : #start stop step
    print(i)

print('---------------------------------------------')

for i in range(10 , 0 , -1) :
    print(i)

print('---------------------------------------------')

#Vong lap for duyet cac phan tu cua list 
colorList = ["red" , "blue" , "white"]
for color in colorList : 
    print(color)

print('---------------------------------------------')

#Vong lap for duyet phan tu theo vi tri 
for i in range(len(colorList)) :
    print(colorList[i])