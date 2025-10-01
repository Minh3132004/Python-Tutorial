n = -1 

#(Sai out dung lam tiep)
while(n <= 0) :
    n = int(input("vui long nhap vao n > 0 : "))

i = 0 
tong = 0 

while(i < n) :
    tong = tong + i
    i = i + 1
print(tong)

j = 0 
while(j <= 10) :
    print("Ben trong vong lap : ",j)
    j =  j + 1 
print("-------------------------")
print("Ben ngoai vong lap : ",j)