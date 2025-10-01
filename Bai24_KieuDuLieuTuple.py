#Gia tri trong phan tu tuple la' khong the bi thay doi

gioiTinh = ("Nam","Nu")
print(type(gioiTinh))
print(gioiTinh)

#Cong hai tuple
soNguyen = (1 , 2 , 3)
y = gioiTinh + soNguyen
print(y)

#Nhan hai tuple 
x = gioiTinh * 2
print(x)

#Kiem tra phan tu co ton tai trong tuple khong 
print("Nam" in gioiTinh)
print("LGBT" in gioiTinh)

#Lay so luong phan tu trong tuple 
print(len(x))

#Dem so lan xuat hien cua phan tu trong tuple 
print(x.count("Nam"))

#Tim min max sum 
print("Min : ",min(soNguyen))
print("Max : ",max(soNguyen))
print("Sum : ",sum(soNguyen))
print("Min : ",min(gioiTinh)) 
