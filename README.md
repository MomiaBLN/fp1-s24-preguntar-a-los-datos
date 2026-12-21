# FP1 · Sesión 24 · Preguntar a los datos: introducción a las bases de datos

Fundamentos de la Programación I (AGCI1101) · Unidad 6: dónde viven los datos y cuánto cuesta usarlos.

En la sesión 23 respondimos a tres preguntas sobre `partidas.csv` con muchas líneas de Python. Hoy guardamos **las mismas 200 partidas** en una **base de datos** SQLite (un solo archivo, `partidas.db`) y hacemos las mismas preguntas en **SQL**, una línea por pregunta. No hay que instalar nada: Python ya trae SQLite.

Cada paso es una rama, y cada rama parte de la anterior. Cada paso tiene su *pull request* con el cambio a la vista:

| Rama | Paso | Actividad |
|---|---|---|
| `paso-0-inicio` (= `main`) | Punto de partida: el mismo `partidas.csv` de la sesión 23 | Actividad 1 |
| `paso-1-tabla` | **Tabla:** una columna por campo, cada una con su tipo | Actividad 1 |
| `paso-2-importar` | **Importar:** cada línea del CSV, una fila. ¿Qué pasa con las 5 defectuosas? | Actividad 1 |
| `paso-3-normas` | **Normas en la tabla:** `STRICT` y `CHECK`, con sus tests | Actividad 1 |
| `paso-4-preguntas` | **Preguntas en SQL:** récord, Zoe, media y top 5 | Actividad 2 |
| `paso-5-indices` | **Lo que hace la base de datos por nosotros:** índices | Actividad 3 |
| `extra-mas-preguntas` | Quién juega más, con `GROUP BY` (si sobra tiempo) | Margen |

Lo que hay que hacer en cada paso está en **`PASO.md`**.

## Dinámica: leer, explicar y mejorar

1. **Explicar.** En cada rama, contad con vuestras palabras qué hace lo nuevo (`git diff` con la rama anterior, o el *pull request* del paso) y por qué está ahí.
2. **Predecir y comprobar.** Antes de ejecutar, apuntad qué esperáis. Después, ejecutad.
3. **Mejorar.** Una propuesta por paso; vale más con un test nuevo (rojo → verde).

## Cómo se usa

```bash
git switch paso-1-tabla                  # cambiar de paso
pytest                                   # ejecutar los tests (desde el paso 3)
git diff paso-1-tabla paso-2-importar    # ver qué ha cambiado entre dos pasos
```

## Resultado esperado (igual que en la sesión 23)

- **195 partidas válidas y 5 descartadas.**
- Récord: **Íñigo, 9996**. Partidas de Zoe: **12**. Media de puntos: **5427,5**.

## Para seguir aprendiendo

- **[SQLBolt](https://sqlbolt.com)**: lecciones y ejercicios interactivos de SQL en el navegador, de lo más simple (`SELECT`) a lo más complejo (`JOIN`, `GROUP BY`, crear y modificar tablas). No hace falta cuenta.
