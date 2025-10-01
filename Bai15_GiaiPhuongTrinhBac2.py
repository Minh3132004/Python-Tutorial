import math

print("Phuong trinh bac 2 : ax^2 + bx + c = 0")

a = float(input("Nhap vao gia tri cua a : "))
b = float(input("Nhap vao gia tri cua b : "))
c = float(input("Nhap vao gia tri cua c : "))

delta = math.pow(b,2) - (4*a*c)

if(a==0) : 
    if(b==0) :
        if(c==0) :
            print("Phuong trinh co vo so nghiem")
        else :
            print("Phuong trinh vo nghiem")
    else :
        print("Phuong trinh co nghiem la : ",-c/b)
else : 
    if(delta<0) :
        print("Phuong trinh vo nghiem")
    else : 
        if(delta == 0) :
            print("Phuong trinh co nghiem kep la : ",-b/(2*a))
        else : 
            print("Phuong trinh co 2 nghiem phan biet la x1 = {0} va x2 = {1}".format((-b+math.sqrt(delta))/(2*a),(-b-math.sqrt(delta))/(2*a)))
