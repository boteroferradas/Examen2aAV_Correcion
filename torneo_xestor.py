from torneo import Torneo
from equipo import Equipo
class TorneoXestor:
    def __init__(self,nomeTorneo,numEquipos, listaNomeEquipos):
        self.torneo = Torneo(nomeTorneo,numEquipos)
        for nomeEquipo in listaNomeEquipos:
            self.torneo.add_equipo(Equipo(nomeEquipo))

    def buclePrincipal(self):
        opcion = 0
        while (opcion !=5):
            self.mostrar_menu()
            opcion  =  int(input ("Elixe unha opcion"))
            match (opcion):
                case 1:
                    encontro_resultado = input("Escribe o reesultado do encontro")
                    self.torneo.rexistrar_encontro(encontro_resultado)
                case 2:
                    equiposOrdeados= self.torneo.get_clasificacion()
                    for equipo,i in enumerate(equiposOrdeados):
                            print(f"{i+1}º clasificado: {equipo.nome}, {equipo.getPuntos()}")
                case 3:
                    nome_equipo=input("Escribe o nome do equipo")
                    for equipo in self.torneo.get_equipo(nome_equipo):
                        if equipo.getNome()==nome_equipo:
                            print(equipo)
                            break
                case 4:
                    print("Os equipos participantes son "+ str(len(self.torneo.get_equipo())))
                    for equipo in self.torneo.get_equipo():
                        print(f"O número de partidos de {equipo.getNome()} é {equipo.getPartidos_xogados()}")


    def mostrar_menu(self):
        print("1.Rexistrar resultado")
        print("2.Mostrar clasificacion")
        print("3.Consultar equipo")
        print("4.Estadisticas do torneo")
        print("5.Sair")


if __name__ =="__main__":
    t = TorneoXestor("Campionato Castelao",4,["Juan","Pepe","Lucía","Dani"])
    t.buclePrincipal()