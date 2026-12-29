# Who should be the next pope: the Duke of Savoy's cipher letter, 1607

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1605).

> **Status: the key has been found and tested; the first folio reads almost in full, the second only in fragments.** The key was drawn from the first folio and tested on the second, set aside beforehand. The work still needs review by an expert. [Here is the reading](lectura_carta_saboya_1607.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What it says](#what-the-letter-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What next](#what-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 26 December 2026.*

In April 1607 Duke Charles Emmanuel of Savoy wrote from Rivoli to his brother-in-law Philip III. The sensitive part is in cipher. We know it from a chronicler's copy kept at the Biblioteca Nacional de España (Mss/1492, f. 299). We looked for earlier readings and found none, without exhausting the search; archives and printed editions have not been checked.

This is a historical and linguistic study. “Cipher”, “key” and “decipher” refer only to this four-hundred-year-old text.

![A sheet with a few lines in Spanish and, below, twenty-five lines of signs](docs/img/carta_en_cifra.jpg)

*Folio 299r. The box marks line 7: “[Cardinal Aldobrandini] is in bed with a continuous fever”. Photo: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; cropped, with the mark added.*

### What we know

- **What it is about.** The next conclave. The pope has been very ill. The duke warns that Serafino, Verona and Baronio are trusted by the party opposed to the king, reports that Aldobrandini is in bed with a fever, and puts forward Cardinal Ginnasi, a former nuncio in Spain.
- **The system:** one sign per letter, with two or three signs for the commonest letters, and words in clear interspersed that look like code names.
- **The key works on text that was not used to make it** (test 1): on the second folio every sign has a value and the Spanish is far better than with 1,000 shuffled keys.

### What we do not know

- **Most of the second folio.** Only scattered phrases make sense.
- **What** *Jusepe*, *aumenta*, *a cuenta* and the other words in clear mean. *Jusepe* seems to be the king (inferred).
- **How many mistakes the chronicler made** in copying signs he did not understand.

It is a sister project of the [letters of Charles V of 1530](https://github.com/coforfe/cartas-carlosv-1530), the [Count of Nieva's paper of 1536](https://github.com/coforfe/carta-nieva-1536), the one from [Rome of 1573](https://github.com/coforfe/carta-roma-1573), the 1575 letters from [Paris](https://github.com/coforfe/carta-paris-1575) and the [Duke of Gandía](https://github.com/coforfe/carta-gandia-1575), the one from [Laxenburg of 1632](https://github.com/coforfe/carta-laxenburg-1632), the [Cardinal of Aragón's cipher](https://github.com/coforfe/cartas-aragon-1675) and the London letters of [1624](https://github.com/coforfe/carta-londres-1624) and [1687](https://github.com/coforfe/carta-londres-1687).

<!-- contexto -->
## Historical context and people

**On the year.** This page dates the letter 1607, as the end of the copy seems to read. The context below assumes it is from 1605, which we think more likely (inferred): the heading of the same copy seems to say 1605; the letter speaks of the “last conclave”; Cardinal Valier died in May 1606, and Villena left the embassy in Rome that same year.

**Why it was written.** In the spring of 1605 there were two conclaves in a row. The first elected Leo XI against Spain's wishes. The new pope fell ill within days and died on 27 April, one day before the date of this letter.

**What was worrying them.** That the next pope might again be a man of the opposing party. The pope carried weight in all European politics, and each crown had its friendly cardinals and its vetoes. On 16 May Paul V was elected.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Jan_Kraeck_-_Ritratto_Di_Carlo_Emanuele_I_Di_Savoia_(1562-1630).jpg"><img src="docs/img/retratos/1605_carlos_manuel_i.jpg" width="110" alt="Portrait of Charles Emmanuel I of Savoy"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Charles_Emmanuel_I">Charles Emmanuel I of Savoy</a></b><br>writer</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Felipe-III-de-Espana_A-Vidal.jpg"><img src="docs/img/retratos/1605_felipe_iii.jpg" width="110" alt="Portrait of Philip III"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Philip_III_of_Spain">Philip III</a></b><br>recipient</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portret_van_de_Franse_kardinaal_S%C3%A9raphin_Olivier-Razali_Olivarivs_Razalivs_Card._Seraphinvs_(titel_op_object)_Portretten_van_kardinalen_(serietitel),_RP-P-1909-4591.jpg"><img src="docs/img/retratos/1605_serafino.jpg" width="110" alt="Portrait of Séraphin Olivier-Razali"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/S%C3%A9raphin_Olivier-Razali">Séraphin Olivier-Razali</a></b><br>hostile, says the duke</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Agostino_Valier_Via.jpg"><img src="docs/img/retratos/1605_agostino_valier.jpg" width="110" alt="Portrait of Agostino Valier, “Verona”"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Agostino_Valier">Agostino Valier, “Verona”</a></b><br>hostile, says the duke</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portret_van_kardinaal_Baronius,_onbekend,_schilderij,_Museum_Plantin-Moretus_(Antwerpen)_-_MPM_V_IV_111_(cropped).jpg"><img src="docs/img/retratos/1605_baronio.jpg" width="110" alt="Portrait of Baronius"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Caesar_Baronius">Baronius</a></b><br>hostile, says the duke</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Pietro_Aldobrandini.jpg"><img src="docs/img/retratos/1605_pietro_aldobrandini.jpg" width="110" alt="Portrait of Pietro Aldobrandini"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Pietro_Aldobrandini">Pietro Aldobrandini</a></b><br>leader of a large group</sub></td>
</tr>
</table>

- *Writer:* **[Charles Emmanuel I](https://en.wikipedia.org/wiki/Charles_Emmanuel_I)**, Duke of Savoy, married to a sister of Philip III.
- *Recipient:* **[Philip III](https://en.wikipedia.org/wiki/Philip_III_of_Spain)**.
- *Mentioned:* the cardinals **[Serafino](https://en.wikipedia.org/wiki/S%C3%A9raphin_Olivier-Razali)** (Olivier-Razali), **[Verona](https://en.wikipedia.org/wiki/Agostino_Valier)** (Agostino Valier) and **[Baronio](https://en.wikipedia.org/wiki/Caesar_Baronius)**, whom the duke sees as opponents; **[Pietro Aldobrandini](https://en.wikipedia.org/wiki/Pietro_Aldobrandini)**, head of a large group of cardinals; **[Domenico Ginnasi](https://en.wikipedia.org/wiki/Domenico_Ginnasi)**, the one he proposes; and the **[Marquis of Villena](https://en.wikipedia.org/wiki/Juan_Fernandez_Pacheco,_5th_Duke_of_Escalona)**, ambassador in Rome. *Jusepe* seems to be a code name for the king.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Charles Emmanuel I of Savoy:** Jan Kraeck, 16th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Jan_Kraeck_-_Ritratto_Di_Carlo_Emanuele_I_Di_Savoia_%281562-1630%29.jpg)
- **Philip III:** Pedro Antonio Vidal, 1617. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Felipe-III-de-Espana_A-Vidal.jpg)
- **Séraphin Olivier-Razali:** print, 1644; Rijksmuseum. CC0. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portret_van_de_Franse_kardinaal_S%C3%A9raphin_Olivier-Razali_Olivarivs_Razalivs_Card._Seraphinvs_%28titel_op_object%29_Portretten_van_kardinalen_%28serietitel%29,_RP-P-1909-4591.jpg)
- **Agostino Valier, “Verona”:** engraving by Alessandro a Via, about 1700. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Agostino_Valier_Via.jpg)
- **Baronius:** anonymous, 1622-1623; Museum Plantin-Moretus. CC0. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portret_van_kardinaal_Baronius,_onbekend,_schilderij,_Museum_Plantin-Moretus_%28Antwerpen%29_-_MPM_V_IV_111_%28cropped%29.jpg)
- **Pietro Aldobrandini:** anonymous engraving, before 1621. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pietro_Aldobrandini.jpg)

