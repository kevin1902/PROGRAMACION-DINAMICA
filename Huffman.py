# ============================================================
# PROBLEMA 2 — Huffman: Compresión de logs de un servidor
# Palabras: ERROR(45), INFO(120), WARN(30), DEBUG(80), TRACE(15)
# Complejidad: O(n log n)  donde n = número de símbolos
# ============================================================
import heapq

class Nodo:
    """Cada nodo guarda frecuencia, símbolo (hojas) e hijos."""
    def __init__(self, freq, simbolo=None, izq=None, der=None):
        self.freq = freq
        self.simbolo = simbolo
        self.izq = izq
        self.der = der

    def __lt__(self, otro):          
        return self.freq < otro.freq


# ── 1. Construcción del árbol ─────────────────────
def construir_arbol(frecuencias):
    """Construye el árbol de Huffman y muestra cada paso."""
    heap = [Nodo(freq, sym) for sym, freq in frecuencias.items()]
    heapq.heapify(heap)

    print(f"\n{'='*55}")
    print("  CONSTRUCCIÓN DEL ÁRBOL DE HUFFMAN (paso a paso)")
    print(f"{'='*55}")
    print(f"  Cola inicial: {[(n.simbolo, n.freq) for n in sorted(heap)]}\n")

    paso = 1
    while len(heap) > 1:
        izq = heapq.heappop(heap)               
        der = heapq.heappop(heap)                
        nuevo = Nodo(izq.freq + der.freq, izq=izq, der=der)
        heapq.heappush(heap, nuevo)

        
        etiq_izq = izq.simbolo or f"({izq.freq})"
        etiq_der = der.simbolo or f"({der.freq})"
        print(f"  Paso {paso}: fusionar {etiq_izq}({izq.freq}) + "
              f"{etiq_der}({der.freq}) → nodo({nuevo.freq})")
        paso += 1

    print()
    return heap[0]  # raíz del árbol


# ── 2. Asignar códigos binarios ───────────────────
def asignar_codigos(nodo, prefijo="", codigos=None):
    """Recorre el árbol y asigna 0 (izq) / 1 (der) a cada símbolo."""
    if codigos is None:
        codigos = {}
    if nodo.simbolo:                             
        codigos[nodo.simbolo] = prefijo or "0"
    else:
        asignar_codigos(nodo.izq, prefijo + "0", codigos)
        asignar_codigos(nodo.der, prefijo + "1", codigos)
    return codigos


# ── 3. Calcular bits y ahorro ─────────────────────
def calcular_ahorro(frecuencias, codigos):
    """Compara bits sin comprimir vs. comprimidos con Huffman."""
    n = len(frecuencias)
    total_palabras = sum(frecuencias.values())

    
    bits_fijo = (n - 1).bit_length()             
    bits_sin = total_palabras * bits_fijo

    
    bits_con = sum(frecuencias[s] * len(codigos[s]) for s in frecuencias)

    ahorro = (1 - bits_con / bits_sin) * 100
    return bits_fijo, bits_sin, bits_con, ahorro


#  EJECUCIÓN PRINCIPAL

# Frecuencias del log del servidor
frecuencias = {
    "ERROR": 45,
    "INFO":  120,
    "WARN":  30,
    "DEBUG": 80,
    "TRACE": 15
}

# Paso 1: Construir el árbol
raiz = construir_arbol(frecuencias)

# Paso 2: Obtener códigos binarios
codigos = asignar_codigos(raiz)

print(f"{'='*55}")
print("  TABLA DE CÓDIGOS HUFFMAN")
print(f"{'='*55}")
print(f"  {'Palabra':<10} {'Frecuencia':>10} {'Código':>10} {'Bits':>6}")
print(f"  {'─'*40}")
for palabra in sorted(codigos, key=lambda s: len(codigos[s])):
    freq = frecuencias[palabra]
    cod = codigos[palabra]
    print(f"  {palabra:<10} {freq:>10} {cod:>10} {len(cod):>6}")
print()

# Paso 3: Calcular ahorro
bits_fijo, bits_sin, bits_con, ahorro = calcular_ahorro(frecuencias, codigos)

print(f"{'='*55}")
print("  ANÁLISIS DE COMPRESIÓN")
print(f"{'='*55}")
print(f"  Total de palabras en el log: {sum(frecuencias.values())}")
print(f"  Sin comprimir:  {bits_fijo} bits/palabra × {sum(frecuencias.values())} = {bits_sin} bits")
print(f"  Con Huffman:     {bits_con} bits (longitud variable)")
print(f"  ─────────────────────────────────────")
print(f"  💾 Ahorro de espacio: {ahorro:.2f}%")
print()

# Paso 4: Complejidad
print(f"{'='*55}")
print("  ANÁLISIS DE COMPLEJIDAD")
print(f"{'='*55}")
print("  • Tiempo:  O(n log n), n = cantidad de símbolos")
print("    → heapify O(n) + n extracciones/inserciones O(log n)")
print("  • Espacio: O(n), para el árbol y la tabla de códigos")
print("  • Huffman es óptimo para códigos libres de prefijo")
print(f"{'='*55}")
print()


print(f"{'='*55}")
print("  🌐 CONEXIÓN CON LA VIDA REAL")
print(f"{'='*55}")
print("  • Netflix usa Huffman para comprimir streams de video (H.264/H.265)")
print("  • Formatos ZIP, GZIP y PNG usan Huffman internamente")
print("  • Los servidores comprimen logs masivos para ahorrar almacenamiento")
print("  • Sin Huffman, almacenar petabytes de logs sería inviable")
print(f"{'='*55}")
