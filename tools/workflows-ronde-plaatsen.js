export const meta = {
  name: 'orderchamp-ronde-plaatsen',
  description: 'Orderchamp-ronde: gecontroleerde teksten op de Orderchamp-concepten zetten (blijven concept) en per variant een foto koppelen met Nederlandse alt-teksten',
  phases: [
    { title: 'Plaatsen', detail: 'tekst op het concept, één product per mutatie', model: 'sonnet' },
    { title: "Foto's", detail: 'foto per variant en alt-teksten', model: 'sonnet' },
  ],
}

const W = '/home/user/Inhuys'
const modellen = args.modellen.map(m => typeof m === 'string' ? { model: m } : m)

const plaats = x => `Werkmap ${W}. Zet onze inhoud op de door Orderchamp geïmporteerde concepten van model ${x.model} (status DRAFT, merk Pole To Pole), volgens je vaste werkwijze voor een Orderchamp-concept: controlequery vooraf (status DRAFT, varianten, aantal beelden), daarna productUpdate met alleen title, handle, descriptionHtml, seo, productType, tags, category, metafields en collectionsToJoin uit data/out/productSet-<handle>.json; nooit variants, productOptions, files, media, vendor, prijzen, voorraad of status. De gids staan in data/ids.json onder producten (gebruik ze letterlijk, lees ze met python3 -I). Eén product per mutatie. De handles van dit model: alle regels met "model": "${x.model}" onder de sleutel klaar in data/tmp/ronde/batch-${args.batch}-klaar.json (lees ze met python3 -I; staat er geen enkele regel, dan is er niets te doen en meld je dat).
Geeft collectionsToJoin een fout, laat dat veld dan weg en meld het. Staat een product niet op DRAFT: sla het over en meld het.
Verificatie achteraf per product met een aparte query, precies deze velden: id handle title status productType tags category { id } seo { title description } descriptionHtml metafields(first: 30) { nodes { namespace key type value } } variants(first: 20) { nodes { sku price inventoryQuantity } } mediaCount { count }. Laat de ruwe uitkomst in je toolresultaat staan en typ niets over.
Status blijft DRAFT; niets publiceren. Voer status.py niet uit, wijzig data/ids.json niet, commit niet. Meldt de beveiliging GEBLOKKEERD: stop met dat product en meld het letterlijk.
Eindantwoord in hoogstens 6 regels: per product userErrors, en of varianten en aantal beelden ongewijzigd zijn.`

const fotos = x => `Lees je opdracht in ${W}/data/tmp/ronde/fotos-opdracht.txt en voer hem uit voor alle producten in het fotobestand ${W}/data/tmp/ronde/${x.model}-fotos.json. Scratchmap voor de beelden: /tmp/claude-0/-home-user-Inhuys/260fa1f5-5941-5916-9ab1-87df4acf54d3/scratchpad/fotos-${x.model} (maak hem aan).`

const uit = await pipeline(
  modellen,
  x => agent(plaats(x), { agentType: 'shopify-uitvoerder', model: 'sonnet', phase: 'Plaatsen', label: `plaats:${x.model}` }),
  (r, x) => agent(fotos(x), { model: 'sonnet', phase: "Foto's", label: `fotos:${x.model}` }).then(f => ({ model: x.model, plaatsen: (r || '').slice(0, 120), fotos: (f || '').slice(0, 260) }))
)
return { batch: args.batch, modellen: modellen.map((x, i) => uit[i] || { model: x.model, fout: 'mislukt' }) }