</details>

<!-- /contexto -->

## What the letter says, in Spanish and English

The spelling of the copy is kept; punctuation, capitals and accents are ours. “[ ]” corrects a slip or supplies what is missing; “[…]” is what makes no sense. In italics, the words given in clear. Read by a Claude model, without expert review.

<!-- texto -->
| Spanish | English |
|:---|:---|
| No se traten los negocios como se […] [un trozo tachado y un renglón confuso] […], si no a eecer [hacer] uno de los tres que son Serafino, Verona y Baronio, qre [que] son los más confidentes de le a re e [de la parte] contraria de la de [a la de] *Jusepe*, como […] marqués entenderá. | Let the business not be handled as […] [a passage struck out and a confused line] […], unless it is to make one of the three, who are Serafino, Verona and Baronio, who are the most trusted men of the party opposed to that of *Jusepe*, as […] the marquis will understand. |
| Er [El] cardenaq [cardenal] Aldobrandin[o] está en le [la] cama con calentura continua y muy […]; creo yo de [p]ena i de congoca [congoja] de las cosas […] *Jusepe* de eerdonaele [perdonarle], si no le […]. Yo ar[é] entera y particular cuenta de todo lo sicedideue [sucedido de] su grave enfermedad. Lo a estorbado […] *Jusepe*, *quan* deseos mes de serrurfe (?), como no sea estorbado ni engenado [engañado], como el […] de sus minustros, lruden cua [prudencia] de […] el bien general de la cristiandad y particuler [particular] de su servicio i reinos i de todo[s] sus criados. | Cardinal Aldobrandino is in bed with a continuous fever and very […]; I believe from grief and distress over things […] *Jusepe*, to forgive him, if he does not […]. I shall give a full and detailed account of everything that happened in his grave illness. It has been hindered […] *Jusepe*, how eager I am to serve him (?), provided he is not hindered or deceived, as the […] of his ministers […] prudence of […] for the general good of Christendom and the particular good of his service and kingdoms and of all his servants. |
| [No queriendo detener más este correo, solo diré que] en los ya propuestos a *Jusepe*, creaturas de Aldobrandino, abrá fácil […] de [h]acer uno de los […] cardenale[s]; sus vasalos y efecionados [aficionados] la [a]iudarán. En el […] si el cardenal Gimnasio *a cuenta* […] eora quiu fue nuncio [ahora aquí fue nuncio (?)], fuese confidente; q [y] creo que e el Dobranadino [el Aldobrandino] vendrá más en él que en [n]inguno. Y si *Jusepe* será servido [de] embiar a un los cardenales que qred [pued…] | [Not wishing to hold this courier any longer, I shall only say that] among those already put forward to *Jusepe*, creatures of Aldobrandino, it will be easy […] to make one of the […] cardinals; his vassals and supporters will help in it. In the […] if Cardinal Ginnasi *a cuenta* […], who was nuncio here (?), were trusted; and I believe Aldobrandino will agree to him more than to anyone. And if *Jusepe* is pleased to send to […] the cardinals that he can […] |
| Del f. 299v solo se entienden frases sueltas: «tienen entre los tantos intereses y ración […]», «[…] si no son de los alemanes […]», «[…] añadiendo […]», «[…] de otras facciones […]» y «[…] y fuese […]». | Of f. 299v only scattered phrases make sense: “they have among so many interests and ration […]”, “[…] if they are not of the Germans […]”, “[…] adding […]”, “[…] of other factions […]” and “[…] and were […]”. |
| **Sin cifra.** Al principio, sin cifra, la carta dice que el correo lo despacha el marqués de Villena y habla de la peligrosa enfermedad del papa. Al final, también sin cifra, el duque pide perdón por hablar de esta materia, tan contraria a su profesión, y dice que solo le mueve el celo de servir al rey. Fecha: «en Ribol a 28 de abril 1607». | **In clear.** At the beginning, in clear, the letter says that the courier is sent by the Marquis of Villena and speaks of the pope's dangerous illness. At the end, also in clear, the duke asks pardon for speaking on this matter, so alien to his profession, and says he is moved only by zeal to serve the king. Date: “at Ribol, 28 April 1607”. |

