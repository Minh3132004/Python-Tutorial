s1 = "Xin chao"
s2 = "Vu Binh Minh"
s3 = s1 + " " + s2 
print(s3)

#Chuoi tren nhieu dong
chuoi_nhieu_dong = '''
Dong 1 
Dong 2 
Dong 3
'''
print(chuoi_nhieu_dong)

#Nhan chuoi 
hoVaTen = "Vu Binh Minh\n"
hoVaTen_10 = hoVaTen*10
print(hoVaTen_10)

#Kiem tra chuoi co thuoc chuoi khac
chuoi1 = "Xin chao Vu Binh Minh"
chuoi2 = "Vu Binh Minh"
chuoi3 = "VBM"

if(chuoi2 in chuoi1) : 
    print("Chuoi 2 la con cua chuoi 1")
if(chuoi3 not in chuoi1) :
    print("Chuoi 3 khong phai la con cua chuoi 1")

#Viet hoa chu dau cua chuoi 
s = "youtube is very ok"
print(str.capitalize(s))

#Viet hoa toan bo chuoi
ss = "youtube is very ok"
print(ss.upper())

#Viet thuong toan bo chuoi 
sss = "yOuTube Is veRY ok"
print(sss.lower())

#Tim chuoi va dem so luong
ssss = "Lap trinh python la xu huong hien nay . Ban nen hoc lap trinh python..."
print(ssss.find("python")) #Tra ve vi tri hien tai neu tim thay
print(ssss.find("Python")) #Tra ve -1 neu khong tim thay
print(ssss.count("python"))

#Thay the 
ssss = ssss.replace("python" ,"C++")
print(ssss)

#Cat chuoi thanh mot list
list1 = ssss.split(" ")
print(list1)

for element in list1 : 
    print(element)

#Lay chuoi con
print(ssss[0:9])