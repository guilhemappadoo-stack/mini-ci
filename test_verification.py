import pytest

from dossier.verification import est_complet, pieces_manquantes


def test_dossier_complet() -> None:
    assert est_complet("declaration_prealable", {"cerfa", "plan_situation", "plan_masse"})


def test_signale_les_pieces_manquantes() -> None:
    assert pieces_manquantes("permis_construire", {"cerfa", "plan_masse"}) == [
        "notice",
        "plan_coupe",
        "plan_situation",
    ]


def test_type_inconnu_refuse() -> None:
    with pytest.raises(ValueError, match="inconnu"):
        pieces_manquantes("piscine", set())
