# Paso 5 · Lo que hace la base de datos por nosotros

**Actividad 3 (25 min).** Puesta en común.

1. **¿Quién hace el bucle?** Comparad `preguntas.py` de la sesión 23 (bucles a mano) con `preguntas.sql`. En la consulta se dice **qué** se quiere, no **cómo** buscarlo.
2. **El esquema de la sesión 16:** cliente → acción → servidor → SQL → base de datos. Ahora sabéis qué viaja en la flecha SQL.
3. **Cuánto cuesta.** La base de datos vive en disco, como el CSV, pero organiza los datos (**índices**) para no recorrerlo todo en cada pregunta.

   ```bash
   python sql.py indices.sql
   ```

   Primero `SCAN partidas` (recorre toda la tabla); con el índice, `SEARCH partidas USING INDEX`.

**Cierre:** fin de la unidad 6 y de los contenidos nuevos. Mastermind: jueves 7 de enero, 23:59.

Si sobra tiempo: `git switch extra-mas-preguntas`
