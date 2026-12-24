from app import f


def test_f():
    assert f() == 1


def test_g():
    from app import g
    assert g() == 2
