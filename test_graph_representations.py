import unittest

from graph_representations import (
    ADJACENCY_LIST,
    ADJACENCY_MATRIX,
    EDGE_LIST,
    INCIDENCE_MATRIX,
    ORDERED_EDGE_LIST,
    convert_graph,
    graph_to_edges,
    graphs_1a_1g,
    normalize_representation_name,
    outgoing_arcs,
)


EXPECTED_EDGES = [(1, 2), (1, 3), (2, 4), (3, 2), (3, 4), (4, 1)]
TARGET_REPRESENTATIONS = [
    ADJACENCY_MATRIX,
    INCIDENCE_MATRIX,
    ADJACENCY_LIST,
    EDGE_LIST,
]


class GraphRepresentationsEndToEndTest(unittest.TestCase):
    def assert_edges_equal(self, actual, expected=EXPECTED_EDGES):
        self.assertEqual(sorted(actual), sorted(expected))

    def test_task_2_all_representations_describe_same_graph(self):
        for name, graph_info in graphs_1a_1g.items():
            with self.subTest(graph=name):
                edges = graph_to_edges(graph_info["graph"], graph_info["representation"])
                self.assert_edges_equal(edges)

    def test_task_3_outgoing_arcs_for_every_representation(self):
        expected = [(3, 2), (3, 4)]
        for name, graph_info in graphs_1a_1g.items():
            with self.subTest(graph=name):
                result = outgoing_arcs(graph_info["graph"], graph_info["representation"], 3)
                self.assertEqual(result, expected)

    def test_task_3_vertex_without_outgoing_arcs(self):
        graph = {1: [2], 2: [], 3: [1]}
        self.assertEqual(outgoing_arcs(graph, ADJACENCY_LIST, 2), [])

    def test_task_4_convert_from_every_representation_to_every_allowed_target(self):
        for graph_name, graph_info in graphs_1a_1g.items():
            for target in TARGET_REPRESENTATIONS:
                with self.subTest(graph=graph_name, target=target):
                    converted = convert_graph(
                        graph_info["graph"],
                        graph_info["representation"],
                        target,
                    )
                    converted_edges = graph_to_edges(converted, target)
                    self.assert_edges_equal(converted_edges)

    def test_task_4_ordered_edge_list_can_be_source_but_not_target(self):
        ordered_edges = graphs_1a_1g["1g"]["graph"]
        converted = convert_graph(ordered_edges, ORDERED_EDGE_LIST, ADJACENCY_LIST)
        self.assertEqual(converted[1], [2, 3])

        with self.assertRaises(ValueError):
            convert_graph(ordered_edges, ORDERED_EDGE_LIST, ORDERED_EDGE_LIST)

    def test_russian_representation_names_are_supported(self):
        names = {
            "\u043c\u0430\u0442\u0440\u0438\u0446\u0430 \u0441\u043c\u0435\u0436\u043d\u043e\u0441\u0442\u0438": ADJACENCY_MATRIX,
            "\u043c\u0430\u0442\u0440\u0438\u0446\u0430 \u0438\u043d\u0446\u0438\u0434\u0435\u043d\u0442\u043d\u043e\u0441\u0442\u0438": INCIDENCE_MATRIX,
            "\u0441\u043f\u0438\u0441\u043e\u043a \u0441\u043c\u0435\u0436\u043d\u043e\u0441\u0442\u0438": ADJACENCY_LIST,
            "\u0441\u043f\u0438\u0441\u043e\u043a \u0434\u0443\u0433": EDGE_LIST,
            "\u0443\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a \u0434\u0443\u0433": ORDERED_EDGE_LIST,
        }
        for russian_name, expected in names.items():
            with self.subTest(name=russian_name):
                self.assertEqual(normalize_representation_name(russian_name), expected)


if __name__ == "__main__":
    unittest.main()
