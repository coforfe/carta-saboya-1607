# Who should be the next pope: the Duke of Savoy's cipher letter, 1607

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1605).

> **Status: the key has been found and tested; both folios read almost in full.** The key was drawn from the first folio and tested on the second, set aside beforehand; it was then corrected with a single text made from two copies. The work still needs review by an expert. [Here is the reading](lectura_carta_saboya_1607.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What it says](#what-the-letter-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What next](#what-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 30 December 2026.*

In April 1607 Duke Charles Emmanuel of Savoy wrote from Rivoli to his brother-in-law Philip III. The sensitive part is in cipher. We know it from a chronicler's copy kept at the Biblioteca Nacional de España (Mss/1492, f. 299). We looked for earlier readings and found none, without exhausting the search; archives and printed editions have not been checked.

This is a historical and linguistic study. “Cipher”, “key” and “decipher” refer only to this four-hundred-year-old text.

![A sheet with a few lines in Spanish and, below, twenty-five lines of signs](docs/img/carta_en_cifra.jpg)

*Folio 299r. The box marks line 8: “[Cardinal Aldobrandini] is in bed with a continuous fever”. Photo: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; cropped, with the mark added.*

### What we know

- **What it is about.** The next conclave. The pope has been very ill. The duke warns that Serafino, Verona and Baronio are trusted by the party opposed to the king, reports that Aldobrandini is in bed with a fever, and puts forward Cardinal Ginnasi, a former nuncio in Spain. He asks the king to send to Rome the cardinals who remain in Spain, so as to be able to exclude some and help others.
- **The system:** one sign per letter, with two or three signs for the commonest letters, four signs that stand for more than one letter, and agreed words written in clear. One of them, *aumenta*, means “que” (that, who).
- **The key works on text that was not used to make it** (test 1): on the second folio every sign has a value and the Spanish is far better than with 1,000 shuffled keys.
- **Almost the whole letter reads:** words with nothing corrected hold 82% of the letters of the first folio and 88% of those of the second (84% of the whole cipher).

### What we do not know

- **A short passage** between lines 2 and 3 of the first folio, struck out and confused.
- **What** *ple* means and, for certain, *azer* and *a cuenta*. *Jusepe* seems to be the king of Spain and *azer* the king of France (inferred).
- **How many mistakes the chronicler made** in copying signs he did not understand.

It is a sister project of the [letters of Charles V of 1530](https://github.com/coforfe/cartas-carlosv-1530), the [Count of Nieva's paper of 1536](https://github.com/coforfe/carta-nieva-1536), the one from [Rome of 1573](https://github.com/coforfe/carta-roma-1573), the 1575 letters from [Paris](https://github.com/coforfe/carta-paris-1575) and the [Duke of Gandía](https://github.com/coforfe/carta-gandia-1575), the one from [Laxenburg of 1632](https://github.com/coforfe/carta-laxenburg-1632), the [Cardinal of Aragón's cipher](https://github.com/coforfe/cartas-aragon-1675) and the London letters of [1624](https://github.com/coforfe/carta-londres-1624) and [1687](https://github.com/coforfe/carta-londres-1687).

<!-- contexto -->
## Historical context and people

**On the year.** This page dates the letter 1607, as the end of the copy seems to read. The context below assumes it is from 1605, which we think more likely (inferred): the heading of the same copy seems to say 1605; the letter speaks of the “last conclave”; Cardinal Valier died in May 1606, and Villena left the embassy in Rome that same year. The letter also says that only Cardinal Gondi is left in France and that others are still in Spain, as [Pastor's history](https://www.cristoraul.org/ENGLISH/readinghall/THIRDMILLENNIUMLIBRARY/LUDWIG-VON-PASTOR/1-PAUL-V_The-Conclaves-in-the-Spring-of-1605-Leo-XI-and-Paul-V.html) tells of the spring of 1605.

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
- *Mentioned:* the cardinals **[Serafino](https://en.wikipedia.org/wiki/S%C3%A9raphin_Olivier-Razali)** (Olivier-Razali), **[Verona](https://en.wikipedia.org/wiki/Agostino_Valier)** (Agostino Valier) and **[Baronio](https://en.wikipedia.org/wiki/Caesar_Baronius)**, whom the duke sees as opponents; **[Pietro Aldobrandini](https://en.wikipedia.org/wiki/Pietro_Aldobrandini)**, head of a large group of cardinals; **[Domenico Ginnasi](https://en.wikipedia.org/wiki/Domenico_Ginnasi)**, the one he proposes; **[Pierre de Gondi](https://en.wikipedia.org/wiki/Pierre_de_Gondi)**, the Frenchman “so old”; **[Giannettino Doria](https://en.wikipedia.org/wiki/Giovanni_Doria_%28bishop%29)**, on the Spanish side (inferred); and the **[Marquis of Villena](https://en.wikipedia.org/wiki/Juan_Fernandez_Pacheco,_5th_Duke_of_Escalona)**, ambassador in Rome. *Jusepe* seems to be a code name for the king, and *azer* for the king of France.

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

The spelling of the copy is kept; punctuation, capitals and accents are ours. Between “[ ]”, the letters we supply because the sign is missing, blurred or says something else; in parentheses inside a word, those left out in an abbreviation; “[…]” is what makes no sense; “‖”, the change of folio. In italics, the words given in clear; in parentheses, what we think they mean. Read by a Claude model, without expert review.

<!-- texto -->
| Spanish | English |
|:---|:---|
| No se traten los negocios como se ha hech[o] […] [h]as[t]a [a]gora, pues, si este papa falta, no s[e] mira sino a hacer uno de los tres, que son Serafino, Verona y Baronyo, que son los más confidentes de l[a] parte contraria de la de *Jusepe*, como di seguro dal d(i)cho marqués entenderá. | Let business not be handled as it has been […] until now, for if this pope is lost, all eyes are on making one of the three pope: Serafino, Verona and Baronio, who are the most trusted men of the party opposed to that of *Jusepe*, as you will surely learn from the said marquis. |
| El cardena[l] Aldobrandin está en la cama con callentura continua y muy pe[l]ig[r]oso, creo yo de pena y de congo[x]a de las cosas pasa[d]as. Él suplica a *Jusepe* de perdonarle si no le a podi[do] dar entera y particular cuenta de todo lo s[u]cedid[o], pues su grave enfermedad lo a estorbad[o], y que no dexó siempre de asegur[a]r *Jusepe* *quan* deseos[o] es de ser[v]irle, como no sea estorbado ni engañado, como él presupone de sus min[i]stros. La [p]rudencia de V. M. es tal que mira[r]á por el bien general de la cristiandad y particular de su servicio y reynos y de todos sus criados. | Cardinal Aldobrandino is in bed with a continuous fever and in great danger, I believe from grief and distress over what has happened. He begs *Jusepe* to forgive him if he has not been able to give a full and detailed account of all that took place, since his grave illness prevented it, and [says] that he never ceased to assure *Jusepe* *how* eager he is to serve him, provided he is not hindered or deceived, as he supposes of his ministers. Your Majesty's prudence is such that it will look to the general good of Christendom and to the particular good of your service and kingdoms and of all your servants. |
| *[En claro: no queriendo detener más este correo, solo diré que]* en los ya propuestos a *Jusepe*, creaturas de Aldobrandino, abrá facili[d]ad en hacer uno dellos, si los cardenales sus vasallos y afecionados l[e] ayudaran en ello; si el c[a]rdenal Gimnasio, *a cuenta* (¿que?) a pasado por aquí y fue nuncio, fuese confidente, q(ue) creo que a Aldobrandino vendrá más en él que en ninguno. | *[In clear: Not wishing to hold this courier any longer, I shall only say that]* among those already put forward to *Jusepe*, creatures of Aldobrandino, it will be easy to make one of them pope, if the cardinals who are his vassals and supporters helped him in it, and if Cardinal Ginnasi, *who* (?) has passed through here and was nuncio, were trusted; for I believe Aldobrandino will agree to him sooner than to anyone. |
| Y si *Jusepe* será servido embiar aun los cardenales que qued‖an en España, *aumenta* (que) son d[e] mucha ca[b]eça, prudencia, y tienen hacienda que gastar, no sería que de grandíssimo servicio a *Jusepe*; pues vemos *aumenta* (que) *azer* (¿el rey de Francia?) no a dexado solo que Gondi, que es tan viejo que no se puede menear de una silla. | And if *Jusepe* is pleased to send also the cardinals who remain ‖ in Spain, *who* are men of great judgement and prudence and have wealth to spend, it could only be of the greatest service to *Jusepe*; for we see *that* *azer* (the king of France?) has left behind only Gondi, who is so old that he cannot stir from a chair. |
| Y los de Ytalia tienen entre ellos tantos inter[e]ses y faciones, *aumenta* (que), si no son de los Alemanes y Oria, *ple* (?), pienso que ay poco *aumenta* (que) fiar. Y por eso que[r]ía yo *aumenta* (que) fuessen tantos los criado[s] de *Jusepe*, que de sí solos hiciesen una pa[r]te tan gall[a]rda, *aumenta* (que), añadiéndose a ellos los que tien[e]n obl[i]gación di eser parciales suyos, o los mal contentos de otras faciones, pudiesen escluir, y ayudar a los que pareciese mejor y fuese de gusto de *Jusepe*. | And those of Italy have so many interests and factions among them *that*, unless they belong to the Germans and Oria, *ple* (?), I think there is little *that* one can trust. And so I would wish *that* the servants of *Jusepe* were so many that by themselves they made up a party so gallant *that*, joined by those who are bound to be his partisans, or by the malcontents of other factions, they could exclude, and could help those who seemed best and were to *Jusepe*'s liking. |
| **Sin cifra.** Al principio, sin cifra, la carta dice que el correo lo despacha el marqués de Villena y habla de la peligrosa enfermedad del papa. Al final, también sin cifra, el duque pide perdón por hablar de esta materia, tan contraria a su profesión, y dice que solo le mueve el celo de servir al rey. Fecha: «en Ribol a 28 de abril 1607». | **In clear.** At the beginning, in clear, the letter says that the courier is sent by the Marquis of Villena and speaks of the pope's dangerous illness. At the end, also in clear, the duke asks pardon for speaking on this matter, so alien to his profession, and says he is moved only by zeal to serve the king. Date: “at Ribol, 28 April 1607”. |

<!-- /texto -->

With the doubts and who is who: [reading in English](lectura_carta_saboya_1607.en.md) · [in Spanish](lectura_carta_saboya_1607.md). Line by line, with what we corrected at each sign: [`resultados/edicion_v3.txt`](resultados/edicion_v3.txt).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **letter substitution with homophones**: each letter is written with a sign, and several with two or more different signs, so that their repetition shows less. Words run on without spaces. A bar on top seems to double the letter (ll, ss, nn). Four signs stand for more than one letter: the 5 is “e” or “p”; the 4, “e” or “h”; the Ω, “s”, “x” or “j”; and the cross, “d” and, at the end of the letter, “g”. The word tells which. Among the signs there are **agreed words**, written in clear, that stand for something else.

**What the key is.** We have not found it written down: it was **reconstructed** from the text itself. We have seen no separate sign for z or ç; x and j are written with the sign for s.

| Letter | Is written | Times |
|:---:|:---|:---:|
| **a** | an x with a stroke (ж); a lozenge with a tail (◊); an s with a double stroke (§) | 158 |
| **b** | a Λ | 10 |
| **c** | an 8 | 53 |
| **d** | a cross | 83 |
| **e** | a 5 (a long thin s); a triangle; a 4 | 191 |
| **f** | a ℘ | 14 |
| **g** | a 3; a cross* | 17 |
| **h** | a 4 | 9 |
| **i** | an n with a long first stroke; a v; a doubtful 6 | 107 |
| **j** | an Ω* | 2 |
| **l** | a ♀; a circle with a tail* | 52 |
| **ll** | a ♀ with a bar | 8 |
| **m** | a > | 24 |
| **n** | a circle with a cross (♂); an open circle with a long bar* | 107 |
| **nn** | a circle with a cross and a bar on top* | 1 |
| **o** | “14”; a ⊐ | 130 |
| **p** | a 5 (a long thin s) | 32 |
| **q** | an x with a ring above | 21 |
| **r** | a hash (#); a y | 82 |
| **s** | an Ω | 115 |
| **ss** | an Ω with a bar | 7 |
| **t** | two strokes between dots (·//·); a fork with two feet* | 44 |
| **u** | a 6; a two-stroke hash (ᵗᵗ); a doubtful 6 | 71 |
| **x** | an Ω* | 2 |

Both folios are counted, from the single text, version 4: 1366 signs. In 26 the sign does not give the letter the word needs, and others are missing: those are the brackets in the reading. With an asterisk, values used once, twice or three times: they are inferred.

**The agreed words**

| Word | Times | What we think it means | How we know |
|:---:|:---:|:---|:---|
| *aumenta* | 6 | “que” (that, who) | measured: the best fit in all six places, among 768 common words |
| *a cuenta* | 1 | “que”; perhaps “aumenta” miscopied | inferred |
| *Jusepe* | 8 | the king of Spain (“Your Majesty”) | inferred: “if Jusepe is pleased”, “the servants of Jusepe” |
| *azer* | 1 | the king of France | inferred: he “has left behind only Gondi”, a French cardinal |
| *ple* | 1 | we do not know | — |
| *quan* | 1 | “cuán” (how), an ordinary word | inferred |

![A line of cipher and, below it, what the key gives: is in bed with a continuous fever](docs/img/linea_v2.jpg)

*Line 8 of f. 299r, with the letter of each sign below; in grey, the one we supply. Photo: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; cropped, contrast-enhanced, with the reading added.*

<!-- /clave -->

## Recent changes and conclusions

*Latest first. Earlier sections are kept below, as they were written.*

---

### The gaps, checked again on the photo: twelve signs change · 30 December 2026

![Six words of the cipher with the letter of each sign below; in red, the sign that has changed: que, mucha, vemos, pues su, perdonarle and gallarda](docs/img/huecos.jpg)

*In red, the sign that has changed; in grey, the letters the key already gave. The dot in “gall·rda” is a blot. Photo: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; cropped, enlarged, with the letters added.*

**In one sentence:** we looked again on the photo at the places that were in brackets, and now **84.3% of the letters** are in words with nothing corrected (79.5% before).

- **How.** Four new readers (AI sessions) looked at clippings without knowing the key, the reading or what we expected. Two said what shape 443 signs have: they agreed on 438. Two others looked for extra or missing signs in 75 stretches, 24 of them chosen at random. A sign changes only if both readers say the same. The rules and four predictions were saved beforehand ([`analisis/protocolo_texto_unico.md`](analisis/protocolo_texto_unico.md), in Spanish).
- **What changes.** Twelve signs. Thanks to them *que*, *Aldobrandin*, *perdonarle*, *pues*, *mucha* and *vemos* now read whole. They were mistakes in our copies, not the chronicler's.
- **Two new values in the key.** The Ω is also “x” and “j” (*dexo*, *dexado*, *viejo*, *mejor*; not in *congoxa*). The cross is also “g”, only at the end of the letter (*gallarda*, *obligación*, *gusto*). By chance this would happen 2 times in 1,000 and 5 in 1,000. In the measurement of the 29th, “j” did not come first for the Ω: we say so.
- **Italian forms.** Where the cipher says “di”, “dal” and “di eser”, we no longer correct it. The duke spoke Italian (inferred). They are 11 letters.

| Folio | Clean words | Letters in clean words | Before | With the blots |
|:---:|:---:|:---:|:---:|:---:|
| 299r | 188 of 212 | 82.4% | 78.6% | 84.1% |
| 299v | 106 of 115 | 87.8% | 81.2% | 90.7% |
| **Both** | **294 of 327** | **84.3%** | **79.5%** | **86.4%** |

**A stricter count.** Cyphersolver counts **254 of 327 words (77.7%)**: it takes out 39 in which a sign has its second value (4 as *h*, 5 as *p*…) and one *q(ue)* written out. We know of no passage deciphered at the time that proves those second values, so that is the count that holds. The letter still counts as read.


*“With the blots” adds four words where the sign is blurred and both readers find possible the letter that the sense needs: “mirara”, “facilidad”, “cabeça” and “gallarda”. Without the two new values of the key, the count is 82.5%.*

| No. | Prediction, written before looking | Result |
|:---:|:---|:---|
| 9 | In the stretches chosen at random, at most 3% of the signs change | **Holds.** 1 of 192 (0.5%) |
| 10 | The Ω of *pues su* has a bar on top; of the rest, two at most | **Holds.** That one and no other |
| 11 | Of the four hashes that needed “u”, at least three are the two-stroke one; of the others, 5% at most | **Holds.** 3 of 4; of the other 60, none |
| 12 | The text comes closer to Spanish | **Holds.** Naturalness, from −0.938 to −0.929 |

**What cannot be claimed.** It does not reach 95%, and with this copy we do not think it will: what is missing are signs that the chronicler skipped, changed or blotted. One rule, on the edges of the stretches, was corrected after seeing the answers; it affected a single place and changes no word. The readers are Claude models, and an expert is still missing.

### One text from the two copies: the second folio now reads as running prose · 29 December 2026

![Two lines of signs from f. 299v with the letter of each below: only Gondi, who is so old that he cannot stir from a chair](docs/img/texto_unico.jpg)

*Lines 4 and 5 of f. 299v: “[has left be]hind only Gondi, who is so old that he cannot stir from a chair, and those of Italy…”. Red, the letter the key gives; grey, the one we supply. Photo: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; cropped, contrast-enhanced, with the letters added.*

**In one sentence:** we made a single text by looking at the photo only where the two copies disagreed, and with it almost the whole letter reads, including the folio that gave only scattered phrases. The idea was Dan Bourdeau's (Cyphersolver).

- **How.** Two readers (AI sessions) judged 161 clippings by shape alone (24 were controls, and they got them all right), without knowing what each copy said. They agreed on 152. The rules and predictions were saved before measuring ([`analisis/protocolo_texto_unico.md`](analisis/protocolo_texto_unico.md), in Spanish).
- **What changes in the key.** The “hooked s” was not a separate sign: the **5 is “e” or “p”**, and the **4 is “e” or “h”**. The s with a double stroke (§) is “a”. A bar on top seems to double the letter. And ***aumenta* means “que”** (that, who).
- **How much reads.** The key gives the letter the word needs in 96% of the signs of both folios. Whole words with nothing in brackets hold 79% of the letters of f. 299r and **81% of those of f. 299v**.
- **What it says that is new.** The duke advises sending to Rome the cardinals who remain in Spain. He warns that few in Italy can be trusted. He wants the king to have so many cardinals of his own that they can exclude some and help others.
- **It fits what is known from elsewhere.** According to [Pastor's history of the popes](https://www.cristoraul.org/ENGLISH/readinghall/THIRDMILLENNIUMLIBRARY/LUDWIG-VON-PASTOR/1-PAUL-V_The-Conclaves-in-the-Spring-of-1605-Leo-XI-and-Paul-V.html), in the spring of 1605 Pietro Gondi was still in France (so was Charles of Lorraine, whom the letter does not name) and four other cardinals in Spain; Aldobrandini was proposing Ginnasi to the Spaniards, and Doria was on the Spanish side. That is what the letter says, and it supports the date of 1605 (inferred).

| No. | Prediction, written before measuring | Result |
|:---:|:---|:---|
| 1 | The single text of f. 299v is more Spanish than either copy | **Holds.** Naturalness, −0.988 (the copies, −1.149 and −1.014); letters in known words, 46.9% (32.3 and 42.8%). On f. 299r the naturalness improves (−1.044) but not the words (39.9%; the first copy, 41.0%) |
| 2 | The “hooked s” is not a separate sign | **Holds.** A reader who did not know which they were picked out 2 of 6 |
| 3 | The 5 is also “p” | **Holds.** It is the best-fitting letter on f. 299v |
| 4 | The § is “a” | **Holds.** It is the best fit in its 18 places |
| 5 | The signs that the first copy read as “b” and are shaped like a v are “i” | **Holds** for the 10 places taken together |
| 6 | The bar on top doubles the letter | **In part.** With the ♀ (ll), yes; with the Ω, “ss” comes second, behind “s” |
| 7 | The sign that gains most if it is also “h” is the 4; with “j”, the Ω; with “p”, the 5 | **Two of three.** The “j” fails: the Ω comes fourth. That is why this letter is always in brackets |
| 8 | *Aumenta* means “que” | **Holds.** “Que” is the first of 768 words in its six places |

**What cannot be claimed.** This is an edition, not another test on text set aside: ideas 3 to 8 came from reading the letter, and what was measured is whether another letter or word would fit as well. Another reader, given only the letters of the key, reached a reading that differed in six places; we adopted three of theirs ([comparison](resultados/comparar_lecturas.txt), made afterwards). All the readers are Claude models and may share errors. An expert is still missing.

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
| 2 | What changes with a single text from the two copies? Eight predictions | **Almost the whole letter reads.** Six hold; 6 and 7 only in part. It is an edition, not text set aside ([details](#one-text-from-the-two-copies-the-second-folio-now-reads-as-running-prose--29-december-2026)) |
| 3 | Are the remaining mistakes the chronicler's or ours? Four more predictions | **Twelve were ours.** All four hold. 84.3% of the letters are in uncorrected words ([details](#the-gaps-checked-again-on-the-photo-twelve-signs-change--30-december-2026)) |

Naturalness measures how much the letter sequences resemble those of the Spanish of *Don Quixote*: the closer to 0, the more Spanish. It cannot be compared with that of the other projects.

## What next

1. Review of the reading by an expert in palaeography or in the period.
2. Look for another copy of the letter, or the original, in the Archive of Simancas.
3. Compare with the Savoy cipher of 1606 described by Satoshi Tomokiyo in *Cryptiana*. We have not compared them yet.

## Limits

- Two independent transcriptions (they agree on 91% of the signs), both made by AI sessions: a human reader is still missing. The signs are small and alike. The single text and the reading are also the work of Claude models.
- The 5, the 4, the Ω and the cross stand for more than one letter. That leaves room to choose: the word decides, not the sign.
- The first check was not blind: whoever copied the folio set aside already knew the key. It was repeated with a copy made blind and comes out better (42.8% against 32.3%).
- It is a chronicler's copy, not the original.
- The prediction was saved in the history before the result, but that history was made on the author's computer.

## Where to read the results

| File | Content |
|:---|:---|
| [`lectura_carta_saboya_1607.en.md`](lectura_carta_saboya_1607.en.md) | **Reading** in English, with doubts and notes |
| [`lectura_carta_saboya_1607.md`](lectura_carta_saboya_1607.md) | The same reading, in Spanish |
| [`informe_carta_saboya_1607.md`](informe_carta_saboya_1607.md) | Work log: tests and decisions (in Spanish) |
| [`resultados/edicion_v3.txt`](resultados/edicion_v3.txt) | The reading line by line, with corrected letters in brackets |
| [`resultados/edicion_v3_cuentas.json`](resultados/edicion_v3_cuentas.json) | The counts of words and letters, by folio, with the present key and with the previous one |
| [`resultados/edicion_v3_correcciones.tsv`](resultados/edicion_v3_correcciones.tsv) | Every correction: sign, value and what we read |
| [`resultados/transcripcion_v4_unica.txt`](resultados/transcripcion_v4_unica.txt) | The single text of both folios, sign by sign |
| [`resultados/juicio_huecos_decisiones.tsv`](resultados/juicio_huecos_decisiones.tsv) | What the readers said at each doubtful place and what was decided |
| [`analisis/tabla_1607_v3.py`](analisis/tabla_1607_v3.py) | The corrected key, with the reason for each change |
| [`resultados/edicion_v1.txt`](resultados/edicion_v1.txt) | What the first key gave, line by line |
| [`resultados/transcripcion_v1_trabajo.txt`](resultados/transcripcion_v1_trabajo.txt) | The signs of folio 299r |
| [`resultados/transcripcion_v1_reserva.txt`](resultados/transcripcion_v1_reserva.txt) | The signs of folio 299v |
| [`resultados/prediccion_1.md`](resultados/prediccion_1.md) | What was expected of test 1, written beforehand |
| [`analisis/tabla_1607.py`](analisis/tabla_1607.py) | The first key, sealed (not to be changed) |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photos: URL, date, licence and SHA-256 |

## How to reproduce it

You need Python 3.11, and Pillow for the figures. The photos and *Don Quixote* are not included: download them following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/tabla_1607.py resultados/transcripcion_v1_trabajo.txt
python3 -I analisis/prueba_reserva.py . comprobar
python3 -I analisis/generar_textos.py .
python3 -I analisis/edicion_v3.py .
python3 -I analisis/texto_unico_v4.py .
python3 -I analisis/medir_valores_que_faltaban.py .
python3 -I analisis/edicion_v2.py .
python3 -I analisis/medir_texto_unico.py . despues
python3 -I analisis/medir_letras_que_faltan.py .
python3 -I analisis/medir_aumenta.py .
python3 -I analisis/comparar_copias_v1.py .
python3 -I analisis/prueba_reserva_ciega.py .
```

The first command compares hashes; the second reads the working folio; the third repeats test 1 (it needs *Don Quixote*); the fourth checks the reading against the key and writes these pages. The next three make the present edition, the text with the twelve changes (it needs *Don Quixote*) and the measurement of the new values. The other four repeat the edition and the measurements of the 29th (they need *Don Quixote*). The last two compare the blind copy with the first and repeat test 1 with it. The transcription was made by a model looking at the images, so no script can repeat it.

## Credits

- Photographs: Biblioteca Nacional de España, Mss/1492, images 302 and 303 ([record](https://bnedigital.bne.es/bd/es/card?id=f2a609a2-4b06-4c18-8437-000108900d64)), CC BY 4.0.
- The lead that the letter was undeciphered comes from Cyphersolver ([entry 11984](https://cyphersolver.com/solve/11984.html)). The idea of making a single text is Dan Bourdeau's ([issue 4274](https://github.com/dbourdeau/cyphersolver/issues/4274)).
- Comparison text for test 1: Cervantes, *Don Quixote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
