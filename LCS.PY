"""
Problema 4 — LCS: Control de versiones de código fuente
════════════════════════════════════════════════════════
Cadenas:
  v1: "DEPLOY-PROD-DB-01"
  v2: "DEVELOP-DEBUG-01"

Recurrencia:
  dp[i][j] = dp[i-1][j-1] + 1              si v1[i-1] == v2[j-1]
  dp[i][j] = max(dp[i-1][j], dp[i][j-1])   si v1[i-1] != v2[j-1]

Complejidad: O(m * n) en tiempo y espacio, donde m = len(v1), n = len(v2).
Conexión real: Git usa LCS para calcular diffs, Spotify detecta covers de canciones.
"""

# ─── Datos del problema ───────────────────────────────────────────
v1 = "DEPLOY-PROD-DB-01"
v2 = "DEVELOP-DEBUG-01"

m, n = len(v1), len(v2)


# ─── Paso 1: Construir la tabla DP ────────────────────────────────
def construir_tabla(v1, v2, m, n):
    """Llena la tabla dp[i][j] con la longitud de la LCS hasta v1[:i] y v2[:j]."""
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if v1[i - 1] == v2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp


# ─── Paso 2: Backtracking — reconstruir la subsecuencia ──────────
def backtracking(dp, v1, v2, m, n):
    """Recorre la tabla dp hacia atrás para reconstruir la LCS."""
    lcs = []
    i, j = m, n

    while i > 0 and j > 0:
        if v1[i - 1] == v2[j - 1]:          
            lcs.append(v1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:  
            i -= 1
        else:                                 
            j -= 1

    return "".join(reversed(lcs))


# ─── Ejecución ────────────────────────────────────────────────────
dp = construir_tabla(v1, v2, m, n)

# Mostrar tabla DP completa
print("Tabla DP (filas = v1, columnas = v2):\n")
encabezado = "".rjust(6) + "  ∅" + "".join(c.rjust(3) for c in v2)
print(encabezado)
print("-" * len(encabezado))

for i in range(m + 1):
    etiqueta = " ∅" if i == 0 else f" {v1[i - 1]}"
    fila = etiqueta.rjust(6) + "".join(str(dp[i][j]).rjust(3) for j in range(n + 1))
    print(fila)

# Resultado
lcs = backtracking(dp, v1, v2, m, n)

print(f"\n{'═' * 50}")
print(f"  LCS encontrada:   \"{lcs}\"")
print(f"  Longitud de LCS:  {len(lcs)}")
print(f"  v1:               \"{v1}\"")
print(f"  v2:               \"{v2}\"")
print(f"{'═' * 50}")

# ─── Interpretación en el contexto de versionado ─────────────────
print(f"""
¿Qué significa esta LCS en el contexto del versionado?
───────────────────────────────────────────────────────
La LCS "{lcs}" representa la parte común entre ambas versiones
del archivo de configuración. En un sistema de control de versiones
como Git, esta subsecuencia identifica las líneas o caracteres que
NO cambiaron entre commits. Todo lo que NO está en la LCS es lo que
se modificó (diff). Esto permite a Git mostrar exactamente qué
cambió entre v1 y v2, optimizando la revisión de código.
""")
