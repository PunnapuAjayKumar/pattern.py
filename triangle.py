
#-----------------------------right angle triangle--------------------------------------------------------
n=6
for r in range(n):
    for c in range(r+1):
        print('*',end=' ')
    print()


for r in range(n):
    for c in range(r+1):
        print(c,end=' ')
    print()


for r in range(n):
    for c in range(r+1):
        print(r,end=' ')
    print()

#------------------------------------------reverse right angle triangle----------------------------------------

n=5
for r in range(n):
    for c in range(1*r+1):
        print('',end='')
    for k in range(n-r-1):
        print('*',end=' ')

    print()





#-----------------------------------------equilateral triangle-------------------------------------------------

n=5

for r in range(n):
    for c in range(n-r-1):
        print('',end=' ')

    for k in range(1*r+1):
        print('*',end=' ')

    print()

#------------------------------------reverse equilateral triangle-----------------------------------------------
n=5

for r in range(n):
    for c in range(1*r+1):
        print('',end=' ')
    for k in range(n-r-1):
        print('*',end=" ")

    print()
#---------------------------------------diamond equilateral triangle-----------------------------------------------


n=5

for r in range(n):
    for c in range(n-r-1):
        print('',end=' ')
    for k in range(r+1):
        print('*',end=' ')
    print()    
for r in range(n):
    for c in range(r+1):
        print('',end=' ')
    for k in range(n-r-1):
        print('*',end=' ')

    print()


#------------------------------------hallow equilateral triangle-----------------------------------------------
n=5
for r in range(n):
    for c in range(n-r-1):
    
        print('',end=' ')
    for k in range(r+1):
        if k == 0 or k == r or r == n-1:
            print('*',end=' ')
        else:
            print(' ',end=' ')
        
    print()


#-----------------------------------reverse hallow equilateral triangle----------------------------------------
n=5
for r in range(n):
    for c in range(r):
        print('',end=' ')
    for k in range(n-r):
        if r==0 or k==0 or k==n-r-1:

            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()


#-----------------------------------------diamond hallow equilateral triangle-------------------------------------

n=5
for r in range(n):
    for s in range(n-r-1):
        print('',end=' ')
    for c in range(r+1):
        if c==0 or r==c :
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

for r in range(n):
    for c in range(r):
        print('',end=' ')
    for s in range(n-r):
        if s==0 or s==n-r-1:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

             









