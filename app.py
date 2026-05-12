class Carro:
    def __init__(self,modelo,ano,cor,chassi):
        self._modelo=modelo
        self.ano=ano
        self.cor=cor
        self.__chassi=chassi 
        self.km=0

    def get_chassi(self):
        print(self.__chassi)

    def set_chassi(self,novo_chassi):
        self.__chassi=novo_chassi

    def get_modelo(self):
        print(self._modelo)

    def set_modelo(self,novo_modelo):
        self._modelo=novo_modelo

volkswagen=Carro("Jetta","1995","branco","8G536072")

volkswagen.get_chassi()
print(volkswagen.ano)
print(volkswagen.cor)
print(volkswagen.km)
volkswagen.set_chassi("8H838437")
volkswagen.get_chassi()

print(volkswagen._modelo)
volkswagen._modelo="Virtus"
volkswagen.get_chassi()
print(volkswagen._modelo)
volkswagen._modelo="Sedan"
volkswagen.get_chassi()

