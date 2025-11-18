n=int(input("items in dict"))
d={}
for i in range(n):
    name=input("enter name")
    marks=int(input("enter marks"))
    d[name]=marks
    while(True):
        p=input("enter name")
        if p=="-1":
            break
        print(d[p])
              
        
