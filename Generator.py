from random import*
from file import*

def random():
    m = randint(1,2)
    return m

def creat(file,oui):
    for x in range(oui):
        file.ajouter(random())
    file.montrer()

def premier(file):
    x=file.tete
    print(x.val)

def couleurs(file):
    x=file.tete
    if x.val == 1:
        return "bleu"
    else:
        return "rouge"