<!-- /texto -->

With the doubts and who is who: [reading in English](lectura_carta_saboya_1607.en.md) · [in Spanish](lectura_carta_saboya_1607.md). What the key gives, untouched: [`resultados/edicion_v1.txt`](resultados/edicion_v1.txt).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **letter substitution with homophones**: each letter is written with a sign, and several (a, e, l, n, o, r, s, u) with two or three different signs, so that their repetition shows less. Words run on without spaces. Among the signs there are words in clear that do not belong to the sentence (“Jusepe”, “aumenta”, “a cuenta”, “azer”, “ples”, “quan”); several look like code names, and “Jusepe” seems to be the king (inferred: “the party opposed to that of Jusepe”, “if Jusepe is pleased”).

**What the key is.** We have not found it written down: it was **reconstructed** from the text itself. There is no h, j, ñ, x or z, which do not occur; the h seems to be left out (“aré”, “acer”).

| Letter | Is written | Times |
|:---:|:---|:---:|
| **a** | an x with a stroke (ж); a lozenge with a tail (◊) | 156 |
| **b** | a Λ | 10 |
| **c** | an 8 | 54 |
| **d** | a cross | 82 |
| **e** | a 5; a 4; a triangle | 250 |
| **f** | a ℘ | 14 |
| **g** | a 3 | 14 |
| **i** | an n with a long first stroke | 76 |
| **l** | a ♀; a ♀ with a bar | 48 |
| **m** | a > | 25 |
| **n** | a circle with a cross (♂); the same, with a bar | 109 |
| **o** | “14”; a ⊐ | 133 |
| **p** | an s with a hook below | 6 |
| **q** | an x with a ring above | 23 |
| **r** | a hash (#); a y | 88 |
| **s** | an Ω; an Ω with a bar | 126 |
| **t** | two strokes between dots (·//·) | 42 |
| **u** | a 6; a small 6 with a tail; a two-stroke hash (ᵗᵗ) | 84 |
| **y** | a v | 21 |

Both folios are counted. The signs are small and alike (the 5, the hooked s and the 4; the two hashes), and the copy is by a chronicler who perhaps did not understand them: some signs are likely miscopied, or misread by us.

![A line of cipher and, below it, what the key gives: is in bed with a continuous fever](docs/img/linea.jpg)

*Line 7 of f. 299r: “[is] in bed with a continuous fever and ver[y]…”. Photo: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; cropped, with the reading added.*

<!-- /clave -->

## Recent changes and conclusions

*Latest first. Earlier sections are kept below, as they were written.*

---

### A second copy, made blind, confirms the reading of the folio set aside · 28 December 2026

![Strip of f. 299v and, below, what the key gives on line v02 with the first copy and with the second](docs/img/copia_ciega.jpg)

*Above, one of the strips of f. 299v that the second reader copied. Below, what the key gives on line v02 with each copy. Photo:
Biblioteca Nacional de España, Mss/1492, CC BY 4.0; cropped and contrast-enhanced.*

- **Second copy, made blind.** Another reader (a separate AI session) copied ff. 299r and 299v again from the photos alone, without
  seeing the first copy or the key (`resultados/transcripcion_v2_ciega.txt`). The first copy is left untouched.
- **The two copies agree** on 91% of the signs and on 93% of the letters the key gives (`resultados/comparar_copias_v1.txt`). The
  second reader named separately some shapes that the first copy groups together (for example the "hooked s" and the 5); they are
  mapped before comparing. What changes most: q/f, #/t, 4/D and 6/b, signs that look very much alike.
- **Test 1, repeated with the blind copy of the folio set aside** (same measure, key and seed; `analisis/prueba_reserva_ciega.py`):
  42.8% of the letters fall inside words of the *Quijote* (first copy, 32.3%; best of 1,000 shuffled keys, 19.1%), and naturalness
  rises from -1.149 to -1.014 (shuffled, at most -1.515). **The reading of the verso did not depend on the copyist knowing the key.**
- Limit: the mapping of names was decided by looking at both copies together; both readers are AI sessions, not people.

### Test 1 and first reading · 26 December 2026

![A line of cipher with its reading below](docs/img/linea.jpg)

*“[Is] in bed with a continuous fever and ver[y]…”. Photo: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; cropped, with the reading added.*

**In one sentence:** the key comes from the first folio and holds for the second, but the second makes little sense.

- **The key was drawn from folio 299r.** A program tried letter tables against the Spanish of *Don Quixote*, and then each sign was checked by hand.
- **It works on folio 299v**, set aside beforehand: no sign of 473 without a value, and naturalness far above that of 1,000 shuffled tables. All three predictions were met.
- **Even so, 299v yields only scattered phrases.** By the same measure, 299r gives 41 % of the letters inside known words and 299v 32 %. *Don Quixote*, over 50 %.

**What cannot be claimed.** That the reading is complete, or that we are the first to read it.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Does the closed key read the folio set aside? | **Yes, but haltingly.** Without a value, 0 of 473 signs; naturalness, −1.15 (−1.35 was required; the best of 1,000 shuffled, −1.57; *Don Quixote*, −0.93 to −0.71); letters in known words, 32 % (30 % was required; the best shuffled, 17 %) |

Naturalness measures how much the letter sequences resemble those of the Spanish of *Don Quixote*: the closer to 0, the more Spanish. It cannot be compared with that of the other projects.

## What next

1. Review of the reading by an expert in palaeography or in the period.
2. Look for another copy of the letter, or the original, in the Archive of Simancas.
3. Compare with the Savoy cipher of 1606 described by Satoshi Tomokiyo in *Cryptiana*. We have not looked at it yet, so as not to be led by it.

## Limits

- Two independent transcriptions (they agree on 91% of the signs), both made by AI sessions: a human reader is still missing. The signs are small and alike.
- The first check was not blind: whoever copied the folio set aside already knew the key. It was repeated with a copy made blind and comes out better (42.8% against 32.3%).
- It is a chronicler's copy, not the original.
- The prediction was saved in the history before the result, but that history was made on the author's computer.

## Where to read the results

| File | Content |
|:---|:---|
| [`lectura_carta_saboya_1607.en.md`](lectura_carta_saboya_1607.en.md) | **Reading** in English, with doubts and notes |
| [`lectura_carta_saboya_1607.md`](lectura_carta_saboya_1607.md) | The same reading, in Spanish |
| [`informe_carta_saboya_1607.md`](informe_carta_saboya_1607.md) | Work log: tests and decisions (in Spanish) |
| [`resultados/edicion_v1.txt`](resultados/edicion_v1.txt) | What the key gives, line by line |
| [`resultados/transcripcion_v1_trabajo.txt`](resultados/transcripcion_v1_trabajo.txt) | The signs of folio 299r |
| [`resultados/transcripcion_v1_reserva.txt`](resultados/transcripcion_v1_reserva.txt) | The signs of folio 299v |
| [`resultados/prediccion_1.md`](resultados/prediccion_1.md) | What was expected of test 1, written beforehand |
| [`analisis/tabla_1607.py`](analisis/tabla_1607.py) | The closed key |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photos: URL, date, licence and SHA-256 |

## How to reproduce it

You need Python 3.11, and Pillow for the figures. The photos and *Don Quixote* are not included: download them following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/tabla_1607.py resultados/transcripcion_v1_trabajo.txt
python3 -I analisis/prueba_reserva.py . comprobar
python3 -I analisis/generar_textos.py .
python3 -I analisis/comparar_copias_v1.py .
python3 -I analisis/prueba_reserva_ciega.py .
```

The first command compares hashes; the second reads the working folio; the third repeats test 1 (it needs *Don Quixote*); the fourth checks the reading against the key. The last two compare the blind copy with the first and repeat test 1 with it. The transcription was made by a model looking at the images, so no script can repeat it.

## Credits

- Photographs: Biblioteca Nacional de España, Mss/1492, images 302 and 303 ([record](https://bnedigital.bne.es/bd/es/card?id=f2a609a2-4b06-4c18-8437-000108900d64)), CC BY 4.0.
- The lead that the letter was undeciphered comes from Cyphersolver ([entry 11984](https://cyphersolver.com/solve/11984.html)).
- Comparison text for test 1: Cervantes, *Don Quixote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
