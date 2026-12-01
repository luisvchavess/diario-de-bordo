from noturna import calcular_taxa_noturna


def test_sem_distancia():
    assert calcular_taxa_noturna(0) == 3.0, "0 km: só a parte fixa, 3.00"


def test_dois_quilometros():
    assert calcular_taxa_noturna(2) == 4.5, "2 km: 3.00 fixos mais 2 x 0.75 dá 4.50"


def test_quatro_quilometros():
    assert calcular_taxa_noturna(4) == 6.0, "4 km: 3.00 fixos mais 4 x 0.75 dá 6.00"