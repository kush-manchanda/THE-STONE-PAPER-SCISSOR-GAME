# THE STONE,PAPER,SCISSOR GAME
# import random
# '''1 for stone
# -1 for paper
# 0 for cissor'''
# computer=random.choice([-1,0,1])
# youstr=input("Enter Your Choice:")
# youdict={"s":1,"p":-1,"c":0}
# reversedict={1:"Stone",-1:"Paper",0:"Cissor"}
# you=youdict[youstr]
# print(f"You chose {reversedict[you]}\nComputer chose {reversedict[computer]}")
# if(computer==you):
#     print("Its a draw")
# else:
#     if(computer==-1 and you==0): 
#         print("You Win!")
#     elif(computer==-1 and you==1): 
#         print("You Lose!")
#     elif(computer==1 and you==0): 
#         print("You Lose!")
#     elif(computer==1 and you==-1): 
#         print("You Win!")
#     elif(computer==0 and you==-1): 
#         print("You Lose!")
#     elif(computer==0 and you==1): 
#         print("You Win!")
#     else:
#         print("Something Went Wrong")

# Shortened Version
# import random
# '''1 for stone
# -1 for paper
# 0 for cissor'''
# computer=random.choice([-1,0,1])
# youstr=input("Enter Your Choice:")
# youdict={"s":1,"p":-1,"c":0}
# reversedict={1:"Stone",-1:"Paper",0:"Cissor"}
# you=youdict[youstr]
# print(f"You chose {reversedict[you]}\nComputer chose {reversedict[computer]}")
# if(computer==you):
#     print("Its a draw")
# else:
#     if((computer-you)==-1 or (computer-you)==2):
#         print("You Win!")
#     elif((computer-you)==1 or (computer-you)==-2):
#         print("You Lose!")
#     else:
#         print("Something Went Wrong")

        
  