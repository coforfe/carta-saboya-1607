# La carta en cifra del duque de Saboya (1607): registro de trabajo

Biblioteca Nacional de España, Mss/1492, f. 299. La lectura está en `lectura_carta_saboya_1607.md`; la clave y el sistema, en `README.es.md`.

## Idea general

Copia de cronista. Unos 39 renglones de signos seguidos, sin separar palabras, con palabras en claro intercaladas. Recto (25 renglones, 888 signos) para hacer la clave; vuelto (14 renglones, 473 signos) apartado antes de transcribir (`resultados/reserva_v1.md`).

## Cómo se hizo la clave

1. Recocido simulado (`analisis/buscar_clave.py`, semillas 20390000-20390023) con cuartetos de letras del *Quijote* y un castigo para repartos de letras impropios del castellano. Salieron «cardenales», «Aldobrandino», «cristiandad».
2. Revisión signo a signo (`analisis/ajustar_signos.py`) y vuelta a las fotos. Se vio que una s con gancho, que se había confundido con el 5, vale p («particular», «propuestos»). Se separó en cuatro sitios del recto donde se veía bien.
3. Tabla cerrada en `analisis/tabla_1607.py` y predicción guardada en el historial antes de copiar el vuelto.

## Pruebas

### Prueba 1 · La clave cerrada en el folio apartado (2026-12-26)

- **Scripts:** `analisis/tabla_1607.py`, `analisis/prueba_reserva.py`
- **Semilla:** 20360002
- **Orden:** `python3 -I analisis/prueba_reserva.py . calibrar`, y después `... comprobar`
- **Resultados:** `resultados/prueba1_calibrar.json`, `resultados/prueba1_comprobar.json`
- **Predicción sellada:** `resultados/prediccion_1.md`

**Antes de mirar.** Menos del 3 % de signos sin valor; naturalidad por encima de -1,35 y mejor que 1.000 tablas barajadas; al menos el 30 % de las letras en palabras del *Quijote*, y más que cualquier barajada. Calibrado en el recto: -1,078 y 41 %.

**Resultado.** Sin valor, 0 de 473. Naturalidad, -1,149; la mejor barajada, -1,569. Letras en palabras, 32,3 %; la mejor barajada, 17,1 %. **Se cumplen las tres.** Pero del vuelto solo se entienden frases sueltas.

**Límite.** Quien copió el vuelto conocía ya la clave. En el vuelto la s con gancho se marcó una sola vez: puede haber más «p» leídas como «e».

## Decisiones

- Las palabras en claro intercaladas se dejan fuera del cálculo y se ponen en cursiva en la lectura.
- La lectura se ha cotejado letra a letra con la salida de la clave (`analisis/generar_textos.py`): las únicas diferencias son los trozos marcados «[…]» y la igualdad de u/v/y e i/y.

## Pendiente

- Revisión por una persona experta.
- Una segunda transcripción del vuelto, con mejor imagen si se puede.
- Comparar con la cifra de Saboya de 1606 (Tomokiyo, *Cryptiana*).
