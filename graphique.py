# Importation des libraries
import matplotlib.pyplot as plt
import numpy as np

# Initialisation du tableau notes
notes = [12, 15, 9, 17, 14, 11, 16, 8, 13, 15]
index = range(1, len(notes) + 1)
moyenne = np.mean(notes)


# Création et enregistrement des figures

# 1. Diagramme en barres
plt.figure(figsize=(8, 4))
plt.bar(index, notes, color="steelblue")
plt.title("Valeurs par index")
plt.xlabel("Index")
plt.ylabel("Valeur")
plt.xticks(index)
plt.tight_layout()
plt.savefig("barres.png")
plt.close()

# 2. Courbe + moyenne
plt.figure(figsize=(8, 4))
plt.plot(index, notes, marker="o", color="darkorange", label="Valeur")
plt.axhline(moyenne, color="crimson", linestyle="--", label=f"Moyenne ({moyenne:.1f})")
plt.title("Courbe et moyenne")
plt.xlabel("Index")
plt.ylabel("Valeur")
plt.xticks(index)
plt.legend()
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()
plt.savefig("courbe.png")
plt.close()

# 3. Histogramme de distribution
plt.figure(figsize=(8, 4))
plt.hist(notes, bins=5, color="seagreen", edgecolor="black")
plt.title("Histogramme")
plt.xlabel("Classe")
plt.ylabel("Fréquence")
plt.tight_layout()
plt.savefig("histogramme.png")
plt.close()
