-- Las preguntas de la sesión 23, una consulta cada una.

-- ¿Cuántas partidas hay?
SELECT COUNT(*) FROM partidas;

-- El récord
SELECT jugador, puntos FROM partidas ORDER BY puntos DESC LIMIT 1;

-- Partidas de Zoe
SELECT COUNT(*) FROM partidas WHERE jugador = 'Zoe';

-- Media de puntos
SELECT AVG(puntos) FROM partidas;

-- Top 5
SELECT jugador, puntos, fecha FROM partidas ORDER BY puntos DESC LIMIT 5;

-- Extra: quién juega más
SELECT jugador, COUNT(*) AS partidas FROM partidas GROUP BY jugador ORDER BY partidas DESC LIMIT 3;
