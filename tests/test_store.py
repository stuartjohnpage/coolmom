from coolmom.store import CalloutStore

MELISSA = 111
GREG = 222


def test_add_and_lines_for(tmp_path):
    store = CalloutStore(tmp_path / "callouts.json")
    store.add(MELISSA, "get off Twitter, sweetie")
    store.add(MELISSA, "log off")
    assert store.lines_for(MELISSA) == ["get off Twitter, sweetie", "log off"]
    assert store.lines_for(GREG) == []


def test_persists_across_instances(tmp_path):
    path = tmp_path / "callouts.json"
    CalloutStore(path).add(MELISSA, "get off Twitter, sweetie")
    assert CalloutStore(path).lines_for(MELISSA) == ["get off Twitter, sweetie"]


def test_remove(tmp_path):
    store = CalloutStore(tmp_path / "callouts.json")
    store.add(MELISSA, "get off Twitter, sweetie")
    assert store.remove(MELISSA) is True
    assert store.remove(MELISSA) is False
    assert store.lines_for(MELISSA) == []


def test_random_callout(tmp_path):
    store = CalloutStore(tmp_path / "callouts.json")
    assert store.random_callout() is None
    store.add(MELISSA, "get off Twitter, sweetie")
    assert store.random_callout() == (MELISSA, "get off Twitter, sweetie")


def test_all_ids_are_ints(tmp_path):
    store = CalloutStore(tmp_path / "callouts.json")
    store.add(MELISSA, "a")
    store.add(GREG, "b")
    assert sorted(store.all_ids()) == [MELISSA, GREG]
