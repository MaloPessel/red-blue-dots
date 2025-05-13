class elt():
    def __init__(self,val,refsuiv):
        self.valeur=val
        self.suivant=refsuiv

class Pile():
    def __init__(self):
        self.premier=None

    def est_vide(self):
        if self.premier== None:
            return True
        return None

    def nb_elts(self):
        if self.est_vide()==True:
            return 0
        else:
            nb=1
            elt=self.premier
            while elt.suivant != None:
                nb+=1
                elt=elt.suivant
            return nb
    def nb_premier(self):
        x = self.premier
        return x.valeur

    def empiler(self,val):
        p=self.premier
        new=elt(val,None)
        self.premier=new
        new.suivant=p
    """
        new=elt(val,self.premier)
        self.premier=new
    """
    def depiler(self):
        if self.est_vide():
            return None
        else:
            v=self.premier.valeur
            self.premier=self.premier.suivant
            return v


    def afficheroui(self):
        if self.est_vide()==True:
            print("c'est vide")
        else:
            x= self.premier
            print(x.valeur, end=" ")
            while x.suivant!=None:
                x=x.suivant
                print('->',x.valeur, end=' ')
            print()


test=Pile()
test.empiler(2)
test.depiler()
test.afficheroui()
test.nb_elts()
