"""Sesión 24 · Una consola para preguntar a partidas.db en SQL.

    python sql.py                  # escribir consultas a mano (termina con ;)
    python sql.py preguntas.sql    # ejecutar las consultas de un archivo
"""
import sqlite3
import sys

BD = "partidas.db"


def mostrar(cursor):
    """Imprime el resultado de una consulta como una tabla alineada."""
    if cursor.description is None:               # CREATE, INSERT, DELETE…
        print(f"(hecho · filas afectadas: {cursor.rowcount})\n")
        return
    cabecera = [c[0] for c in cursor.description]
    filas = [[("NULL" if v is None else str(v)) for v in fila] for fila in cursor.fetchall()]
    anchos = [max(len(x) for x in columna) for columna in zip(cabecera, *filas)]
    print("  ".join(c.ljust(a) for c, a in zip(cabecera, anchos)))
    print("  ".join("-" * a for a in anchos))
    for fila in filas:
        print("  ".join(v.ljust(a) for v, a in zip(fila, anchos)))
    print(f"({len(filas)} fila(s))\n")


def ejecutar(conexion, consulta):
    try:
        mostrar(conexion.execute(consulta))
        conexion.commit()
    except sqlite3.Error as error:
        print(f"Error: {error}\n")


def consultas_de(texto):
    """Separa un texto en consultas completas (terminadas en ;)."""
    actual = ""
    for linea in texto.splitlines(keepends=True):
        if linea.strip().startswith("--") and not actual.strip():
            continue                             # comentario suelto
        actual += linea
        if sqlite3.complete_statement(actual):
            yield actual.strip()
            actual = ""


def main():
    conexion = sqlite3.connect(BD)
    if len(sys.argv) == 2:
        with open(sys.argv[1], encoding="utf-8") as f:
            for consulta in consultas_de(f.read()):
                print(f"sql> {consulta}")
                ejecutar(conexion, consulta)
        return
    print(f"Conectado a {BD}. Termina cada consulta con ; · «salir» para terminar.")
    actual = ""
    while True:
        try:
            linea = input("sql> " if not actual else "...> ")
        except EOFError:
            break
        if not actual and linea.strip().lower() in ("salir", "exit", "quit"):
            break
        actual += linea + "\n"
        if sqlite3.complete_statement(actual):
            ejecutar(conexion, actual)
            actual = ""


if __name__ == "__main__":
    main()
