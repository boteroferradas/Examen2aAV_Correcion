class Torneo:

    def __init__(self, nome, num_max_equipos):
        self.__nome = nome
        self.__equipos = []
        self.__num_max_equipos = num_max_equipos

    @property
    def nome(self):

        return self.__nome

    def get_equipo(self, nome):
        for equipo in self.__equipos:
            if equipo.nome == nome:
                return equipo
        return None

    def add_equipo(self, equipo):
        if len(self.__equipos) < self.__num_max_equipos:
            if not equipo in self.__equipos:
                self.__equipos.append(equipo)
                return len(self.__equipos) - 1
            else:
                return -1
        else:
            return -1

    def rexistrar_encontro(self, encontro_resultado):
        encontro, resultado = encontro_resultado.split()
        nome_local, nome, puntos = encontro.split('-')
        nome_visitante, nome, puntos = encontro.split('-')
        r_local, r_visitante = resultado.split('-')
        local = self.get_equipo(nome_local)
        visitante = self.get_equipo(nome_visitante)
        print("local" + local.nome)
        print(visitante.nome)

        if local is not None or visitante is not None:
            if int(r_local) > int(r_visitante):
                local.add_victoria()
                visitante.add_derrota()

            elif int(r_local) < int(r_visitante):
                local.add_derrota()
                visitante.add_victoria()

            else:
                local.add_empate()
                visitante.add_empate()
        else:
            raise ValueError('bro')

    def numero_equipos(self):
        return len(self.__equipos)

    def get_clasificacion(self):
        laux = self.__equipos[:]
        lClasificacion = []
        while (len(laux) > 1):
            ind_max = 0
            for i in range(len(laux) - 1):
                if laux[ind_max].getPuntos() < laux[i + 1].getPuntos():
                    ind_max = i + 1
            lClasificacion.append(laux.pop(ind_max))
        lClasificacion.append(laux[0])
        return lClasificacion

    def importar_resultados_ficheiro(self, ruta):
        '''Importa os resultados dos enfromtamentos do torneo dende o metodo "rexistrar_encontro".

        Abrimos ficheiro, leemos liña a liña. Rexistramos o resultado do encontro chamando o metodo
        "rexistrar_resultado".

        :param ruta:
        :return:
        '''

        ficheiro = open(ruta, "r")
        for linha in ficheiro:
            self.rexistrar_encontro(linha)
        ficheiro.close()

    def importar_resultados_ficheiro2(self, ruta):
        '''Importa os resultados dos enfromtamentos do torneo dende o metodo "rexistrar_encontro".

        Abrimos ficheiro, leemos liña a liña. Rexistramos o resultado do encontro chamando o metodo
        "rexistrar_resultado".

        :param ruta:
        :return:
        '''

        ficheiro = open(ruta, "r")
        for linha in ficheiro:
            espazo1 = linha.index(" ")
            espazo2 = linha.index(__sub=" ", espazo1+1)
            local = linha[:espazo1]
            visitante = linha [espazo1:espazo2]
            resultado = linha [espazo2+1:-1]
            rlocal, rVisitante = resultado.split("-")
            self.rexistrar_encontro(f"{local}-{visitante} {rLocal}-{rVisitante}")
            print(espazo1, espazo2)

        ficheiro.close()

if __name__ == "__main__":
    t = Torneo("Campionato Castelao", 4, )
    t.rexistrar_encontro("Juan-Pedro 13-0")