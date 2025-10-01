n = input("Nhap vao mot so nhi phan : ")
n1 = int(n)
s = ""

while(n1!=0) :
    soDu = n1 % 2 
    s = str(soDu) + s
    n1 = n1 // 2 #Chia lay phan nguyen 

print("Chuyen doi so {0} tu thap phan sang nhi phan la : {1}".format(n,s))
