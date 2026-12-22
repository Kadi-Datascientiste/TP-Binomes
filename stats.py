# ============================================================
# TP 1 : PYTHON DATA SCIENCE
# Analyse statistique des notes des étudiants
# Collaborateur A : Calculs statistiques
# ============================================================

import statistics


# ------------------------------------------------------------
# 1. DONNÉES DES ÉTUDIANTS
# ------------------------------------------------------------

notes = [12, 15, 9, 17, 14, 11, 16, 8, 13, 15]


# ------------------------------------------------------------
# 2. FONCTION DE VALIDATION DES NOTES
# ------------------------------------------------------------

def verifier_notes(notes):
    """Vérifie que les notes sont valides."""

    if not notes:
        raise ValueError("Erreur : la liste des notes est vide.")

    for note in notes:
        if not isinstance(note, (int, float)):
            raise TypeError("Erreur : les notes doivent être numériques.")

        if not 0 <= note <= 20:
            raise ValueError("Erreur : les notes doivent être entre 0 et 20.")

    return True


# ------------------------------------------------------------
# 3. FONCTION DE CALCUL STATISTIQUE
# ------------------------------------------------------------

def calculer_statistiques(notes):
    """Calcule la moyenne, le minimum et le maximum."""

    verifier_notes(notes)

    resultats = {
        "moyenne": statistics.mean(notes),
        "minimum": min(notes),
        "maximum": max(notes)
    }

    return resultats


# ------------------------------------------------------------
# 4. FONCTION D'AFFICHAGE DES RÉSULTATS
# ------------------------------------------------------------

def afficher_statistiques(notes, resultats):
    """Affiche les statistiques de manière structurée."""

    print("\n" + "=" * 50)
    print("       ANALYSE STATISTIQUE DES NOTES")
    print("=" * 50)

    print(f"\nNombre d'étudiants : {len(notes)}")
    print(f"Notes enregistrées : {notes}")

    print("\n" + "-" * 50)
    print("              RÉSULTATS")
    print("-" * 50)

    print(f"Moyenne des notes : {resultats['moyenne']:.2f}/20")
    print(f"Note minimale     : {resultats['minimum']}/20")
    print(f"Note maximale     : {resultats['maximum']}/20")

    print("=" * 50)


# ------------------------------------------------------------
# 5. PROGRAMME PRINCIPAL
# ------------------------------------------------------------

def main():
    """Exécute l'analyse statistique."""

    try:
        resultats = calculer_statistiques(notes)

        afficher_statistiques(notes, resultats)

    except (ValueError, TypeError) as erreur:
        print(f"Une erreur est survenue : {erreur}")


# ------------------------------------------------------------
# 6. POINT D'ENTRÉE DU PROGRAMME
# ------------------------------------------------------------

if __name__ == "__main__":
    main()