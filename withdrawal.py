f=open("cash.txt","w")
b=int(input("balance:"))
f.write(str(b)+"\n")
f.close()
try:
    f=open("cash.txt","r")
    for i in range(10):
        w=int(input("withdrawal amount:"))
        if w<=0:
            print("invalid amount")
            break
        elif w>b:
            print("insufficient balance")
            break
        else:
            b=b-w
        f=open("cash.txt","a")
        f.write("withdrawn:"+str(w)+"\n")
        f.close()
        print("remaining balance:",b)
    f.close()
except ValueError:
    print("invalid input")

