from container import IntegerContainer


def test_create_snapshot():
    c = IntegerContainer()

    c.add(10)
    c.add(20)

    assert c.create_snapshot() == 1
    assert c.get_snapshot(1) == [10, 20]


def test_multiple_snapshots():
    c = IntegerContainer()

    c.add(10)
    assert c.create_snapshot() == 1

    c.add(20)
    assert c.create_snapshot() == 2

    c.add(30)
    assert c.create_snapshot() == 3

    assert c.get_snapshot(1) == [10]
    assert c.get_snapshot(2) == [10, 20]
    assert c.get_snapshot(3) == [10, 20, 30]


def test_snapshot_independence():
    c = IntegerContainer()

    c.add(10)
    c.add(20)

    snapshot_id = c.create_snapshot()

    c.add(30)
    c.delete(10)

    assert c.get_all() == [20, 30]
    assert c.get_snapshot(snapshot_id) == [10, 20]


def test_restore_snapshot():
    c = IntegerContainer()

    c.add(10)
    c.add(20)

    snapshot_id = c.create_snapshot()

    c.add(30)
    c.delete(10)

    assert c.restore_snapshot(snapshot_id) is True
    assert c.get_all() == [10, 20]

    c.add(100)

    assert c.get_all() == [10, 20, 100]
    assert c.get_snapshot(snapshot_id) == [10, 20]


def test_snapshot_copy():
    c = IntegerContainer()

    c.add(10)
    snapshot_id = c.create_snapshot()

    result = c.get_snapshot(snapshot_id)
    result.append(100)

    assert c.get_snapshot(snapshot_id) == [10]


def test_invalid_snapshot():
    c = IntegerContainer()

    c.add(10)

    assert c.get_snapshot(100) is None
    assert c.restore_snapshot(100) is False
    assert c.delete_snapshot(100) is False

    assert c.get_all() == [10]


def test_delete_snapshot():
    c = IntegerContainer()

    c.create_snapshot()
    c.create_snapshot()
    c.create_snapshot()

    assert c.delete_snapshot(2) is True
    assert c.delete_snapshot(2) is False

    assert c.list_snapshots() == [1, 3]
    assert c.get_snapshot(2) is None

    assert c.create_snapshot() == 4
    assert c.list_snapshots() == [1, 3, 4]


def test_clear_preserves_snapshots():
    c = IntegerContainer()

    c.add(10)
    c.add(20)

    snapshot_id = c.create_snapshot()
    c.clear()

    assert c.get_all() == []
    assert c.get_snapshot(snapshot_id) == [10, 20]


def test_empty_snapshot():
    c = IntegerContainer()

    snapshot_id = c.create_snapshot()

    c.add(10)
    c.add(20)

    assert c.get_snapshot(snapshot_id) == []
    assert c.restore_snapshot(snapshot_id) is True
    assert c.get_all() == []


def test_independent_instances():
    c1 = IntegerContainer()
    c2 = IntegerContainer()

    c1.add(10)
    c2.add(20)

    assert c1.create_snapshot() == 1
    assert c2.create_snapshot() == 1

    assert c1.get_snapshot(1) == [10]
    assert c2.get_snapshot(1) == [20]


def test_restore_preserves_other_snapshots():
    c = IntegerContainer()

    c.add(10)
    c.create_snapshot()

    c.add(20)
    c.create_snapshot()

    c.restore_snapshot(1)

    assert c.list_snapshots() == [1, 2]
    assert c.get_snapshot(2) == [10, 20]
    assert c.create_snapshot() == 3


def test_statistics_after_restore():
    c = IntegerContainer()

    for value in [10, 20, 30]:
        c.add(value)

    snapshot_id = c.create_snapshot()

    c.clear()
    c.add(100)

    c.restore_snapshot(snapshot_id)

    assert c.size() == 3
    assert c.get_sum() == 60
    assert c.get_median() == 20
    assert c.get_average() == 20.0
    assert c.get_top_k(2) == [30, 20]