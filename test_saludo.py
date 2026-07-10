from saludo import saludar, despedir


def test_saludar():
    assert saludar("Ana") == "Hola, Ana!"


def test_despedir():
    assert despedir("Ana") == "Adiós, Ana!"
