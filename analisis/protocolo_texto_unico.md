# Un solo texto a partir de las dos copias (Saboya, ff. 299r-299v): reglas y predicción · 2026-12-29

Escrito y guardado (commit local) antes de juzgar ninguna diferencia. Lo pidió Daniel Bourdeau en Cyphersolver (aviso 4274, 29-XII-2026): mirar la foto
solo donde las dos copias difieren y hacer un texto único.

## Qué se compara

- Copia A: `transcripcion_v1_trabajo.txt` y `transcripcion_v1_reserva.txt`. Copia B, a ciegas: `transcripcion_v2_ciega.txt`. Ninguna se corrige.
- B dio otros nombres a formas que A junta (S y $ = 5, T = +, 9 = q, ( = n, = = +). Se traducen, como en `comparar_copias_v1.py`.
- Las dos se alinean signo a signo (`analisis/juicio_texto_unico.py`). Cada sitio en que difieren es una pregunta.

- **Repaso.** La confusión más frecuente entre las copias es rombo/♀ (A/L en la clave). Por eso se preguntan también todos los rombos en que A y B
  coinciden (rombo o ♀). El criterio es de forma y vale para todos, no solo para los que leen mal.
- El «9» de la copia B («círculo con rabo, sin cruz») no se traduce: se pregunta si es rombo o ♀.

## Cómo se decide

- Lectores nuevos (sesiones de IA) ven, para cada pregunta, el trozo de la foto y las dos opciones **dibujadas con muestras de la misma mano**, sacadas de
  sitios en que A y B coinciden. No ven nombres de signos, la clave, las lecturas, ni cuál de las copias da cada opción (orden sorteado, semilla 20360010).
- Van mezclados 24 controles: sitios en que A y B coinciden, con una opción falsa tomada de las confusiones habituales. Si un lector falla más de 4, su juicio no vale.
- Contestan dos lectores que no se ven, con distinto sorteo. Donde no coincidan contesta un tercero y vale la mayoría.
- El texto único toma lo que coincide y, donde no, lo que digan los lectores. Sin mayoría queda la copia B, hecha a ciegas, marcada como dudosa.
  **No se decide por el sentido.** Lo que luego pida el sentido va en la lectura, entre corchetes, no en el texto único.

## Predicciones

La clave (`tabla_1607.py`) no se toca. Medidas, las de la prueba 1, en el f. 299v: naturalidad y letras dentro de palabras del *Quijote*.
Antes: copia A, −1,149 y 32,3 %; copia B, −1,014 y 42,8 %.

1. **Texto único en el f. 299v:** naturalidad ≥ −1,014 y letras en palabras ≥ 42,8 %, es decir, no peor que la mejor copia.
   La refuta quedar en alguna de las dos por debajo de la copia A. Entre medias, dudosa.
2. **La «s con gancho» (S = p).** La copia A la distinguió del 5 en seis sitios; la copia B, no. Se piden a ciegas, mezclados con 30 cincos, y el lector separa
   los que tienen un gancho por debajo. Se predice que **no** se sostiene: el lector no señala al menos 5 de los 6 con menos del 15 % de los cincos.
3. **El 5 vale «e» o «p».** Si la copia confunde los dos signos, al dejar que cada 5 valga «e» u otra letra, la que más debe mejorar el f. 299v es la «p».
   Se prueba con todas las letras. Se predice que la «p» queda la primera. La refuta quedar fuera de las tres primeras.
   **Aviso:** esta idea salió de mirar la salida del f. 299v («no se euede», «eienso que ay eoco»). El cálculo no se ha hecho todavía, pero no es una
   predicción a ciegas.

## Límites conocidos

Todos los lectores son sesiones del mismo tipo de programa. La foto tiene unos 25 píxeles por signo. Es la copia de un cronista, no el original.

## Añadido el mismo día: el 5 sencillo y el doble (escrito antes de clasificarlos y de medir)

- **Resultado de la predicción 2:** se cumple. El lector solo señaló 2 de las 6 «s con gancho» de la copia A. A cambio vio otra clase, sin que se le
  dijera nada: una S de trazo **doble** (§). La copia B ya la había separado con el nombre «$», y al comparar las copias se juntó con el 5 por error nuestro.
- **Qué se hace.** Se recortan todos los signos que la copia A llama 5 o S. Dos lectores que no ven la clave, ni los renglones, ni qué dijo cada copia
  dicen cuáles son dobles. Cuenta como doble lo que digan los dos; con uno solo, dudoso (se trata como sencillo).
- **Predicción 4.** La § no vale «e», sino **«a»**: de todas las letras, la «a» es la que da mejor naturalidad con las dobles, en los dos folios juntos.
  La refuta quedar fuera de las tres primeras.
  **Aviso:** la idea salió de mirar unos ocho de los «$» de la copia B en su contexto («que gast§r no seria», «particul§r», «y §fecionados»). No es a ciegas; la
  clasificación por la forma, sí.
- La predicción 3 (el 5 vale «e» o «p») se mide sobre los 5 sencillos.

## Segundo añadido (escrito tras el juicio de los lectores 1 y 2, antes de clasificar «6, b, v» y de medir)

- **Juicio:** controles 24/24 los dos lectores; coinciden en 152 de 161. Las S dobles: los dos señalan los mismos 19 signos de 175, sin un desacuerdo.
- **Quedan 21 sitios** sin mayoría o con «ninguna»: casi siempre los dos ven un signo que ninguna copia recogió. En vez del tercer lector previsto, que solo
  podría elegir entre a) y b), dos lectores nuevos dicen qué signos ven con una cartilla numerada de muestras. Si coinciden, eso queda; si no, y uno de los
  dos coincide con el lector 1 o 2, queda eso; si no, la copia B, como dudoso.
