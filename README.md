# TP 1 : Python Data Science
## Analyse statistique et visualisation des notes d'étudiants

### Présentation du projet

Ce projet de Data Science est réalisé en binôme par **Kadiatou et Dominique**, dans le cadre d'un travail pratique consacré à l'analyse de données avec Python et à la collaboration avec Git et GitHub.

Il consiste à analyser une série de 10 notes d'étudiants à travers des calculs statistiques et une représentation graphique.

### Objectifs

- Calculer la moyenne, la note minimale et la note maximale.
- Représenter les notes à l'aide d'un diagramme en barres.
- Organiser le projet en fichiers Python distincts.
- Mettre en pratique le travail collaboratif avec Git et GitHub.

### Technologies utilisées

- **Python** : traitement et analyse des données.
- **Matplotlib** : création du graphique.
- **Git** : gestion des versions.
- **GitHub** : hébergement et collaboration.

### Répartition des tâches

#### Collaborateur A : Analyse statistique

**Fichier : `stats.py`**

- Définition de la liste des notes.
- Calcul de la moyenne.
- Détermination des notes minimale et maximale.
- Affichage des résultats statistiques.
- Initialisation du dépôt GitHub.
- Invitation du Collaborateur B.

#### Collaborateur B : Visualisation graphique

**Fichiers : `graphique.py` et `notes.png`**

- Clonage du dépôt GitHub.
- Création d'un diagramme en barres avec Matplotlib.
- Enregistrement du graphique au format PNG.
- Ajout et publication des fichiers sur GitHub.

### Structure du projet

```text
TP-Binomes/
│
├── stats.py          # Calculs statistiques
├── graphique.py      # Visualisation des notes
├── courbe.png        # Graphique généré
├── barres.png        # Graphique généré
├── histogramme.png   # Graphique généré
└── README.md         # Documentation du projet
```

### Données analysées

La série étudiée comprend les notes suivantes :

```python
notes = [12, 15, 9, 17, 14, 11, 16, 8, 13, 15]
```

### Résultats statistiques

| Indicateur | Résultat |
|------------|----------|
| Nombre d'étudiants | 10 |
| Moyenne | 13/20 |
| Note minimale | 8/20 |
| Note maximale | 17/20 |

### Installation et exécution

**1. Cloner le dépôt**

```bash
git clone https://github.com/Kadi-Datascientiste/TP-Binomes.git
```

**2. Accéder au projet**

```bash
cd TP-Binomes
```

**3. Installer Matplotlib**

```bash
python -m pip install matplotlib
```

**4. Exécuter l'analyse statistique**

```bash
python stats.py
```

**5. Générer les graphiques**

```bash
python graphique.py
```

Les graphique sont enregistrés dans `courbe,barres,histogramme.png`.


### Collaboration GitHub

Le projet repose sur une répartition des responsabilités entre deux collaborateurs.

Chaque contributeur développe sa partie, effectue ses commits et publie ses modifications sur le dépôt GitHub commun.

Cette démarche permet de mettre en pratique la gestion des versions et le développement collaboratif.

### Conclusion

Ce TP illustre l'utilisation de Python pour l'analyse statistique et la visualisation de données.

Il permet également de développer des compétences pratiques en programmation modulaire et en collaboration avec Git et GitHub.

---

### Réalisé par

**Kadiatou et Dominique**

*TP 1 : Python Data Science | Travail collaboratif avec Git et GitHub*
