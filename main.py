'''1 for stone -1 for paper 0 for scissor'''
import random
computer= random.choice([1, 0 ,-1])
youstr=input("enter your choice:")
youDict={"s":1 ,"p":-1 ,"c":0}
reverseDict={1:"stone" , -1:"paper", 0:"scissor"}
you= youDict[youstr]
print( f"you choose {reverseDict[you]}\n computer choose: {reverseDict[computer]}")
if(computer==you):
    print("its withdraw")
else:
    if(computer==1 and you==0):
        print("you lose")
    elif( computer==1 and you==-1):
        print("you win")
    elif( computer==-1 and you==1):
        print("you lose")  
    elif( computer==-1 and you==0):
        print("you win")  
    elif( computer==0 and you==1):
           print("you win")  
    elif( computer==0 and you==-1):
           print("you lose")  
    else:
           print("something is error")  
          


   
 