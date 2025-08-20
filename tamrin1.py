import numpy as np
l1=np.zeros((10,2))
l2=np.zeros(10)

for  i in range(10):
    n=int(input())
    
    l1[i,0]=int(n)
    
    for j in range(1,int(l1[i,0]+1)):
        m=0
        if l1[i,0]%j==0:
            for p in range(1,j+1):
                if j%p==0:
                        m+=1
            if m==2:
                l1[i,1]+=1

maxl1=l1.max(axis=0);
for n in range(10):
    l3=int(l1[n,1])
    if (maxl1[1]==l3):
        l2[n]=int(l1[n,0])
        

print(int(l2.max()),int(maxl1[1]))

