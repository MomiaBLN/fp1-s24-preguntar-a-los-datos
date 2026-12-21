# Paso 2 · Importar

**Actividad 1 · Del CSV a la tabla (15 min).**

`importar.py` crea `partidas.db` con la tabla de `tabla.sql` y mete cada línea del CSV como una fila.

1. **Predicción.** ¿Qué pasa con las cinco líneas defectuosas? ¿Las rechaza la base de datos o hay que limpiarlas antes?
2. **Comprobación.**

   ```bash
   python importar.py tabla.sql
   ```

   Resultado: **197 filas guardadas** y solo 3 rechazadas, y las 3 las rechaza **el programa** porque no tienen 4 campos. «abc» y −50 **entran**. ¿Por qué no se ha quejado la base de datos?

Siguiente: `git switch paso-3-normas`
