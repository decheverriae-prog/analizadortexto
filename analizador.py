"""
Analizador de Texto - Módulo principal.
Usa strings, sets, dicts, excepciones, funciones y clases (OOP).
"""


def normalize_text(text: str) -> str:
    """
    Normaliza el texto: minúsculas, sin espacios extra, sin puntuación común.
    Mantiene solo letras, números y espacios.
    Sin librerías externas de NLP; solo estándar de Python.
    """
    if not text or not isinstance(text, str):
        return ""
    # Minúsculas
    text = text.lower().strip()
    # Quitar puntuación común (.,;:!?()[]{}"') sin librerías externas
    puntuacion = ".,;:!?()[]{}\"'"
    limpio = []
    for c in text:
        if c in puntuacion:
            limpio.append(" ")
        elif c.isalnum() or c.isspace():
            limpio.append(c)
    # Unir y colapsar espacios extra
    resultado = "".join(limpio)
    return " ".join(resultado.split())


def tokenize(text: str) -> list[str]:
    """
    Tokeniza el texto normalizado: divide por espacios y devuelve lista de tokens.
    """
    if not text or not text.strip():
        return []
    return text.split()


class TextAnalyzer:
    """
    Analizador de texto que encapsula texto original, normalizado, tokens y conteos.
    Responsabilidad: cargar texto, analizarlo, generar reporte y responder consultas.
    """

    def __init__(self) -> None:
        self._texto_original: str = ""
        self._texto_normalizado: str = ""
        self._tokens: list[str] = []
        self._conteos: dict[str, int] = {}
        self._tokens_unicos: set[str] = set()

    def _cargar_desde_archivo(self, ruta: str) -> str:
        """Lee el contenido de un archivo .txt. Lanza excepciones ante errores."""
        if not ruta or not ruta.strip():
            raise ValueError("Ruta inválida: no se proporcionó ruta.")
        # Quitar espacios y comillas que Windows puede pegar al copiar ruta
        ruta = ruta.strip().strip('"').strip("'")
        if not ruta.lower().endswith(".txt"):
            raise ValueError("Ruta inválida: el archivo debe ser .txt")
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"Archivo no encontrado: {ruta}")
        except OSError as e:
            raise OSError(f"Error de lectura o ruta inválida: {e}") from e
        if not contenido or not contenido.strip():
            raise ValueError("El archivo está vacío.")
        return contenido

    def _cargar_desde_consola(self, linea_fin: str = "END") -> str:
        """
        Lee líneas desde consola hasta encontrar la línea especial (por defecto END).
        """
        lineas: list[str] = []
        while True:
            try:
                linea = input()
            except EOFError:
                break
            if linea.strip().upper() == linea_fin.upper():
                break
            lineas.append(linea)
        contenido = "\n".join(lineas)
        if not contenido.strip():
            raise ValueError("Texto vacío: no se ingresó contenido.")
        return contenido

    def load_from_file(self, ruta: str) -> None:
        """Carga el texto desde un archivo. Maneja errores con excepciones."""
        self._texto_original = self._cargar_desde_archivo(ruta)

    def load_from_console(self, linea_fin: str = "END") -> None:
        """Carga el texto desde consola hasta la línea END."""
        self._texto_original = self._cargar_desde_consola(linea_fin)

    def analyze(self) -> None:
        """
        Ejecuta el análisis: normaliza, tokeniza y calcula estructuras (dict conteos, set únicos).
        """
        self._texto_normalizado = normalize_text(self._texto_original)
        self._tokens = tokenize(self._texto_normalizado)
        # Dict para conteos
        self._conteos = {}
        for t in self._tokens:
            self._conteos[t] = self._conteos.get(t, 0) + 1
        # Set para únicos
        self._tokens_unicos = set(self._tokens)

    def report(self) -> None:
        """
        Imprime el reporte: total tokens, únicos, top 10, longitud promedio,
        palabra más larga y más corta (todas si hay empates).
        """
        if not self._tokens:
            print("No hay tokens para reportar.")
            return
        total = len(self._tokens)
        unicos = len(self._tokens_unicos)
        print("\n" + "=" * 50)
        print("REPORTE DE ANÁLISIS DE TEXTO")
        print("=" * 50)
        print(f"Conteo total de tokens: {total}")
        print(f"Conteo de tokens únicos: {unicos}")
        # Top 10 más frecuentes (token, count)
        ordenados = sorted(
            self._conteos.items(),
            key=lambda x: (-x[1], x[0]),
        )
        top10 = ordenados[:10]
        print("\nTop 10 tokens más frecuentes (token, count):")
        for token, count in top10:
            print(f"  {token!r}: {count}")
        # Longitud promedio
        longitudes = [len(t) for t in self._tokens]
        promedio = sum(longitudes) / len(longitudes)
        print(f"\nLongitud promedio de palabra: {promedio:.2f}")
        # Más larga y más corta (todas si empate)
        min_len = min(longitudes)
        max_len = max(longitudes)
        mas_cortas = [t for t in self._tokens_unicos if len(t) == min_len]
        mas_largas = [t for t in self._tokens_unicos if len(t) == max_len]
        print(f"Palabra(s) más corta(s): {sorted(mas_cortas)}")
        print(f"Palabra(s) más larga(s): {sorted(mas_largas)}")
        print("=" * 50 + "\n")

    def query(self, word: str) -> None:
        """
        Responde consulta para una palabra: frecuencia, porcentaje,
        y si es "rara" (frecuencia 1) o "común" (frecuencia >= 5).
        """
        if not self._tokens:
            print("No hay texto analizado para consultar.")
            return
        palabra = word.strip().lower()
        if not palabra:
            print("No se ingresó una palabra.")
            return
        # Normalizar la palabra para comparar con tokens
        palabra_norm = normalize_text(palabra)
        if " " in palabra_norm:
            # Si el usuario puso varias palabras, tomar la primera
            palabra_norm = palabra_norm.split()[0]
        total = len(self._tokens)
        freq = self._conteos.get(palabra_norm, 0)
        porcentaje = (freq / total * 100) if total else 0
        print(f"\nConsulta: {word.strip()!r}")
        print(f"  Frecuencia: {freq}")
        print(f"  Porcentaje respecto al total: {porcentaje:.2f}%")
        if freq == 0:
            print("  No aparece en el texto.")
        elif freq == 1:
            print("  Clasificación: rara (frecuencia = 1)")
        elif freq >= 5:
            print("  Clasificación: común (frecuencia >= 5)")
        else:
            print("  Clasificación: ni rara ni común (1 < frecuencia < 5)")
        print()

    def run_interactive_queries(self) -> None:
        """Bucle de consultas: el usuario ingresa palabras hasta escribir 'exit'."""
        print("Modo consulta. Escriba una palabra y Enter (o 'exit' para salir).")
        while True:
            try:
                entrada = input("Palabra> ").strip()
            except EOFError:
                break
            if not entrada:
                continue
            if entrada.lower() == "exit":
                print("Saliendo de consultas.")
                break
            self.query(entrada)


def main() -> None:
    """Punto de entrada: elige modo archivo o consola, analiza y permite consultas."""
    print("Analizador de Texto")
    print("1) Modo archivo (ruta a un .txt)")
    print("2) Modo consola (pegue el texto y termine con una línea que diga END)")
    eleccion = input("Elija 1 o 2: ").strip()

    analyzer = TextAnalyzer()

    if eleccion == "1":
        ruta = input("Ruta del archivo .txt: ").strip()
        try:
            analyzer.load_from_file(ruta)
        except (FileNotFoundError, ValueError, OSError) as e:
            print(f"Error: {e}")
            return
    elif eleccion == "2":
        print("Escriba o pegue el texto. En una línea aparte escriba END para terminar:")
        try:
            analyzer.load_from_console("END")
        except ValueError as e:
            print(f"Error: {e}")
            return
    else:
        print("Opción no válida.")
        return

    analyzer.analyze()
    analyzer.report()
    analyzer.run_interactive_queries()


if __name__ == "__main__":
    main()
