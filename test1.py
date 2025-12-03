#print ('Hello, World!')


#1) Variables et types de données
#📝 Exercices

#Crée une variable age contenant ton âge.

#Crée une variable ville contenant ta ville.

#Crée deux variables a = 10 et b = 3, puis affiche leur somme.
 
"""age = 29
ville = "Antananarivo"
a = 10
b = 3
c = a + b
print (c)"""


#2. Les opérations
#📝 Exercices

#Calcule la surface d’un rectangle : largeur 7, hauteur 3.

#Trouve le reste de la division de 25 par 4.

#Calcule 2 puissance 8.
"""largeur = 7
hauteur = 3
surface= largeur * hauteur
print (surface)

reste= 25%4
print (reste)"""



#3. Les chaînes de caractères
#Exercices

#Stocke ton prénom puis affiche sa longueur.

#Transforme une phrase en majuscules.

#Affiche la première et la dernière lettre d'un mot.

"""Prénom = "Fanojotiana"
print(len(Prénom))

phrase = "Bonjour les amis"
print(phrase.upper())

mot = "Python"
print(mot[0])
print(mot[-1])"""


#4. Les conditions (if / elif / else)
#📝 Exercices

#Demande un nombre à l’utilisateur et indique s’il est positif ou négatif.

#Demande un âge et affiche :

#« enfant » (< 12)

#« ado » (12–17)

#« adulte » (18+)

#Vérifie si un nombre est pair.

"""nombre =int(input("Entrez un nombre: "))
if nombre >= 0:
    print("Le nombre est positif")
else:
    print("Le nombre est négatif")

age = int(input("Entrez votre âge: "))
if age < 12:
    print("enfant")
elif age >= 12 and age <= 17:
    print("ado") 
else:
    print("adulte")

nombre_pair = int(input('Entrez un nombre: '))
if nombre_pair % 2 == 0:
    print('Le nombre est pair')
else:
    print('Le nombre est impair')"""

#5. Les boucles (for / while)

"""for chiffre in range (1,11):
    print (chiffre)

for nombre_pair in range (0,20):
    if nombre_pair % 2 ==0:
     print (nombre_pair)


for i in range(10, -1, -1):
    print(i)

    i = 10           # on commence à 10
while i >= 0:    # tant que i est supérieur ou égal à 0
    print(i)     # on affiche i
    i -= 1 """



#6. Les listes
#📝 Exercices

#Crée une liste de 5 prénoms.

#Ajoute un 6ᵉ prénom.

#Supprime le premier élément.

#Affiche chaque élément avec une boucle.

"""prénoms = ["Alice", "Bob", "Charlie", "David", "Eva"]
prénoms.append('Frank')
print(prénoms)
prénoms.remove(prénoms[0])
print(prénoms)

for prénom in prénoms:
    print(prénom)"""

# 7. Les dictionnaires
#📝 Exercices

#Crée un dictionnaire pour représenter un animal (nom, espèce, âge).

#Ajoute une clé poids.

#Affiche toutes les clés et valeurs.

"""dico = {"nom": "Luna", "espèce": "Chien", "âge": 4}
dico["poids"] = 20
for clé, valeur in dico.items():
    print(clé + " : " + str(valeur))"""


#8. Les fonctions
#def bonjour(nom):
#print("Bonjour, " + nom +  "!")
#bonjour("Alice")

#Exercices

#Crée une fonction qui retourne la somme de deux nombres.

#Crée une fonction qui dit si un nombre est pair ou impair.

#Crée une fonction aire_cercle(r).
"""def somme(a, b):
    return a + b

def pair_ou_impair(nombre):
    
    if nombre % 2 == 0:
        return "pair"
    else:
        return "impair"
def aire_cercle(r):
    pi = 3.14159
    return pi * r * r

try: x = int(input("Entrez le premier nombre: "))
except ValueError:
    print("Veuillez entrer un nombre valide.")

    #📘 12. Projet final (révision complète)
#➤ Mini-projet : Gestionnaire de tâches

#Créer un programme qui :
#✔ Ajoute une tâche
#✔ Affiche toutes les tâches
#✔ Supprime une tâche
#✔ Sauvegarde dans un fichier"""

#Quizz

"""questions = [
    ["Python est un langage de programmation ?", "Oui"],
    ["2 + 2 = 4 ?", "Oui"],
    ["Python commence toujours par une majuscule ?", "Non"],
    ["On peut afficher du texte avec print() ?", "Oui"],
    ["Les listes peuvent contenir plusieurs éléments ?", "Oui"],
    ["On peut utiliser # pour écrire un commentaire ?", "Oui"],
    ["Python est uniquement pour créer des jeux ?", "Non"],
    ["On peut créer une variable sans la déclarer ?", "Oui"],
    ["La fonction len() donne la longueur d’une liste ?", "Oui"],
]

score = 0 


for q in questions:
    print(q[0])  
    reponse = input("Réponse (Oui/Non) : ")  
    if reponse.capitalize() == q[1]: 
        print("Correct !")
        score += 1
    else:
        print("Faux ! La bonne réponse est :", q[1])


print("Votre score :", score, "/", len(questions))"""

#1. Générateur de mot de passe simple

#📌 L’utilisateur choisit la longueur, et le programme génère un mot de passe aléatoire.

#Fonctionnalités :

#Demander la longueur du mot de passe.

#Utiliser lettres + chiffres.

#Afficher le résultat.
"""import random
import string
longueur = int(input("Entrez la longueur du mot de passe souhaitée : "))

caracteres = string.ascii_letters + string.digits
mot_de_passe = ""

for i in range(longueur):
    mot_de_passe += random.choice(caracteres)
print('Mot de passe généré :', mot_de_passe)"""

#POO

"""class Voiture:
   marque = "Lamborghini"
   couleur = "Rouge"

voiture_01 = Voiture()
voiture_02 = Voiture()
   
print(voiture_01.marque)
print(voiture_02.marque)

Voiture.marque = "Ferrari"
print(voiture_01.marque)
print(voiture_02.marque)

voiture_01.marque = "Porsche"
voiture_02.marque = "Hyundai"

print(Voiture.marque)
print(voiture_01.marque)
print(voiture_02.marque) """

#Initialisation d'instance
"""class Voiture:
    voitures_crees = 0
    def __init__(self, marque):
        Voiture.voitures_crees += 1
        self.marque = marque
voiture_01= Voiture("Lamborghini")
voiture_02= Voiture("Porsche")
print(Voiture.voitures_crees)"""



class Animal:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def infos(self):
        print(f"Animal : {self.nom}, Âge : {self.age} ans")

    def parler(self):
        print(f"{self.nom} aboie!")
chien = Animal("Rex", 5)
chien.infos()
chien.parler()









 

    