- **6, b, v.** Dos lectores ordenan a ciegas por su forma todos los signos que la copia A llama 6, b o v. Queda la clase en que coincidan; si no, la de la copia A.
- **Predicción 5.** Los signos «b» de la copia A que tengan forma de v no valen «u», como dice la tabla sellada, sino **«i/y»**, como la v. De todas las letras, la «i» es
  la que da mejor naturalidad en ellos. La refuta quedar fuera de las tres primeras.
- **Predicción 6.** La raya encima **dobla la letra**: ♀ con raya = «ll» y Ω con raya = «ss». Entre todas las letras, sencillas y dobles (36 valores), «ll» y «ss» quedan
  las primeras. La refuta quedar fuera de las tres primeras.
- **Aviso.** Las dos ideas salen de mirar los sitios en su contexto («partbcular», «serubcuo», «entre eFos», «a eFos los que tienen»): no son a ciegas. Las clases de forma, sí.
- La tabla sellada `tabla_1607.py` no se toca. Si se cumplen, los valores nuevos van en una tabla aparte (`tabla_1607_v2.py`), y con ella se vuelve a medir.
  Eso es edición, no una prueba nueva de la clave: ya no queda texto apartado.

## Tercer añadido (antes de medir)

- **Cartilla:** en 17 de los 21 sitios los lectores 3 y 4 ven lo mismo. Lo que describen con palabras se pasa a signos en `texto_unico.py` (`DESCRITO`), con el motivo.
- **6, b, v:** los dos lectores coinciden en 82 de 88. La «b» no es un signo: 10 tienen forma de v, 8 de 6 y 4 quedan a medias (se dejan como b).
- **Horquilla con dos patas (Z):** los dos lectores juntan, sin saber qué se buscaba, los mismos tres sitios: r06, v10 y v13. Las copias habían puesto ahí 5, X y ♀.
- **Círculo abierto con raya larga (0):** dos sitios, r22 y v05. Los dos lectores dicen que es el mismo signo y que no está en la cartilla.
- Con tres y dos usos no hay prueba posible para Z ni para 0: si se les da valor, será **inferido**.
- El texto único queda cerrado en el commit que lleva este añadido. Después se mide.

## Cuarto añadido: dos letras que faltaban (escrito tras las medidas 1-6 y antes de esta)

- En la tabla sellada no hay h ni j. Al leer el texto único, el 4 parece valer también «h» (a·4·acer, muc·4·a, dic·4·o, 4·acienda) y la Ω también «j/x» (uie·Ω·o, me·Ω·or, de·Ω·ado).
- **Predicción 7.** Se deja que un signo, uno cada vez, valga además «h», «j» o «p». De todos los signos, el que más mejora el texto es el **4 para la h**, la **Ω para la j** y el **5 para la p**.
  La refuta que ese signo no quede entre los tres primeros. El modelo de lengua es el del *Quijote* con h y j (x cuenta como j).
- **Aviso.** Las tres ideas salen de leer el texto. Lo que se mide es si algún otro signo lo haría igual de bien.

## Quinto añadido: la palabra «aumenta» (escrito antes de medir)

- Vista en contexto, «aumenta» parece valer siempre **«que»**: «los cardenales que quedan en España ⟨que⟩ son de mucha cabeza», «ay poco ⟨que⟩ fiar», «querría yo ⟨que⟩ fuessen tantos».
- **Predicción 8.** En los seis huecos de «aumenta» (v01, v03, v07, v08, v09, v11) se prueban todas las palabras corrientes del *Quijote* (50 usos o más) según la palabra de antes y la de después.
  La refuta que «que» no sea la primera. En r22 («acuenta», escrita distinta) se mide aparte y no cuenta.
- **Controles.** Positivo: seis huecos al azar del *Quijote* donde sí había «que». Negativo: seis huecos donde había otra palabra; se cuenta cuántas veces sale «que» por error.
- **Aviso.** La idea es anterior a la medida; las palabras vecinas salen de nuestra lectura.

