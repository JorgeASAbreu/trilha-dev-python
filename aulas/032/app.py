# Herança de classes

class Animal: #classes pai
    def passear(self):
        print("passear")

#classes filhas

class Cachorro(Animal):
    def latir(self):
        print("au!, au!")

class Gato(Animal):
    def miar(self): # funções dentro da sub classe herdam atribuitos também da classe principal
        print("miau!")

#DRY - Não repitra vc mesmo

caramelo1 = Cachorro() # objeto
caramelo1.passear() # instancia da classe principal, herança
caramelo1.latir() # instancia da propria classe filha cachorro

xanin = Gato() # objeto
xanin.passear() # instancia da classe principal, herança
xanin.miar() # instancia da propria classe filha gato