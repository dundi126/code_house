import pytest
from container import IntegerContainer


def test_empty_statistics():
    c = IntegerContainer()

    assert c.get_min() is None
    assert c.get_max() is None
    assert c.get_sum() == 0
    assert c.get_average() is None
    assert c.count(10) == 0

    with pytest.raises(RuntimeError):
        c.get_median()


def test_statistics():
    c = IntegerContainer()

    for value in [10, 20, 30, 40, 50]:
        c.add(value)

    assert c.get_min() == 10
    assert c.get_max() == 50
    assert c.get_sum() == 150
    assert c.get_average() == 30.0
    assert c.get_median() == 30


def test_even_median():
    c = IntegerContainer()

    for value in [40, 10, 30, 20]:
        c.add(value)

    assert c.get_median() == 20


def test_odd_median():
    c = IntegerContainer()

    for value in [50, 10, 30]:
        c.add(value)

    assert c.get_median() == 30


def test_average_rounding():
    c = IntegerContainer()

    for value in [1, 2, 2]:
        c.add(value)

    assert c.get_average() == 1.67


def test_duplicates():
    c = IntegerContainer()

    for value in [10, 10, 20, 30, 10]:
        c.add(value)

    assert c.count(10) == 3
    assert c.count(20) == 1
    assert c.count(100) == 0
    assert c.get_median() == 10


def test_negative_values():
    c = IntegerContainer()

    for value in [-10, -20, 0, 10]:
        c.add(value)

    assert c.get_min() == -20
    assert c.get_max() == 10
    assert c.get_sum() == -20
    assert c.get_average() == -5.0
    assert c.get_median() == -10


def test_queries_preserve_order():
    c = IntegerContainer()

    for value in [50, 10, 30, 20]:
        c.add(value)

    c.get_min()
    c.get_max()
    c.get_median()
    c.get_average()

    assert c.get_all() == [50, 10, 30, 20]


def test_statistics_after_deletion():
    c = IntegerContainer()

    for value in [10, 20, 30]:
        c.add(value)

    c.delete(30)

    assert c.get_max() == 20
    assert c.get_sum() == 30
    assert c.get_average() == 15.0
    assert c.get_median() == 10