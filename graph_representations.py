"""
Zadaniya 2-4: predstavleniya orientirovannyh grafov i perevod mezhdu nimi.

V fajle ispolzuyutsya vershiny s nomerami 1..n.
Matritsa incidentnosti dlya dugi (i, j): -1 v stroke i, +1 v stroke j.
"""

from pprint import pprint


ADJACENCY_MATRIX = "matritsa smezhnosti"
INCIDENCE_MATRIX = "matritsa incidentnosti"
ADJACENCY_LIST = "spisok smezhnosti"
EDGE_LIST = "spisok dug"
ORDERED_EDGE_LIST = "uporyadochennyj spisok dug"


# Zadanie 2.
# Primer grafov iz zadaniya 1a-g. Pri neobhodimosti zamenite eti dannye
# na svoi varianty, ostalnye funkcii izmenyat ne nuzhno.
graphs_1a_1g = {
    "1a": {
        "representation": ADJACENCY_MATRIX,
        "graph": [
            [0, 1, 1, 0],
            [0, 0, 0, 1],
            [0, 1, 0, 1],
            [1, 0, 0, 0],
        ],
    },
    "1b": {
        "representation": INCIDENCE_MATRIX,
        "graph": [
            [-1, -1, 0, 0, 0, 1],
            [1, 0, -1, 1, 0, 0],
            [0, 1, 0, -1, -1, 0],
            [0, 0, 1, 0, 1, -1],
        ],
    },
    "1c": {
        "representation": ADJACENCY_LIST,
        "graph": {
            1: [2, 3],
            2: [4],
            3: [2, 4],
            4: [1],
        },
    },
    "1g": {
        "representation": ORDERED_EDGE_LIST,
        "graph": [(1, 2), (1, 3), (2, 4), (3, 2), (3, 4), (4, 1)],
    },
}


def normalize_representation_name(name):
    """Privodit nazvanie predstavleniya k edinomu vidu."""
    aliases = {
        "adjacency_matrix": ADJACENCY_MATRIX,
        "matrix_adjacency": ADJACENCY_MATRIX,
        "матрица смежности": ADJACENCY_MATRIX,
        "matritsa smezhnosti": ADJACENCY_MATRIX,
        "incidence_matrix": INCIDENCE_MATRIX,
        "matrix_incidence": INCIDENCE_MATRIX,
        "матрица инцидентности": INCIDENCE_MATRIX,
        "matritsa incidentnosti": INCIDENCE_MATRIX,
        "adjacency_list": ADJACENCY_LIST,
        "список смежности": ADJACENCY_LIST,
        "spisok smezhnosti": ADJACENCY_LIST,
        "edge_list": EDGE_LIST,
        "список дуг": EDGE_LIST,
        "spisok dug": EDGE_LIST,
        "ordered_edge_list": ORDERED_EDGE_LIST,
        "упорядоченный список дуг": ORDERED_EDGE_LIST,
        "uporyadochennyj spisok dug": ORDERED_EDGE_LIST,
    }
    key = name.strip().lower()
    if key not in aliases:
        raise ValueError(f"Neizvestnoe predstavlenie grafa: {name}")
    return aliases[key]


def vertex_count_from_edges(edges):
    if not edges:
        return 0
    return max(max(start, finish) for start, finish in edges)


def adjacency_matrix_to_edges(matrix):
    edges = []
    for i, row in enumerate(matrix, start=1):
        for j, value in enumerate(row, start=1):
            if value:
                edges.append((i, j))
    return edges


def incidence_matrix_to_edges(matrix):
    if not matrix:
        return []

    edges = []
    column_count = len(matrix[0])
    for column in range(column_count):
        start = None
        finish = None
        for row in range(len(matrix)):
            value = matrix[row][column]
            if value == -1:
                start = row + 1
            elif value == 1:
                finish = row + 1

        if start is None or finish is None:
            raise ValueError("Nekorrektnaya matritsa incidentnosti")
        edges.append((start, finish))
    return edges


def adjacency_list_to_edges(adjacency_list):
    edges = []
    for start, neighbours in adjacency_list.items():
        for finish in neighbours:
            edges.append((start, finish))
    return edges


