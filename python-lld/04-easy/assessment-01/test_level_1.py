from container import IntegerContainer


def test_empty_container():
    c = IntegerContainer()

    assert c.size() == 0
    assert c.get_all() == []
    assert c.contains(10) is False
    assert c.delete(10) is False


def test_add():
    c = IntegerContainer()

    assert c.add(10) == 1
    assert c.add(20) == 2
    assert c.add(10) == 3
    assert c.get_all() == [10, 20, 10]


def test_delete():
    c = IntegerContainer()

    c.add(10)
    c.add(20)
    c.add(10)

    assert c.delete(10) is True
    assert c.get_all() == [20, 10]
    assert c.delete(100) is False
    assert c.size() == 2

    assert c.delete(10) is True
    assert c.contains(10) is False


def test_negative_numbers_and_zero():
    c = IntegerContainer()

    c.add(-10)
    c.add(0)
    c.add(-10)

    assert c.get_all() == [-10, 0, -10]
    assert c.contains(0) is True
    assert c.size() == 3


def test_clear():
    c = IntegerContainer()

    c.add(10)
    c.add(20)
    c.clear()

    assert c.size() == 0
    assert c.get_all() == []


def test_independent_instances():
    c1 = IntegerContainer()
    c2 = IntegerContainer()

    c1.add(10)

    assert c1.size() == 1
    assert c2.size() == 0


def test_get_all_returns_copy():
    c = IntegerContainer()

    c.add(10)
    c.add(20)

    result = c.get_all()
    result.append(100)

    assert c.get_all() == [10, 20]
    assert c.size() == 2