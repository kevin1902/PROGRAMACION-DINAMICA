# ============================================================
# PROBLEMA 1 — Algoritmo Greedy: Cajero Automático
# Dispensar $87,500 COP con la menor cantidad de billetes
# Complejidad: O(n) donde n = número de denominaciones
# ============================================================

def cajero_greedy(monto, billetes):
    """Devuelve la lista de (billete, cantidad) usando estrategia greedy."""
    resultado = []
    for billete in billetes:               
        if monto >= billete:
            cantidad = monto // billete     
            monto -= cantidad * billete     
            resultado.append((billete, cantidad))
    return resultado, monto                 


def mostrar_traza(monto, billetes):
    """Muestra paso a paso cómo el greedy selecciona los billetes."""
    print(f"\n{'='*50}")
    print(f"  TRAZA GREEDY — Monto: ${monto:,} COP")
    print(f"  Billetes disponibles: {billetes}")
    print(f"{'='*50}")

    restante = monto
    total_billetes = 0

    for i, billete in enumerate(billetes, 1):
        cantidad = restante // billete
        if cantidad > 0:
            restante -= cantidad * billete
            total_billetes += cantidad
            print(f"  Paso {i}: ${billete:>6,} × {cantidad} = ${billete*cantidad:>7,}  |  Restante: ${restante:,}")
        else:
            print(f"  Paso {i}: ${billete:>6,} × 0 (no cabe)        |  Restante: ${restante:,}")

    print(f"{'─'*50}")
    if restante == 0:
        print(f"   Dispensado exacto con {total_billetes} billetes")
    else:
        print(f"   No se pudo dispensar exacto. Residuo: ${restante:,}")
    print()


# ── 1. Caso original ──────────────────────────────
billetes_originales = [50000, 20000, 10000, 5000, 1000]
mostrar_traza(87500, billetes_originales)

# ── 2. ¿Qué pasa si agregamos billete de $7000? ──
# El greedy NO siempre es óptimo con denominaciones arbitrarias.
# Ejemplo: $14,000 con [10000, 7000, 1000]
#   Greedy: 10000×1 + 1000×4 = 5 billetes
#   Óptimo: 7000×2            = 2 billetes
print("="*50)
print("  ANÁLISIS: ¿Qué pasa con billete de $7,000?")
print("="*50)

billetes_con_7000 = [50000, 20000, 10000, 7000, 5000, 1000]
mostrar_traza(87500, billetes_con_7000)

# Contraejemplo donde el greedy falla con $7000
print("  ⚠️  Contraejemplo: dispensar $14,000")
mostrar_traza(14000, [10000, 7000, 1000])
print("  → Óptimo real: 7000 × 2 = 2 billetes (greedy da 5)")

# ── 3. Complejidad ────────────────────────────────
print(f"\n{'='*50}")
print("  ANÁLISIS DE COMPLEJIDAD")
print(f"{'='*50}")
print("  • Tiempo:  O(n), n = cantidad de denominaciones")
print("    → Un solo recorrido por la lista de billetes")
print("  • Espacio: O(n), para almacenar el resultado")
print("  • El greedy es óptimo cuando las denominaciones")
print("    son 'canónicas' (cada una divide a la siguiente)")
print(f"{'='*50}")
