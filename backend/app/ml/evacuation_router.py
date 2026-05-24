import networkx as nx


def build_city_graph():

    graph = nx.Graph()

    # Sample city nodes
    graph.add_edge("A", "B", weight=4)
    graph.add_edge("A", "C", weight=2)
    graph.add_edge("B", "D", weight=5)
    graph.add_edge("C", "D", weight=1)
    graph.add_edge("D", "E", weight=3)
    graph.add_edge("C", "E", weight=8)

    return graph


def calculate_safe_route(
    start,
    destination
):

    graph = build_city_graph()

    safest_path = nx.shortest_path(
        graph,
        source=start,
        target=destination,
        weight="weight"
    )

    total_distance = nx.shortest_path_length(
        graph,
        source=start,
        target=destination,
        weight="weight"
    )

    return {

        "route": safest_path,

        "distance": total_distance,

        "status": "SAFE_ROUTE_GENERATED"
    }