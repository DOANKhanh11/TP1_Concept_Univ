"""
TP1 - Conception et Analyse d'Algorithmes - L3 MIAGE Nantes
Exercice 1.1 : mystere-mod
Exercice 1.2 : MaxSomme1, MaxSomme2, MaxSomme3
"""

import time
import random
import itertools

# ============================================================
# EXERCICE 1.1 - mystere-mod
# ============================================================

def mystere_mod(T):
    T = list(T)  # copie pour ne pas modifier l'original
    n = len(T)
    i = n
    sortie = False

    while i >= 1 and not sortie:
        # Rotation vers la droite
        tmp = T[n - 1]
        for j in range(n - 2, -1, -1):
            T[j + 1] = T[j]
        T[0] = tmp

        # Test de T[0]
        if T[0]:
            sortie = True
        else:
            i -= 1

    return i


def generer_tous_tableaux(n):
    """
    Génère tous les 2^n tableaux de booléens de taille n.
    Utilise itertools.product pour l'efficacité.
    """
    for combo in itertools.product([False, True], repeat=n):
        yield list(combo)


def bench_mystere_mod(n):
    """
    Pour une taille n, teste mystere_mod sur TOUS les tableaux de booléens.
    Retourne (temps_mieux, temps_pire, temps_moyen) en secondes.
    """
    temps_min = float('inf')
    temps_max = 0.0
    temps_total = 0.0
    nb = 0

    for T in generer_tous_tableaux(n):
        debut = time.perf_counter()
        """time.perf_counter() là đồng hồ bấm giờ """
        mystere_mod(T)
        fin = time.perf_counter()
        t = fin - debut

        if t < temps_min:
            temps_min = t
        if t > temps_max:
            temps_max = t
        temps_total += t
        nb += 1

    return temps_min, temps_max, temps_total / nb


def run_exercice_1_1(max_minutes=3):
    """
    Lance les tests pour toutes les valeurs de n >= 1,
    s'arrête quand le temps cumulé dépasse max_minutes minutes.
    """
    print("=" * 60)
    print("EXERCICE 1.1 - mystere-mod")
    print("=" * 60)
    print(f"{'n':>4} | {'Au mieux (µs)':>15} | {'Au pire (µs)':>13} | {'Moyenne (µs)':>13} | {'Nb tableaux':>11}")
    print("-" * 70)

    resultats = []
    n = 1

    while True:
        # Mesure du temps cumulé sur tous les tableaux de taille n
        temps_cumule = 0.0
        temps_min = float('inf')
        temps_max = 0.0
        temps_total = 0.0
        nb = 0

        for T in generer_tous_tableaux(n):
            debut = time.perf_counter()
            mystere_mod(T)
            fin = time.perf_counter()
            t = fin - debut
            temps_cumule += t
            if t < temps_min:
                temps_min = t
            if t > temps_max:
                temps_max = t
            temps_total += t
            nb += 1

        moy = temps_total / nb

        print(f"{n:>4} | {temps_min*1e6:>15.4f} | {temps_max*1e6:>13.4f} | {moy*1e6:>13.4f} | {nb:>11}")
        resultats.append((n, temps_min, temps_max, moy))

        # Condition d'arrêt APRÈS avoir terminé la valeur en cours
        if temps_cumule > max_minutes * 60:
            print(f"\n⏱ Temps cumulé pour n={n} : {temps_cumule:.1f}s > {max_minutes*60}s → arrêt.")
            break

        n += 1

    return resultats

if __name__ == "__main__":
    run_exercice_1_1()
    