def graph_to_edges(graph, representation):
    representation = normalize_representation_name(representation)

    if representation == ADJACENCY_MATRIX:
        return adjacency_matrix_to_edges(graph)
    if representation == INCIDENCE_MATRIX:
        return incidence_matrix_to_edges(graph)
    if representation == ADJACENCY_LIST:
        return adjacency_list_to_edges(graph)
    if representation in (EDGE_LIST, ORDERED_EDGE_LIST):
        return list(graph)

    raise ValueError(f"Neizvestnoe predstavlenie grafa: {representation}")


def edges_to_adjacency_matrix(edges, vertex_count=None):
    if vertex_count is None:
        vertex_count = vertex_count_from_edges(edges)

    matrix = [[0 for _ in range(vertex_count)] for _ in range(vertex_count)]
    for start, finish in edges:
        matrix[start - 1][finish - 1] = 1
    return matrix


def edges_to_incidence_matrix(edges, vertex_count=None):
    if vertex_count is None:
        vertex_count = vertex_count_from_edges(edges)

    matrix = [[0 for _ in range(len(edges))] for _ in range(vertex_count)]
    for column, (start, finish) in enumerate(edges):
        matrix[start - 1][column] = -1
        matrix[finish - 1][column] = 1
    return matrix


def edges_to_adjacency_list(edges, vertex_count=None):
    if vertex_count is None:
        vertex_count = vertex_count_from_edges(edges)

    adjacency_list = {vertex: [] for vertex in range(1, vertex_count + 1)}
    for start, finish in edges:
        adjacency_list[start].append(finish)
    return adjacency_list


def convert_graph(graph, from_representation, to_representation):
    """
    Zadanie 4.
    Perevodit graf iz odnogo predstavleniya v drugoe.
    Trebuemoe predstavlenie: matritsa smezhnosti, matritsa incidentnosti,
    spisok smezhnosti ili spisok dug.
    """
    from_representation = normalize_representation_name(from_representation)
    to_representation = normalize_representation_name(to_representation)

    if to_representation == ORDERED_EDGE_LIST:
        raise ValueError("Perevod v uporyadochennyj spisok dug ne trebuetsya")

    edges = graph_to_edges(graph, from_representation)
    vertex_count = detect_vertex_count(graph, from_representation, edges)

    if to_representation == ADJACENCY_MATRIX:
        return edges_to_adjacency_matrix(edges, vertex_count)
    if to_representation == INCIDENCE_MATRIX:
        return edges_to_incidence_matrix(edges, vertex_count)
    if to_representation == ADJACENCY_LIST:
        return edges_to_adjacency_list(edges, vertex_count)
    if to_representation == EDGE_LIST:
        return edges

    raise ValueError(f"Neizvestnoe predstavlenie grafa: {to_representation}")


def detect_vertex_count(graph, representation, edges):
    if representation in (ADJACENCY_MATRIX, INCIDENCE_MATRIX):
        return len(graph)
    if representation == ADJACENCY_LIST:
        return max(max(graph.keys(), default=0), vertex_count_from_edges(edges))
    return vertex_count_from_edges(edges)


def outgoing_arcs(graph, representation, vertex):
    """
    Zadanie 3.
    Vozvrashchaet spisok dug, ishodyashchih iz zadannoj vershiny.
    Format rezultata: [(i, j), ...].
    """
    edges = graph_to_edges(graph, representation)
    return [(start, finish) for start, finish in edges if start == vertex]


if __name__ == "__main__":
    print("Zadanie 3: dugi, ishodyashchie iz vershiny 3 v grafe 1c")
    graph_info = graphs_1a_1g["1c"]
    pprint(outgoing_arcs(graph_info["graph"], graph_info["representation"], 3))

    print("\nZadanie 4: perevod grafa 1c iz spiska smezhnosti v matritsu smezhnosti")
    pprint(convert_graph(graph_info["graph"], graph_info["representation"], ADJACENCY_MATRIX))

    print("\nZadanie 4: perevod grafa 1a iz matritsy smezhnosti v spisok dug")
    graph_info = graphs_1a_1g["1a"]
    pprint(convert_graph(graph_info["graph"], graph_info["representation"], EDGE_LIST))
