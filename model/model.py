import networkx as nx
from database.dao import DAO
from model.magazzino import Magazzino
from model.rotta import Rotta


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()
        self._magazzini = DAO.read_magazzini()
        self._rotte = DAO.read_rotta()
        self._idMap = {}
        # completo dizionario idmap
        for magazzino in self._magazzini:
            self._idMap[magazzino.id] = magazzino

        self._best_path = []
        self._best_weight = None

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        self.G.clear() #pulisco il grafo

        for rotta in self._rotte:
            if rotta.anno <= year:
                a = self._idMap[rotta.id_magazzino1]  #perche devo inserire nel grafo degli ogg hash
                b = self._idMap[rotta.id_magazzino2]
                if rotta.tipo_strada == "autostrada":
                    peso = float(rotta.distanza) * 1
                elif rotta.tipo_strada == "statale":
                    peso = float(rotta.distanza) * 1.5
                elif rotta.tipo_strada == "sterrata":
                    peso = float(rotta.distanza) * 2
                self.G.add_edge(a, b, weight=peso)
            """
            else:   # é superfluo
                continue
                """

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        lista_archi = []
        for a, b, dati in self.G.edges(data=True):   #con data=True ci restituisce un dizionario anche
            lista_archi.append(dati["weight"])    #con il peso degli archi

        peso_minimo = min(lista_archi)
        peso_massimo = max(lista_archi)

        return peso_minimo, peso_massimo

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        lista_archi_peso_minore_soglia= []
        lista_archi_peso_magggiore_soglia = []
        for a, b, dati in self.G.edges(data=True):
            if dati["weight"] < soglia:
                lista_archi_peso_minore_soglia.append(dati["weight"])
            elif dati["weight"] > soglia:
                lista_archi_peso_magggiore_soglia.append(dati["weight"])

        minori = len(lista_archi_peso_minore_soglia)
        maggiori = len(lista_archi_peso_magggiore_soglia)

        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    """"
    dijkstra permette di trovare il cammino minimo di peso tra due nodi con pesi non negativi
    !! il cammino piu corto non è il meno costoso
    
    come trovare il cammino minimo con dijkstra:
    cammino = nx.dijkstra_path(self.G, source = a, target = b, weight = "weight")
    
    trovare il peso del cammino minimo:
    peso = nx.dijkstra_path_lenght(self.G, source = a, target = b, weight = "weight")
    
    """
    #con networkx
    def find_min_path(self, soglia):
        grafo_filtrato = nx.Graph()

        for a, b, dati in self.G.edges(data=True):  #creiamo un grafo filtrato che rispetti la soglia
            if dati["weight"] > soglia:
                grafo_filtrato.add_edge(a, b, weight=dati["weight"])

        best_path = []
        best_weight= None

        for a in grafo_filtrato.nodes():
            for b in grafo_filtrato.neighbors(a):
                for c in grafo_filtrato.neighbors(b):

                    if c != a:
                        peso = (grafo_filtrato[a][b]["weight"] + grafo_filtrato[b][c]["weight"])

                        if best_weight is None or peso < best_weight:
                            best_weight= peso
                            best_path = [a, b, c]
        return best_path

    #con metodo ricorsivo
    def find_min_path_recursive(self, soglia):
        self._best_path = []  #le puliamo perche ogni volta che l'utente preme cancelliamo il risultato della ricerca precedente
        self._best_weight = None

        # Provo a partire da ogni nodo del grafo
        for nodo in self.G.nodes():
            self._ricorsione([nodo], 0, soglia)  #non sappiamo da dove iniziare quindi partiamo da ogni
                                                              #nodo del grafo
        return self._best_path

    def _ricorsione(self, parziale, peso, soglia):
        # Caso terminale: ho raggiunto tre nodi
        if len(parziale) == 3:
            if self._best_weight is None or peso < self._best_weight: #controlliamo se è migliore della precedente
                self._best_weight = peso
                self._best_path = list(parziale)  #FACCIAMO UNA COPIA DELLA LISTA pk i successivi pop
                                                  #modificherebbero anche il risultato cambiato
            return

        ultimo = parziale[-1]
        for vicino in self.G.neighbors(ultimo):
            peso_arco = self.G[ultimo][vicino]["weight"]
            if vicino not in parziale and peso_arco > soglia: #controlliamo che il vicino non sia gia presente nel
                                                              # percorso e che l'arco rispetti ls soglia
                parziale.append(vicino) #BACKTRACKING

                self._ricorsione(parziale, peso + peso_arco, soglia)

                parziale.pop()