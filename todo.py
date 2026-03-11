print('''-----> TODO LIST LAADLE''')
empty=[]
while True:
    print('''
    1. ADD TASK
    2. SHOW TASKS
    3. DELETE
    4.EXIT''')
    task=input('\nHERE:')
    if task=='1':
        a=input("ENTER UR TASK:")
        empty.append(a)
        print("ADDED DONE")
    elif task=='2':
        if len(empty)>=1:
            for i,j in enumerate(empty,start=1):
                print(i,'->',j)
            print("ALL TASKS SHOWN")
        else:
            print('LIST IS EMPTY')
    elif task=='3':
        if len(empty)>=1:
            k=int(input("WHICH TASK YOU WANT TO DELETE, eg-'1 or 2' "))
            empty.pop(k-1)
            print("DELETED")
        else:
            print('LIST EMPTY')
    elif task=='4':
        print("EXISTED SUCCESSFULLY")
        break
        

    else:
        print("TRY AGAIN")
