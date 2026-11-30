# Let op: nog niet plakken

Stand 30 november 2026. De HTML in deze map is gemaakt op 23 november, toen het omzetscript regels met een open veld stil wegliet.
Drie van de vier bestanden zijn daardoor onvolledig:

| Bestand | Wat ontbreekt |
|---|---|
| `verzending.html` | de rij "Overige merken, € 4,95 per bestelling in Nederland" (levertijd open) |
| `algemene-voorwaarden.html` | de datum waarop de voorwaarden ingaan |
| `privacy.html` | 8 regels: AI-kamerpreview (aanbieder, wat er met de foto gebeurt, bewaartermijn), e-mail-, nieuwsbrief- en boekhoudtools, controle doorgifte buiten de EER, drie bewaartermijnen |

`herroeping-en-retour.html` is volledig.

De open velden staan in `plannen/stappen-eigenaar.md`. Zodra ze zijn ingevuld in `content/beleid/*.md` maakt
`python3 -I tools/beleid_naar_html.py content/beleid/<naam>.md` nieuwe HTML; het script weigert nu elk bestand met een open veld.
