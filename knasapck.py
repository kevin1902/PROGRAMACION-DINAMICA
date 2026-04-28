"""
Problema 3 — Knapsack 0/1: Inversión en Startups
══════════════════════════════════════════════════
Presupuesto: $10M
Objetivo:    Maximizar el ROI seleccionando proyectos sin exceder el presupuesto.

Recurrencia:
  dp[i][w] = max(dp[i-1][w], roi[i] + dp[i-1][w - costo[i]])  si costo[i] <= w
  dp[i][w] = dp[i-1][w]                                        si costo[i] > w

Complejidad: O(n * W) en tiempo y espacio, donde n = proyectos, W = presupuesto.
Conexión real: Facebook Ads (presupuesto publicitario), Amazon (empaquetado en logística).
"""

# ─── Datos del problema ───────────────────────────────────────────
proyectos = ["HealthTech", "AI Startup", "GreenTech", "Fintech"]
roi       = [7, 9, 4, 6]   # Retorno de inversión ($M)
costo     = [3, 5, 2, 4]   # Costo de cada proyecto ($M)
presupuesto = 10            # Presupuesto total ($M)

n = len(proyectos)


# ─── Paso 1: Construir la tabla DP ────────────────────────────────
def construir_tabla(n, presupuesto, roi, costo):
    """Llena la tabla dp[i][w] con el ROI máximo alcanzable."""
    dp = [[0] * (presupuesto + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(presupuesto + 1):
            if costo[i - 1] <= w:
                incluir = roi[i - 1] + dp[i - 1][w - costo[i - 1]]
                dp[i][w] = max(dp[i - 1][w], incluir)
            else:
                dp[i][w] = dp[i - 1][w]

    return dp


# ─── Paso 2: Backtracking — hallar proyectos elegidos ────────────
def backtracking(dp, n, presupuesto, roi, costo, proyectos):
    """Recorre la tabla dp hacia atrás para identificar los proyectos seleccionados."""
    elegidos = []
    w = presupuesto

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:        
            elegidos.append(proyectos[i - 1])
            w -= costo[i - 1]

    return elegidos[::-1]                    


# ─── Ejecución ────────────────────────────────────────────────────
dp = construir_tabla(n, presupuesto, roi, costo)

# Mostrar tabla DP completa
print("Tabla DP (filas = proyectos, columnas = presupuesto 0..10):\n")
encabezado = "".rjust(14) + "".join(str(w).rjust(4) for w in range(presupuesto + 1))
print(encabezado)
print("-" * len(encabezado))

for i in range(n + 1):
    etiqueta = "∅ (ninguno)" if i == 0 else proyectos[i - 1]
    fila = etiqueta.ljust(14) + "".join(str(dp[i][w]).rjust(4) for w in range(presupuesto + 1))
    print(fila)

# Resultado óptimo
roi_maximo = dp[n][presupuesto]
elegidos = backtracking(dp, n, presupuesto, roi, costo, proyectos)
costo_total = sum(costo[proyectos.index(p)] for p in elegidos)

print(f"\n{'═' * 50}")
print(f"  ROI máximo alcanzable:  ${roi_maximo}M")
print(f"  Costo total invertido:  ${costo_total}M / ${presupuesto}M")
print(f"  Proyectos elegidos:     {', '.join(elegidos)}")
print(f"{'═' * 50}")
