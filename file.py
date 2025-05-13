class Elts():
    def  __init__(self,val,suiv=None):
        self.val=val
        self.suiv=suiv
class File():
    def __init__(self):
        self.tete=None
        self.queue=None
    def est_vide(self):
            if self.tete==None:
                return True
            return False
    def ajouter(self,v):
            elt=Elts(v,None)
            if self.tete==None:
                self.tete=elt
            else:
                self.queue.suiv=elt
            self.queue=elt
    def nb_elts(self):
            x=self.tete
            i=1
            while x.suiv!=None:
                x=x.suiv
                i+=1
            return i

    def nb_premier(self):
        x = self.tete
        if x is None:
            return None
        else:
            return x.val


    def retirer(self):
        if self.est_vide():
            raise IndexError("Retirer sur une file vide")
        v=self.tete.val
        self.tete=self.tete.suiv
        if self.tete is None:
            self.queue=None
        return v

    def montrer(self):
        if self.est_vide():
            print("La pile est vide")
        else:
            x=self.tete
            if x.val==1:
                x=="bleu"
            else:
                x=="rouge"
            print(x.val,end=' ')
            while x.suiv!=None:
                x=x.suiv
                print('-',x.val,end=' ')
            print()

