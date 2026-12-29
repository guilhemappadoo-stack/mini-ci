"""Verifie qu'un dossier d'urbanisme (fictif et simplifie) est complet."""

PIECES_REQUISES: dict[str, set[str]] = {
    "declaration_prealable": {"cerfa", "plan_situation", "plan_masse"},
    "permis_construire": {"cerfa", "plan_situation", "plan_masse", "plan_coupe", "notice"},
}


def pieces_manquantes(type_dossier: str, pieces: set[str]) -> list[str]:
    """Renvoie les pieces absentes, triees par ordre alphabetique."""
    if type_dossier not in PIECES_REQUISES:
        raise ValueError(f"Type de dossier inconnu : {type_dossier}")
    return sorted(PIECES_REQUISES[type_dossier] - pieces)


def est_complet(type_dossier: str, pieces: set[str]) -> bool:
    return not pieces_manquantes(type_dossier, pieces)
