Bon commençons bien en disant que je n'ai jamais fait de python de ma vie, 
bien sur j'ai pu explorer nombre de concept en C, C++ ou bien encore quelque languages mais ça sera une première pour vous et je l'espere pour toi aussi je vais faire un petit resume de ce que je trouve pertinant facile ou au contraire compliqué avec python et je vous laisse vous faire votre propre avis.
Sur ce assez parler commençons : 

    Comme toujour un peu de contexte comme chaque language, language de programmation dev par Guido van Rossum dans les 90s,
    Python serait crée pour etre facile a lire et a comprendre,
    on y trouve plusieurs point interresants dans les quel python est bon nottament : 
        Data analysis & visualization
        Artificial intelligence (AI)
        Machine learning (ML)
        Web development
        ...

        -- Chapter 1 --

Les python files sont des .py 

    -- 01 et 02 -- 
(voir hello world) assez simple si vous avez deja fait le minimum en  programmations

    -- 03 Pattern --

Ici on nous explique que l'on peut composer plusieur print a la suite et on nous pose le probleme de afficher ça 
            1
            2 3
            4 5 6
            7 8 9 10

    -- 04 initials --
On nous explique les commentaire avec les # (pour etre plus simple vous faites ctrl + ? en selectionnant ce qu'il faut en commentaire)

il nous demande de realiser un prgm qui s'apelle  initials.py : 
For example, if your name is Dua Lipa, your initials would be D and L, and your block letters would look like this:
                        DDDD   L
                        D   D  L
                        D   D  L
                        D   D  L
                        D   D  L
                        D   D  L
                        DDDD   LLLLL

    -- 05 Snail Mail --
Ici un petit recap de ce qui a etait vue avant en faisant un gros print dans letter.py qui demande 

Today's date.
How you are feeling right now.
What you want to accomplish by learning to code.
A message to your older, wiser, and programmer self.
Your favorite emoji to spice things up!

        -- Chapter 2 --

    -- 06 Data Types --
Ici on nous apprend l'assignement de valeur dans des variables : 
Donc deja comment ecrire une variables avec des _ lettre et chiffre etc ...
le = qui est l'assignation de valeur
Petit rappel pour ceux qui dormer en cours comme moi :

# Data Types

## Integer

An integer, or int, is a whole number. It has no decimal point and contains the number 0, positive and negative counting numbers. If we were counting the number of people on the bus or the number of jellybeans in a jar, we would use an integer.

year = 2023
age = 32

## Float

A floating-point number, or a float, is a decimal number. It can be used to represent fractions or precise measurements. If we were measuring the length and width of the couch, calculating the test score percentage, or storing a baseball player’s batting average, we would use a float instead of an int.

pi = 3.14159
meal_cost = 12.99

## String

A string, or str, is used for storing text. Strings are wrapped in double quotes " " or single quotes ' '.

message = "good nite"
username = '@snoopdogg'

When we did printing in the first chapter, we printed a string data type.

## Boolean

A Boolean data type, or bool, stores a value that can only be either true or false. In Python, it's capitalized True or False. It's named after the British mathematician George Boole (1815-1864).

late_to_class = False
cranky = True

    -- 07 Temperature --

Alors dans ce chapitre on voit les operateurs de calculs present dans tout languages, 
+Ajout -Soustraction *Multiplication /Division. On nous demande de realiser dans un fichier temperature.py une conversion de Fahrenheit (°F) en Celsius (°C).
La formule es donc :  
                (Fahrenheit-32)
    Celsius= -----------------
                    1.8
selon Wikipedia : Pour convertir en degrés Celsius une température donnée en degrés Fahrenheit, il convient de soustraire 32 et de diviser le nombre ainsi obtenu par 1,8 (9/5 = 1,8).

    -- 08 BMI --
Un operateur pas facile a comprendre est le modulo qui permet arondir un chiffre mais qui en code n'est pas facile a utiliser, 
score = 5 % 3       # score is 2
score = 5 % 2       # score is now 1
score = 5 % 1       # score is now 0

les exposants sont nouveau pour moi, on peut alors utiliser les au carre ou encore au cube voir plus, 
python utilise la notation ** = au carré *** = au cube etc ...

On nous demande alors de recrée le body mass index (BMI) : Take an individual's weight (mass) in kilograms and dividing it by their height in meters, squared.

              mass
    bmi = --------------
              height2

    -- 09 Pythagorean Theorem --

Dans ce chapitre on nous apprend a recupere l'input user avec la fonction input (oui on es facilité par rapport au readline du C) on nous apprend par ailleurs les cast car vue que l'on ne declare pas de type quand on crée une variable avec une fonction pour la fonction input (qui renvoie un string) on doit caster si l'on veut rentrer un chiffre.

Pour Exercice on nous demande de recrée la theoreme de pythagore donc on rappelle encore une fois pour ceux qui dormer en cours comme moi, pythagore = trouver la droite la plus longue d'un triangle, 
    C = √a2 + b2
C étant le coté le plus long.
Create a hypotenuse.py program that asks the user for two numbers, a and b, and then calculates the hypotenuse c.

    -- 10 Currency --
Ici petit exercie de conversion moneataire en
    🇨🇴 Colombian pesos
    🇵🇪 Peruvian soles
    🇧🇷 Brazilian reais