## Sexto añadido: repaso de los huecos (2026-12-30; escrito antes de preguntar a nadie, pero después de mirar los huecos)

**Qué se quiere.** La lectura v2 tiene 62 sitios que no casan con la clave. Se quiere saber cuáles son nuestros (signo mal copiado, valor que faltaba en la clave) y cuáles están en el papel.
**Aviso.** Quien escribe estas reglas ha mirado antes los 62 sitios en la foto, sabiendo lo que pide el sentido. Por eso no decide: deciden lectores nuevos, que no ven la lectura, la clave ni las copias.

**1. Por la forma, todos los signos de cada pareja** (no solo los que leen mal). Dos lectores (5 y 6), cada uno con su sorteo:
- `#` y `t`: ¿cuál de las dos formas es? · Ω y ♀: ¿lleva una raya encima? · `5` e `y`: ¿cuál de las dos es?

**2. Ventanas.** Otros dos lectores (7 y 8) copian con la cartilla numerada 75 ventanas de 5 a 11 signos: 51 con un hueco y, mezcladas, 24 ventanas al azar sin ninguno (semilla 20360200).

**Regla.** El texto único cambia en un sitio solo si los dos lectores ven lo mismo y es distinto de lo que había. Con uno solo, queda como estaba. La regla vale igual en las ventanas al azar y aunque estropee la lectura.
Texto nuevo: `transcripcion_v4_unica.txt`. La v3 no se toca.

**Previsiones**
- **9.** En las ventanas al azar los dos lectores juntos cambian como mucho el 3 % de los signos. Si cambian más, las correcciones de los huecos tampoco valen.
- **10.** La Ω del r12 («pues su») lleva raya, o sea «ss»; fuera de las que ya la tenían, como mucho otras dos.
- **11.** De las cuatro `#` que deberían ser «u/v» (r05, r14, v01, v03), al menos tres se ven como `t`; de las otras, como mucho el 5 %.
- **12.** El conjunto de los cambios acerca la carta al castellano: con la misma clave v2, la naturalidad de los dos folios sube.

**3. Valores que faltaban.** Se miran las palabras que piden una letra que la clave no da en ese sitio. Si los fallos fueran descuidos sueltos, los signos serían variados. Se calcula la probabilidad de que coincidan tanto por azar,
con la frecuencia de cada signo: para la «x/j» (*dexo, dexado, viejo, mejor, congoxa*: cuatro de cinco con Ω) y para la «g» (*gallarda, obligación, gusto*: tres de tres con `+`). Se admite el valor si es menor de 0,01.
La medida del cuarto añadido no apoyó Ω = j (quedó cuarta): se dirá al lado.

**4. Lectura literal.** Donde la clave da una forma que existe tal cual, se deja y no se corrige: abreviaturas («dcho», «q») e italianismos («di», «dal», «di eser»). El duque y su secretaría escribían también en italiano.
Es una decisión de edición (inferido), y se cuenta aparte cuántas letras ganan con ella. Desde ahora una palabra con un signo de sobra **no** cuenta como limpia (en la v2 sí contaba).

**Precisiones, antes de abrir las respuestas.** (a) Si la pareja de las formas pide un cambio y los dos lectores de las ventanas ven el signo que ya había (o al revés), no se cambia. (b) En los extremos de una ventana no se admiten signos añadidos.
(c) «?» y «*» no deciden nada: si los dos lectores ponen «*» en el mismo sitio, el signo pasa a «?». (d) La raya encima (`^`) convierte Ω, ♀ y el círculo en sus dobles. (e) Naturalidad de la previsión 12: con la clave v2, eligiendo en cada signo de dos valores
la letra que mejor queda, igual antes y después (`analisis/texto_unico_v4.py`).

**Tras abrir las respuestas (2026-12-30).** Las cuatro previsiones se cumplen: en las ventanas al azar cambia 1 signo de 192; la Ω de r12 lleva raya y ninguna otra más; tres de las cuatro `#` son `t` y ninguna de las otras 60; la naturalidad sube de -0,938 a -0,929.
Los dos lectores de formas coinciden en 438 de 443 signos. Dos cosas se añadieron **después** de ver las respuestas, y se dicen como tales:
- **Los bordes de las ventanas.** El programa quitaba dos signos de v04 porque el recorte no los había cogido. Ahora tampoco se quita nada en los extremos. Solo cambiaba ese sitio.
- **Borrones.** Cuando los dos lectores ponen `?` y nombran el mismo signo entre los dos que ven posibles, y ese signo da la letra que pide la palabra, la letra va entre ⟨ ⟩. Son cuatro: r16 (*mirara*), r20 (*facilidad*), v01 (*cabeça*) y v10 (*gallarda*).
  No se cuentan como leídas en la cuenta estricta; se da al lado la cuenta con ellas.
