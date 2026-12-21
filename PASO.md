# Paso 3 · Las normas, dentro de la tabla

**Actividad 1 · Del CSV a la tabla.**

`tabla.sql` ahora lleva las normas de la partida (las mismas de la sesión 23):

- `STRICT`: un valor que no es del tipo de la columna se rechaza («abc» no es un entero).
- `CHECK`: cada fila cumple la condición o no entra (puntos entre 0 y 9999, duración mayor que 0, fecha real, jugador no vacío).

```bash
python importar.py tabla.sql
pytest
```

Resultado: **195 guardadas y 5 rechazadas**. Tres las descarta **el programa** (ni siquiera tienen forma de fila) y dos **la base de datos** («abc» por el tipo, −50 por la norma).

**Pregunta:** entonces, ¿las rechaza la base de datos o hay que limpiarlas antes? ¿Qué test no se os habría ocurrido? (2026-11-31)

Siguiente: `git switch paso-4-preguntas`
