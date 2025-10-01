studentList = ["Minh" ,"Huy","Hieu","Bach"]

print(type(studentList))

print(studentList)

print(studentList[1])

# studentList[x:y] ==> Lay ra [x:y)
print(studentList[1:3])

#Them phan tu vao List 
studentList.append("Long")
print(studentList)

#Chen mot phan tu vao 1 vi tri
studentList.insert(1,"Nguyen")
print(studentList)

#Chen mot phan tu vao cuoi list 
studentList[len(studentList) : ] = ["Thanh"]
print(studentList)

#So luong phan tu co trong List 
print(len(studentList))

#Dem so luong phan tu thoa dieu kien 
studentList.append("Minh")
print(studentList)
print("So luong ban co ten la Minh : ",studentList.count("Minh"))

#Xoa phan tu ra khoi list bang value
studentList.remove("Minh")
print(studentList)

#Kiem tra phan tu co ben trong List : in
if ("Minh" in studentList) : 
    studentList.remove("Minh")
    print(studentList)

#Xoa phan tu ra khoi list bang vi tri
studentList.pop(1)
print(studentList)

#Dao nguoc list
studentList.reverse()
print(studentList)

#Sap xep list
studentList.sort()
print(studentList) #Sap xep theo bang chu cai Alphabet

#Xoa sach du lieu trong list
studentList.clear()
print(studentList)



