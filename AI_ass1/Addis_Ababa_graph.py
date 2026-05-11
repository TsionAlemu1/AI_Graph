# Addis_Ababa_graph.py
# Tsion's graph representation for Addis Ababa landmarks
# Each edge weight = approximate travel time in minutes

class AddisGraph:
    def __init__(self):
        self.graph = {
            'Piassa': [('Meskel Square', 6), ('Lideta', 4)],
            'Lideta': [('Piassa', 4), ('Mexico Square', 10), ('Ayat', 18)],
            'Meskel Square': [('Piassa', 6), ('Mexico Square', 8), ('Kazanchis', 5)],
            'Mexico Square': [('Meskel Square', 8), ('Lideta', 10), ('Urael Church', 7)],
            'Kazanchis': [('Meskel Square', 5), ('Urael Church', 3), ('Bole Airport', 12)],
            'Urael Church': [('Mexico Square', 7), ('Kazanchis', 3), ('Bole Medhanealem', 6)],
            'Bole Medhanealem': [('Urael Church', 6), ('Bole Airport', 5), ('CMC', 15)],
            'Bole Airport': [('Kazanchis', 12), ('Bole Medhanealem', 5), ('Ayat', 20)],
            'CMC': [('Bole Medhanealem', 15), ('Ayat', 10)],
            'Ayat': [('Lideta', 18), ('Bole Airport', 20), ('CMC', 10)]
        }

    def get_neighbors(self, node):
        """Returns list of (neighbor, cost) for UCS."""
        return self.graph.get(node, [])

    def get_neighbors_without_cost(self, node):
        """Returns list of neighbor names only for BFS/DFS."""
        return [neighbor for neighbor, cost in self.graph.get(node, [])]

    def get_all_nodes(self):
        """Returns a list of all node names."""
        return list(self.graph.keys())

    def get_edge_cost(self, from_node, to_node):
        """Returns the cost between two directly connected nodes, or None."""
        for neighbor, cost in self.graph.get(from_node, []):
            if neighbor == to_node:
                return cost
        return None


# Test block (run this file directly to check)
if __name__ == "__main__":
    g = AddisGraph()
    print("All nodes:", g.get_all_nodes())
    print("\nNeighbors of Meskel Square (with costs):", g.get_neighbors('Meskel Square'))
    print("\nNeighbors of Meskel Square (no costs):", g.get_neighbors_without_cost('Meskel Square'))
    print("\nCost from Bole Medhanealem to CMC:", g.get_edge_cost('Bole Medhanealem', 'CMC'))
    print("Cost from Ayat to Lideta:", g.get_edge_cost('Ayat', 'Lideta'))