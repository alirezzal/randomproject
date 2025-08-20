##  tamrin jadval world cup   ##
import numpy as np
import pandas as pd
natije = np.zeros((6,3))
nnatije=0
for i in range(6):
    Natije=input()
    NAAA=Natije.split("-")
    Natije= str(NAAA[0]+NAAA[1])
    natije[i,0] = Natije
natije[0,1] =natije[1,1]=natije[2,1]=0
natije[0,2] =natije[3,1]=natije[4,1]=2
natije[2,2] =natije[4,2]=natije[5,1]=1
natije[1,2] =natije[3,2]=natije[5,2]=3

teamiran=teammrroco=teamportiqual=teamspain=np.zeros(5)
for u in [0,1,2]:
    nnatije , team1 ,team2 ,team= str(natije[u,0]),natije[u,1],natije[u,2],0
    if (team==int(team2)):
        nnatije=str(nnatije[1],nnatije[0])
    if nnatije[0]==nnatije[1] :
        Team=np.array([0,0,1,1,0])
    elif nnatije[0]>nnatije[1] :
        Team=np.array([1,0,0,3,int(nnatije[0])-int(nnatije[1])])
    else :
        Team=np.array([0,1,0,0,int(nnatije[0])-int(nnatije[1])])
    teamiran+= Team

for j in [2,4,5]:
    match , team1 ,team2 , team=str(natije[j,0]),natije[j,1],natije[j,2],1
    if (team==team2):
        nnatije=[match[1],match[0]]
    if nnatije[0]==nnatije[1] :
        Team1=np.array([0,0,1,1,0])
    elif nnatije[0]>nnatije[1] :
        Team1=np.array([1,0,0,3,int(nnatije[0])-int(nnatije[1])])
    else :
        Team1=np.array([0,1,0,0,int(nnatije[0])-int(nnatije[1])])
    teammrroco= Team1

for k in [0,3,4]:
    
    match , team1 ,team2 , team = str(natije[k,0]),natije[k,1],natije[k,2],2
    if (team==team2):
        nnatije=[match[1],match[0]]
    if nnatije[0]==nnatije[1] :
        Team2=np.array([0,0,1,1,int(nnatije[0])-int(nnatije[1])])
    elif nnatije[0]>nnatije[1] :
        Team2=np.array([1,0,0,3,int(nnatije[0])-int(natije[1])])
    else :
        Team2=np.array([0,1,0,0,int(nnatije[0])-int(natije[1])])
    teamspain+= Team2
for l in [1,3,5]:
    match , team1 ,team2 , team = str(natije[l,0]),natije[l,1],natije[l,2],3
    if (team==team2):
        nnatije=[match[1],match[0]]
    if nnatije[0]==nnatije[1] :
        Team3=np.array([0,0,1,1,int(nnatije[0])-int(nnatije[1])])
    elif nnatije[0]>nnatije[1] :
        Team3=np.array([1,0,0,3,int(nnatije[0])-int(nnatije[1])])
    else :
        Team3=np.array([0,1,0,0,int(nnatije[0])-int(nnatije[1])])
    teamportiqual=Team3

jadval=pd.DataFrame({"Name":["Iran","Morocco","Portugal","Spain"],"win":[teamiran[0],teammrroco[0],teamportiqual[0],teamspain[0]],
                     "loss":[teamiran[1],teammrroco[1],teamportiqual[1],teamspain[1]],
                     "draw":[teamiran[2],teammrroco[2],teamportiqual[2],teamspain[2]],
                     "point":[teamiran[3],teammrroco[3],teamportiqual[3],teamspain[3]],
                     "goaldifference":[teamiran[4],teammrroco[4],teamportiqual[4],teamspain[4]]},index=["Iran","Morocco","Portugal","Spain"])

sortedjadval=jadval.sort_values(by=["point","goaldifference","Name"], ascending=[False,False,True]).reset_index(drop=True)
for l in range(6):

    print("{0} : {1}".format(jadvalsorted["jenre"][l],jadvalsorted["vote"][l]))

