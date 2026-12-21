from container import IntegerContainer


def create_container():
    c = IntegerContainer()

    for value in [30, 10, 50, 20, 30, 10, 40]:
        c.add(value)

    return c


def test_top_k():
    c = create_container()

    assert c.get_top_k(3) == [50, 40, 30]
    assert c.get_top_k(0) == []
    assert c.get_top_k(-1) == []

    assert c.get_top_k(100) == [
        50, 40, 30, 30, 20, 10, 10
    ]


def test_bottom_k():
    c = create_container()

    assert c.get_bottom_k(3) == [10, 10, 20]
    assert c.get_bottom_k(0) == []
    assert c.get_bottom_k(-1) == []

    assert c.get_bottom_k(100) == [
        10, 10, 20, 30, 30, 40, 50
    ]


def test_recent():
    c = create_container()

    assert c.get_recent(3) == [40, 10, 30]
    assert c.get_recent(1) == [40]
    assert c.get_recent(0) == []
    assert c.get_recent(-2) == []

    assert c.get_recent(100) == [
        40, 10, 30, 20, 50, 10, 30
    ]


def test_range():
    c = create_container()

    assert c.get_range(20, 40) == [30, 20, 30, 40]
    assert c.get_range(30, 30) == [30, 30]
    assert c.get_range(100, 200) == []
    assert c.get_range(50, 10) == []


def test_unique():
    c = create_container()

    assert c.get_unique() == [30, 10, 50, 20, 40]
    assert c.size() == 7


def test_remove_all():
    c = create_container()

    assert c.remove_all(30) == 2
    assert c.get_all() == [10, 50, 20, 10, 40]

    assert c.remove_all(100) == 0
    assert c.remove_all(10) == 2

    assert c.get_all() == [50, 20, 40]


def test_remove_all_identical_values():
    c = IntegerContainer()

    for _ in range(5):
        c.add(10)

    assert c.remove_all(10) == 5
    assert c.size() == 0


def test_empty_container():
    c = IntegerContainer()

    assert c.get_top_k(3) == []
    assert c.get_bottom_k(3) == []
    assert c.get_recent(3) == []
    assert c.get_range(0, 100) == []
    assert c.get_unique() == []
    assert c.remove_all(10) == 0


def test_queries_preserve_original_state():
    c = create_container()

    c.get_top_k(3)
    c.get_bottom_k(3)
    c.get_recent(3)
    c.get_range(10, 40)
    c.get_unique()

    assert c.get_all() == [
        30, 10, 50, 20, 30, 10, 40
    ]