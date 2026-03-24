print("welcome to my computer quiz  ")

score=0
s=0

playing = input("Do you want to play? ") 



if playing == "yes" :

    print("yes let's play   ") 

else:
    print("no sorry ")

play = input( " do u want to enjoy  ")

if play.lower() == "ok" : 
 print ("yes this is what i want !")

else:
   print("score ",score )

for i  in range (10):
   print("on gagne 10 : ",score +1)

s+=i
print("la somme c'est : ",s)

name= input("entrer le nom de utilisateur ")

if name.upper() == "anas":
   print("le nom d'itilisateur est coorect :",name)
else :
   print("non")
   