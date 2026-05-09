#loops
#for,while,range,continue,break,pause

#for loop
'''a=[10,20,30,40,50]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''


'''a=[10,20,30,40,50]
for i in a:
    print(i)
print(type(a))
print(type(i))'''


'''a=[10,20,20,40,50]
for i in a:
    print(i,end="")'''


'''a={3,4,5,6,7,8}
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''d={"year":2026,"month":5,"date":7}
for i in d:
    print(i)
for i in d.keys():
    print(i)
    print(type(d))
    print(type(i))
for i in d.values():
    print(i)
    print(type(d))
    print(type(i))
for i in d.items():
    print(i)
    print(type(d))
    print(type(i))'''

'''d={"year":2026,"month":5,"date":7}
for i in d:
    print(i)
    print(type(a))
    print(type(i))
for i in d.keys():
    print(i)
    print(type(d))
    print(type(i))
for i in d.values():
    print(i)
    print(type(d))
    print(type(i))
for i in d.items():
    print(i)
    print(type(d))
    print(type(i))'''


'''a="codegnan"
for i in a:
    print(i,end="")
    print(type(a))
    print(type(i))'''


'''a=["apple","banana","mango"]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

#main advantage of for
'''a=[3,4.5,"smily",3+4j,True,False]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

# task
# my code
'''a=["codeganan","python","course"]
for i in a:
    print([i.upper()],end=" ")'''


#by mam
'''a=["codegnan","python","course"]
b=str(a).upper()
print(b)'''


'''a=["codegnan","python","course"]
b=str(a)
c=b.upper()
print(c)'''


'''a=["codeganan","python","course"]
b=[]
for i in a:
    b.append(i.upper())
print(b)'''





## while loop
'''a=10
while a<1:
    print("true")'''


'''a=20
while a>1:
    print(a)'''


'''a=20
while a>1:
    print("true")'''


'''a=20
while a>1:
    print(a)
    a=a-1'''


'''a=30
while a>1:
    a=a-1
    print(a)'''



'''a=20
while a>4:
    a=a-1  #last statement prints
print(a)'''



'''a=10
while a>1:
    print(a)
    a+=1'''


'''a=1
while a<10:
    print(a)
    a+=1'''


'''a=10
while a>1:
    print(a)
    a-=1'''


#voting 
'''while True:
    age=int(input("enter persons age"))
    if age>=18:
        print("they are eligible for vote")
    else:
        print("they are not eligible")'''

#even or odd
'''while True:
    num=int(input("enter the number"))
    if num%2==0:
        print("even")
    else:
        print("odd")'''

#leap year
'''while True:
    year=int(input("enter the year"))
    if year%4==0:
        print("it is leap year")
    else:
        print("not leap year")'''



#range
'''for i in range(10):
    print(i)'''


'''for i in range(1,15):
    print(i)'''


'''for i in range(1,16):
    print(i)'''


'''for i in range(5,26):
    print(i)'''

#tasks
'''for i in range(2,20,2):
    print(i)'''


'''for i in range(0,28,3):
    print(i)'''


'''for i in range(5,46,5):
    print(i)'''


#student marks task
# by me
'''while True:
    a=int(input("enter the number"))
    if a in range(91,102):
        print("grade a")
    if a in range(81,92):
        print("grade b")
    if a in range(71,82):
        print("grade c")
    if a in range(50,72):
        print("grade d")
    if a in range(0,50):
        print("false")'''


#by mam
'''while True:
    a=int(input("enter the number"))
    if a in range(91,102):
        print("grade a")
    elif a in range(81,92):
        print("grade b")
    elif a in range(71,82):
        print("grade c")
    elif a in range(50,72):
        print("grade d")
    elif a in range(0,50):
        print("false")'''


#by using for loops
        
'''while True:
    a=int(input("enter the number"))
    for a in range(91,102):
        print("grade a")
    for a in range(81,92):
        print("grade b")
    for a in range(71,82):
        print("grade c")
    for a in range(50,72):
        print("grade d")
    for a in range(0,50):
        print("false")'''

#break
'''a=30
while a>5:
    print(a)
    a=a-1
    if a==15:
        break'''


'''a=30
while a>5:
    a=a-1
    if a==15:
        break
    print(a)'''


'''for i in range(19):
    print(i)
    if i==10:
        break'''


'''for i in range(20):
    if i==10:
        break
    print(i)'''


'''a="python"
if i in a:
    if i==h:
        break
    print(i)'''  # erroer


'''a="python"
for i in a:
    if i=="h":
        break
    print(i)'''

#continue
'''a=20
while a>1:
    print(a)  # doesnot skip a value
    a=a-1
    if a==10:
        continue'''


'''a=20
while a>1:
    a=a-1
    if a==10:
        continue
    print(a)'''



'''for i in range (15):
    if i==11:
        continue
    print(i)'''



'''a="python"
for i in a:
    if i=="t":
        continue
    print(i)'''


#pass
'''a=10
while a>1:
    print(a)
    a=a-1
    if a==5:
        pass'''

'''for i in range(5):
    if i==2:
        pass
    print(i)'''


        
