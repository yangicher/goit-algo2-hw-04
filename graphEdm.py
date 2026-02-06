from edmonds import Edmonds


def build_logistics_graph():
    ek = Edmonds()

    SOURCE = "S"
    SINK = "F"

    ek.add_edge(SOURCE, "T1", 60)
    ek.add_edge(SOURCE, "T2", 55)

    ek.add_edge("T1", "W1", 25)
    ek.add_edge("T1", "W2", 20)
    ek.add_edge("T1", "W3", 15)
    ek.add_edge("T2", "W3", 15)
    ek.add_edge("T2", "W4", 30)
    ek.add_edge("T2", "W2", 10)

    warehouse_to_shops = [
        ("W1", "M1", 15),
        ("W1", "M2", 10),
        ("W1", "M3", 20),
        ("W2", "M4", 15),
        ("W2", "M5", 10),
        ("W2", "M6", 25),
        ("W3", "M7", 20),
        ("W3", "M8", 15),
        ("W3", "M9", 10),
        ("W4", "M10", 20),
        ("W4", "M11", 10),
        ("W4", "M12", 15),
        ("W4", "M13", 5),
        ("W4", "M14", 10),
    ]

    for warehouse, shop, capacity in warehouse_to_shops:
        ek.add_edge(warehouse, shop, capacity)
        ek.add_edge(shop, SINK, capacity)

    return ek, SOURCE, SINK


if __name__ == "__main__":
    ek, source, sink = build_logistics_graph()
    max_flow = ek.max_flow(source, sink)
    print(f"Max: {max_flow}")