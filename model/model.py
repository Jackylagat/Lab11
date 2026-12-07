import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()  # ogni "Calcola tratte" riparte da un grafo vuoto

        stazioni = DAO.get_stazioni()
        tratte = DAO.get_tratte(year)
        if stazioni is None or tratte is None:
            return

        for id1, id2 in tratte:
            self.G.add_edge(stazioni[id1], stazioni[id2])



    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_recursive(start)

        return a


    def get_reachable_bfs_tree(self, start):
        bfs_tree = nx.bfs_tree(self.G, start)
        nodi = list(bfs_tree.nodes())
        nodi.remove(start)
        return nodi


    def get_reachable_recursive(self, start):
        visitati = []
        self._ricorsione(start, visitati)
        visitati.remove(start)
        return visitati


    def _ricorsione(self, nodo, visitati):
        if nodo in visitati:
            return
        visitati.append(nodo)
        for vicino in self.G.neighbors(nodo):
            self._ricorsione(vicino, visitati)