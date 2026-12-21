# Extra · Más preguntas

**Si sobra tiempo.** ¿Quién juega más? En la sesión 23 hizo falta un diccionario y un bucle; aquí, `GROUP BY`:

```sql
SELECT jugador, COUNT(*) AS partidas FROM partidas GROUP BY jugador ORDER BY partidas DESC LIMIT 3;
```

Resultado: Paula 24, Begoña 22, Íñigo 20.

**Probad a romperlo:** meted a mano una partida inválida y leed el error.

```sql
INSERT INTO partidas VALUES ('Ana', 12000, '2026-12-21', 300);
```
