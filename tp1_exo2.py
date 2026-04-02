"""
TP1 - CAA L3 MIAGE Nantes
Exercice 1.2 : MaxSomme1 / MaxSomme2 / MaxSomme3
"""

import time
import random


# ─────────────────────────────────────────────────────────────
# ALGORITHMES
# ─────────────────────────────────────────────────────────────

def max_somme_1(T):
    """O(n³) : 3 boucles imbriquées, recalcul complet à chaque fois."""
    n = len(T)
    max_s = T[0]
    for i in range(n):
        for j in range(i, n):
            s = 0
            for k in range(i, j + 1):
                s += T[k]
            if s > max_s:
                max_s = s
    return max_s


def max_somme_2(T):
    """O(n²) : 2 boucles, somme incrémentale (pas de recalcul)."""
    n = len(T)
    max_s = T[0]
    for i in range(n):
        s = 0
        for j in range(i, n):
            s += T[j]
            if s > max_s:
                max_s = s
    return max_s


def max_somme_3(T):
    """O(n) : algorithme de Kadane (programmation dynamique)."""
    max_s   = T[0]
    current = T[0]
    for x in T[1:]:
        current = max(x, current + x)
        if current > max_s:
            max_s = current
    return max_s


# ─────────────────────────────────────────────────────────────
# GÉNÉRATION
# ─────────────────────────────────────────────────────────────

def generer_tableau(n):
    """
    Tableau de n entiers dans [-n//2, n//2] \ {0},
    avec au moins un positif et un négatif.
    """
    valeurs = [v for v in range(-n // 2, n // 2 + 1) if v != 0]
    while True:
        T = random.choices(valeurs, k=n)
        if any(v > 0 for v in T) and any(v < 0 for v in T):
            return T


# ─────────────────────────────────────────────────────────────
# BENCH
# ─────────────────────────────────────────────────────────────

def bench(algo, tableaux):
    """
    Mesure algo sur chaque tableau.
    Retourne (t_min, t_max, t_moy, t_cumule) en secondes.
    La génération des tableaux est exclue du temps mesuré.
    """
    t_min = float('inf')
    t_max = 0.0
    t_sum = 0.0

    for T in tableaux:
        t0 = time.perf_counter()
        algo(T)
        t1 = time.perf_counter()
        t  = t1 - t0
        t_sum += t
        if t < t_min: t_min = t
        if t > t_max: t_max = t

    return t_min, t_max, t_sum / len(tableaux), t_sum


# ─────────────────────────────────────────────────────────────
# RUN
# ─────────────────────────────────────────────────────────────

def run_exercice_1_2(nb_tableaux=200, pas=500, n_max=100_000, max_minutes=3):
    algos = [
        ("MaxSomme1", max_somme_1),
        ("MaxSomme2", max_somme_2),
        ("MaxSomme3", max_somme_3),
    ]

    resultats = {name: [] for name, _ in algos}
    stopped   = {name: False for name, _ in algos}

    # ── en-tête ──
    print("=" * 80)
    print("EXERCICE 1.2 – MaxSomme1 / MaxSomme2 / MaxSomme3")
    print(f"200 tableaux aléatoires par n, pas de 500, limite {max_minutes} min par algo")
    print("=" * 80)
    print(f"{'n':>7} | {'MS1 moy (ms)':>13} | {'MS1 pire (ms)':>13} | {'MS2 moy (ms)':>13} | {'MS2 pire (ms)':>13} | {'MS3 moy (µs)':>13}")
    print("-" * 80)

    n = pas
    while n <= n_max:
        # Générer les 200 tableaux UNE SEULE FOIS (hors mesure)
        tableaux = [generer_tableau(n) for _ in range(nb_tableaux)]

        row = {name: None for name, _ in algos}

        for name, algo in algos:
            if stopped[name]:
                continue
            t_min, t_max, t_moy, t_cum = bench(algo, tableaux)
            resultats[name].append((n, t_min, t_max, t_moy))
            row[name] = (t_min, t_max, t_moy, t_cum)

            if t_cum > max_minutes * 60:
                stopped[name] = True
                print(f"  ⏱  {name} arrêté à n={n} (cumulé {t_cum:.1f}s > {max_minutes*60}s)")

        # Affichage de la ligne
        def fmt_ms(r, idx):
            if r is None: return f"{'—':>13}"
            return f"{r[idx]*1e3:>13.4f}"
        def fmt_us(r, idx):
            if r is None: return f"{'—':>13}"
            return f"{r[idx]*1e6:>13.4f}"

        ms1 = row["MaxSomme1"]
        ms2 = row["MaxSomme2"]
        ms3 = row["MaxSomme3"]
        print(f"{n:>7} | {fmt_ms(ms1,2)} | {fmt_ms(ms1,1)} | {fmt_ms(ms2,2)} | {fmt_ms(ms2,1)} | {fmt_us(ms3,2)}")

        if all(stopped[name] for name, _ in algos):
            break
        n += pas

    # ── résumé ──
    print("\n✓ Résumé :")
    for name, _ in algos:
        data = resultats[name]
        if data:
            print(f"   {name} : {len(data)} valeurs testées  (n max = {data[-1][0]})")
        else:
            print(f"   {name} : aucune valeur")

    return resultats


if __name__ == "__main__":
    run_exercice_1_2()