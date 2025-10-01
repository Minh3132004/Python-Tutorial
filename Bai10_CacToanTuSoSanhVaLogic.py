x = int(input("x"))
y = int(input("y"))

#Cac toan tu so sang

print("{0} < {1} : {2}".format(x,y,x<y))
print("{0} > {1} : {2}".format(x,y,x>y))
print("{0} == {1} : {2}".format(x,y,x==y))
print("{0} != {1} : {2}".format(x,y,x!=y))
print("{0} <= {1} : {2}".format(x,y,x<=y))
print("{0} >= {1} : {2}".format(x,y,x>=y))

#Cac toan tu logic 
z = 5 
j = 10 

if((x<j) and (y<j)) :
    print("True")
else :    
    print("False")

if(not (x < j)): 
    print("Hahaha")
