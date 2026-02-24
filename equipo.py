class Equipo:
    def __init__(self,nome):
        self.__nome = nome
        self.__ganados = 0
        self.__perdidos = 0
        self.__empatados = 0

    def getNome(self):
        return self.__nome

    def getPerdidos(self):
        return self.__perdidos

    def getGanados(self):
        return self.__ganados

    def getEmpatados(self):
        return self.__empatados

    def add_victoria(self):
        self.__ganados +=1

    def add_derrota(self):
        self.__perdidos += 1

    def add_empate(self):
        self.__empatados += 1

    def getPuntos(self):
        puntos= self.__ganados*3+self.__empatados
        return puntos

    def getPartidos_xogados(self):
        partidos= self.__ganados+self.__empatados+self.__perdidos
        return partidos

    def __str__(self):
        cadeaPunto = self.__nome+" -E:"+self.__ganados + " -E:" + self.__empatados + " -E:" + self.__perdidos
        return cadeaPunto