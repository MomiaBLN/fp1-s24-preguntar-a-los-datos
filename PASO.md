# Paso 4 · Las mismas preguntas en SQL

**Actividad 2 (35 min).** Abrid la consola y escribid una consulta por pregunta. Cada consulta termina en `;`; `salir` para terminar.

```bash
python importar.py tabla.sql   # si no tenéis partidas.db
python sql.py
```

- El **récord**.
- Las **partidas de Zoe**.
- La **media de puntos**.
- El **top 5**, con `ORDER BY` y `LIMIT`.

Las respuestas deben coincidir con las de la sesión 23: **Íñigo 9996 · Zoe 12 · media 5427,5**. Si no coinciden, ¿quién tiene razón?

Para comprobarlo: `python sql.py preguntas.sql` ejecuta las consultas de referencia, y `pytest` pasa los tests.

**Para pensar:** volved a la tabla sin normas (`git show paso-2-importar:tabla.sql > sin_normas.sql` y `python importar.py sin_normas.sql`) y preguntad el récord. ¿Por qué sale «Hugo, abc»?

Siguiente: `git switch paso-5-indices`
