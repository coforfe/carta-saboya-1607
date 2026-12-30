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

### Prueba 1 repetida con una copia a ciegas (2026-12-28; repetición, sin predicción nueva)

- **Scripts:** `analisis/comparar_copias_v1.py`, `analisis/prueba_reserva_ciega.py`
- **Semilla:** 20360002 (la de la prueba 1)
- **Orden:** `python3 -I analisis/comparar_copias_v1.py .` y `python3 -I analisis/prueba_reserva_ciega.py .`
- **Resultados:** `resultados/transcripcion_v2_ciega.txt`, `resultados/comparar_copias_v1.txt`, `resultados/prueba1_comprobar_ciega.json`
- **Predicción sellada:** no; es la misma medida y el mismo umbral de la prueba 1.

**Cómo se hizo.** Un segundo lector (subagente, sesión de IA) copió los ff. 299r y 299v desde tiras con autocontraste
(`datos/derivados/copia_ciega/`), sin abrir la primera copia, la clave, los README ni las lecturas. Marcó con nombre propio formas que
la primera copia junta: `S` y `$` (= 5), `T` (= +), `9` (= q), `(` y `=`. Esa traducción se decidió viendo las dos copias juntas (inferido
de los cambios más frecuentes, no a ciegas).

**Resultado.** Acuerdo entre copias: 76,3 % de los signos con los nombres tal cual, 91,1 % traducidos y 92,8 % en las letras que da la
clave. En el vuelto: sin valor 0 de 472; naturalidad -1,014 (mejor barajada -1,515); letras en palabras 42,8 % (mejor barajada 19,1 %).
**Se cumplen las tres condiciones de la prueba 1, y por más margen.** Las dudas mayores: q/f, #/t, 4/D, 6/b y la «s con gancho» (p)
frente al 5 (e): el segundo lector no las separó, así que hay al menos cuatro «p» leídas como «e».

**Límite.** Los dos lectores son sesiones de IA. El tramo tachado de r02 y los signos repasados quedan dudosos en las dos copias.

### Texto único de las dos copias (2026-12-29; edición, con ocho previsiones escritas antes de medir)

- **Scripts:** `analisis/situar_signos.py`, `juicio_texto_unico.py`, `juicio_texto_unico_2.py`, `juicio_horquilla.py`, `texto_unico.py`, `medir_texto_unico.py`, `medir_letras_que_faltan.py`, `medir_aumenta.py`, `edicion_v2.py`, `comparar_lecturas.py`
- **Semilla:** 20360008 en `medir_aumenta.py`; las hojas de los lectores, con las semillas que llevan sus scripts
- **Orden:** `python3 -I analisis/texto_unico.py . escribir`; `medir_texto_unico.py . antes` y `... despues`; `medir_letras_que_faltan.py .`; `medir_aumenta.py .`; `edicion_v2.py .`
- **Resultados:** `resultados/transcripcion_v3_unica.txt`, `juicio_*`, `medida_*`, `edicion_v2.txt`, `edicion_v2_correcciones.tsv`, `lectura_independiente_v1.txt`, `comparar_lecturas.txt`
- **Previsiones:** `analisis/protocolo_texto_unico.md`, con sus añadidos; cada una, en un commit anterior a su medida

**Antes de mirar.** Lo pidió Dan Bourdeau en el aviso 4274: un solo texto, mirando la foto solo donde las copias difieren. Previsión principal: en el f. 299v, naturalidad de -1,014 o mejor y 42,8 % o más de letras en palabras (la mejor copia).

**Resultado.** -0,988 y 46,9 %: se cumple. En el f. 299r, -1,044 y 39,9 % (copia A: -1,078 y 41,0 %; copia B: -1,156 y 35,7 %): mejora la naturalidad, no las palabras. Las otras siete previsiones: se cumplen la 2, 3, 4, 5 y 8;
la 6, a medias («ss» queda segunda tras «s»); la 7, en dos de tres (la Ω no es la que más gana con «j»: queda cuarta).

