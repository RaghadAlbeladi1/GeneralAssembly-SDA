#ngredients check:           
# Flour? ✔ / ✘
 #Sugar? ✔ / ✘
 #Baking powder? ✔ / ✘
 #Milk? ✔ / ✘
# Egg? ✔ / ✘
 #Butter? ✔ / ✘
 #Salt? ✔ / ✘
#f any ✘ → Stop ("Missing ingredient": )
#code in python-------------------------------------
def ingredientcheck ():
     ingredient = input ("enter ingredient: ")
     ingredient.lower()
     ingredientNeed =["Flour","Sugar","Baking powder", "Milk" ,"Egg","Butter","Salt"]
if ingredient in ingredientNeed 
     print ("complete")
else:
     print ("missing ingredient")

