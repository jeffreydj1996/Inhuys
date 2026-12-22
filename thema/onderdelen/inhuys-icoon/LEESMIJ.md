# inhuys-icoon

Eén snippet met 23 lijniconen in huisstijl (spoor D). Raster 24 x 24, lijndikte 1,5, ronde uiteinden en hoeken, geen vulling, `stroke="currentColor"`: het thema bepaalt de kleur (merkbruin `#695b4d` op `#faf8f5` of `#dfd5c7`). Eigen werk, met de hand getekend; geen bestaande set overgenomen.

Aanroep: `{% render 'inhuys-icoon', naam: 'levering', maat: 24, klasse: '' %}`
- `maat` is de zijde in px (standaard 24; kleinste bedoelde maat 20).
- `klasse` komt achter `inhuys-icoon` in het class-attribuut.
- Altijd `aria-hidden="true"` en `focusable="false"`: zet de betekenis in tekst naast het icoon of in het `aria-label` van de knop of link.
- Een onbekende naam geeft niets.
- Bron: `svg/<naam>.svg` (los te gebruiken); snippet en svg's komen uit `data/tmp/site-compleet/maak_iconen.py` + `iconen.json`.

| Naam | Bedoeld voor |
|---|---|
| levering | vertrouwensregel bij de koopknop, levering, bezorging |
| retour | retour en herroepen |
| betalen | veilig betalen, betaalmethoden |
| showroom | showroom, bezoek ons |
| advies | interieuradvies, "Zo werken we", Flitsadvies |
| maatwerk | maatwerk, op maat gemaakt |
| materiaal | materiaal, stalen, "Waarom InHuys" (eerlijk over materiaal) |
| onderhoud | onderhoud en verzorging |
| afmeting | maten, afmetingen, maatvoering |
| telefoon | niet in gebruik sinds 22 december 2026 (besluit eigenaar: niet bellen); de naam blijft bestaan |
| email | e-mail (voet, contact) |
| whatsapp | WhatsApp (voet, contact, mobiele onderbalk) |
| filter | filterknop en filterlade |
| zoeken | zoekveld en zoekknop |
| winkelwagen | winkelwagen en lade (tasvorm) |
| account | account en inloggen |
| sluiten | lade of paneel sluiten, filter wissen |
| pijl | pijl naar rechts: "Lees meer", doorklikken |
| vinkje | gekozen filter, "op voorraad", bevestiging |
| hart | favorieten |
| kalender | afspraak maken, adviesgesprek plannen |
| plaats | locatie, adres showroom |
| klok | levertijd, openingstijden |

Overzicht op 20, 24 en 32 px: `analyse/schermafdrukken/2026-12-03/iconen-overzicht.png`.
