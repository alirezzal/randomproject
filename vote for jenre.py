import numpy as np
import pandas as pd


jadval=["Horror", "Romance", "Comedy", "History" , "Adventure" , "Action"]
vote = [0,0,0,0,0,0]
i=int(input())
for j in range(i):
    shit=input()
    Shit=shit.split(" ")
    for n in range (1,4):
        if Shit[n] in jadval :
            shomarevote=jadval.index(Shit[n])
            vote[shomarevote]+=1

janrejadval =pd.DataFrame({"jenre":["Horror", "Romance", "Comedy", "History" , "Adventure" , "Action"]
                           ,"vote": vote})
jadvalsorted=janrejadval.sort_values(by =["vote","jenre"],ascending=[False,True]).reset_index(drop=True)


for l in range(6):

    print("{0} : {1}".format(jadvalsorted["jenre"][l],jadvalsorted["vote"][l]))
#hossein Horror Romance Comedy
#mohsen Horror Action Comedy
#mina Adventure Action History
#sajjad Romance History Action