**Lectura.** Con la clave v2, 861 de 892 signos del f. 299r y 460 de 475 del f. 299v dan la letra que pide la palabra. En palabras enteras sin corchetes: 713 de 907 letras (78,6 %) y 394 de 485 (81,2 %). Un lector que solo recibió las letras
de la clave difería en seis sitios; se adoptaron tres de los suyos (r06, y dos en r12). Propuso por su cuenta que *aumenta* es «que», *Jusepe* el rey y *azer* el rey de Francia.

**Límite.** No es una prueba con texto apartado. Las previsiones 3 a 8 salieron de leer el contexto. Dos signos valen dos letras, y eso da margen. Todos los lectores son modelos de Claude.

**Comprobación externa.** Pastor, *Historia de los papas* (edición inglesa en línea, vista el 2026-12-29): en la primavera de 1605 Gondi y Carlos de Lorena estaban en Francia; Colonna, Guevara, Sandoval, Zapata y Ginnasi, en España; Aldobrandini proponía
a Ginnasi a los españoles. No se usó para la lectura: se buscó después (aunque un modelo de lenguaje puede conocer esa historia).

### Repaso de los huecos (2026-12-30; edición, con cuatro previsiones escritas antes de mirar)

- **Scripts:** `analisis/juicio_huecos.py`, `texto_unico_v4.py`, `medir_valores_que_faltaban.py`, `tabla_1607_v3.py`, `edicion_v3.py`, `figura_huecos.py`
- **Orden:** `python3 -I analisis/texto_unico_v4.py .`; `medir_valores_que_faltaban.py .`; `edicion_v3.py .`; `generar_textos.py .`
- **Resultados:** `resultados/juicio_huecos_*`, `transcripcion_v4_unica.txt`, `medida_valores_que_faltaban.json`, `edicion_v3.txt`, `edicion_v3_correcciones.tsv`, `edicion_v3_cuentas.json`
- **Previsiones:** `analisis/protocolo_texto_unico.md`, sexto añadido (commits 7d761f4 y 52404aa, anteriores a las respuestas)

**Resultado.** Se cumplen las previsiones 9 a 12. Doce signos cambian: r03 (dos), r05, r07, r08, r10, r12, r13, r24, v01, v03 y v10. La Ω vale también x/j (4 de 5 palabras, p = 0,0018) y la cruz, g (3 de 3, p = 0,0045).

**Lectura.** Dan la letra que pide la palabra 868 de 891 signos del f. 299r y 469 de 475 del f. 299v. En palabras limpias: 745 de 904 letras (82,4 %) y 426 de 485 (87,8 %); en total, 1.171 de 1.389 (84,3 %) y 294 de 327 palabras (89,9 %).
Con la clave v2 serían 1.146 (82,5 %). Con los cuatro borrones, 1.200 (86,4 %). Las formas italianas (di, dal, di eser) son 11 letras. Una palabra con un signo de sobra dentro no cuenta como limpia.

**Límite.** Dos cosas se añadieron después de abrir las respuestas (los bordes de los trozos y las cuatro palabras con borrón, que se cuentan aparte). Los valores x/j y g salieron de leer la carta. Cuatro lectores, todos modelos de Claude.

## Decisiones

- Las palabras en claro intercaladas se dejan fuera del cálculo y se ponen en cursiva en la lectura.
- La lectura se ha cotejado letra a letra con la salida de la clave (`analisis/generar_textos.py`): las únicas diferencias son los trozos marcados «[…]» y la igualdad de u/v/y e i/y.

## Pendiente

- Revisión por una persona experta.
- Una lectura humana de los signos dudosos. La segunda copia a ciegas (2026-12-28) el texto único (2026-12-29) y el repaso de los huecos (2026-12-30) ya están hechos.
- Explicar *ple*, el trozo de r02-r03 y el signo suelto al final de r18.
- Comparar con la cifra de Saboya de 1606 (Tomokiyo, *Cryptiana*).
