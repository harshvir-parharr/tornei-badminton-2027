# Genera la pagina dei tornei FIBa 2027 (livelli D/E) con distanze da Parma.
import sys, html
from urllib.parse import quote_plus

OUT = sys.argv[1]
TS = "https://fiba.tournamentsoftware.com"

# type: both | d | e
T = [
 dict(m="GEN", d="16–17", s="2027-01-16", e="2027-01-17", name="1° Torneo Leonardo da Vinci", org="Challenge a livelli / Master · BC Milano",
      lv="B C D", extra="M35 · M55", type="d", venue="PalaBadminton (BC Milano)", addr="Via Giovanni Cimabue 26, Milano",
      st="prob", km=131, t="1 h 40", w=55, page=None, prev=None),
 dict(m="GEN", d="16–17", s="2027-01-16", e="2027-01-17", name="1° Torneo Acqui Terme", org="Challenge a livelli / Challenge / Master · Acqui Badminton",
      lv="A C D", extra="U17 · U15 · M35 · M55", type="d", venue="Palestra Ex Caserma Battisti", addr="Piazza Facelli, Acqui Terme (AL)",
      st="ok", km=198, t="2 h 20", w=83, page="4E567398-37D7-4277-AA2A-7DF230DE3F52", prev=None),
 dict(m="GEN", d="30–31", s="2027-01-30", e="2027-01-31", name="1° Torneo Li-Ning Città di Nova", org="Challenge a livelli · Pol. di Nova",
      lv="C D E", extra="", type="both", badge="★ Più vicino", badge_cls="top", venue="Palestra Scuola Media Segantini", addr="Via Leonardo da Vinci, Nova Milanese (MB)",
      st="ok", km=143, t="1 h 40", w=60, page="FD9D1CB2-DABE-493B-80F8-828989ECB887", prev=None),
 dict(m="FEB", d="13–14", s="2027-02-13", e="2027-02-14", name="1° Torneo Novi", org="Challenge a livelli · Boccardo Novi",
      lv="B C D E", extra="", type="both", venue="Palestra Boccardo", addr="Via Ferrando Scrivia 24, Novi Ligure (AL)",
      st="prev", stl="Sede 2026", km=168, t="1 h 55", w=70, page=None, prev=("34FCA530-55BD-4B11-8057-12A7469AB7B9", "2026")),
 dict(m="FEB", d="27–28", s="2027-02-27", e="2027-02-28", name="3° Memorial Sandro Torresi", org="Challenge a livelli / Challenge · Brescia Sport Più",
      lv="A B C D", extra="U13", type="d", venue="Palazzetto dello Sport", addr="Via Piave 17, Pontoglio (BS)",
      st="prev", stl="Sede 2026", km=145, t="1 h 45", w=60, page=None, prev=("857C161A-E90F-49B5-83B7-EB471C40251C", "2026")),
 dict(m="FEB", d="27–28", s="2027-02-27", e="2027-02-28", name="2° Torneo Acqui Terme", org="Challenge a livelli / Challenge / Master · Acqui Badminton",
      lv="A C D", extra="U17 · U15 · M35 · M55", type="d", venue="Palestra Ex Caserma Battisti", addr="Piazza Facelli, Acqui Terme (AL)",
      st="ok", km=198, t="2 h 20", w=83, page="0B1B0BA0-DC37-4546-9082-C97801AA23D9", prev=None),
 dict(m="APR", d="17–18", s="2027-04-17", e="2027-04-18", name="1° Torneo Alba", org="Challenge a livelli / Master · Alba Shuttle",
      lv="A C D E", extra="M35 · M55", type="both", venue="PalaShuttle Montessori", addr="Corso Europa 74, Alba (CN)",
      st="prob", warn="Il Grand Prix di Alba si gioca a Canale (CN): controlla il bando", km=221, t="2 h 30", w=92, page=None, prev=None),
 dict(m="MAG", d="8–9", s="2027-05-08", e="2027-05-09", name="2° Torneo Novi", org="Challenge a livelli · Boccardo Novi",
      lv="B C D E", extra="", flag="E da verificare sul bando", type="both", venue="Palestra Boccardo", addr="Via Ferrando Scrivia 24, Novi Ligure (AL)",
      st="prev", stl="Sede 2026", km=168, t="1 h 55", w=70, page=None, prev=("28DBEA79-2C46-46F7-92F5-E1E6320055EF", "2026")),
 dict(m="MAG", d="22–23", s="2027-05-22", e="2027-05-23", name="5° Torneo Città dei Mille", org="Challenge a livelli / Master · CUS Bergamo",
      lv="B C D", extra="M35 · M55", type="d", venue="Impianto CUS Bergamo", addr="Via Verdi 56, Dalmine (BG)",
      st="prev", stl="Sede 2026", km=162, t="1 h 45", w=68, page=None, prev=("71ED25BB-0B69-4B7D-B83E-3B2B91196173", "2026")),
 dict(m="GIU", d="12–13", s="2027-06-12", e="2027-06-13", name="2° Torneo Città di Lecco", org="Challenge a livelli / Master · BCC Lecco",
      lv="D E", extra="M35 · M55", flag="Solo per D ed E", flag_cls="g", type="both", badge="Solo D + E", venue="Palestra Manzoni", addr="Via Dante Alighieri 54, Lecco",
      st="prev", stl="Sede 2025/26", km=178, t="2 h 10", w=74, page=None, prev=("488DCF79-BD0E-4BAB-95EF-45BDD9FACE9E", "2025")),
 dict(m="GIU", d="26–27", s="2027-06-26", e="2027-06-27", name="1° Torneo Casella", org="Challenge a livelli / Challenge · Genova BC",
      lv="A C D E", extra="U15", type="both", venue="Palazzetto dello Sport", addr="Via Aldo Moro 2, Casella (GE)",
      st="prev", stl="Sede 2026", km=196, t="2 h 20", w=82, page=None, prev=("26E07771-79BF-4A50-AE46-200B8F001CCE", "2026")),
 dict(m="SET", d="18–19", s="2027-09-18", e="2027-09-19", name="3° Torneo La Montagnetta", org="Challenge a livelli / Challenge / Master · BC Milano",
      lv="B C D", extra="U13 · M35 · M55", type="d", venue="PalaBadminton", addr="Via Giovanni Cimabue 26, Milano",
      st="prev", stl="Sede 2026", km=131, t="1 h 40", w=55, page=None, prev=("D7FD8568-B331-49BF-807A-85319FD894EA", "2026")),
 dict(m="OTT", d="2–3", s="2027-10-02", e="2027-10-03", name="2° Torneo Cortemilia", org="Challenge a livelli / Challenge / Master · Acqui Badminton",
      lv="A C D E", extra="U15 · M35 · M55", type="both", venue="Palestra Comunale", addr="Corso Einaudi 14, Cortemilia (CN)",
      st="prev", stl="Sede 2026", km=232, t="2 h 55", w=97, page=None, prev=("07C5F6FE-6095-4FC9-853D-0E8BB6389604", "2026")),
 dict(m="OTT", d="16–17", s="2027-10-16", e="2027-10-17", name="3° Torneo Acqui Terme", org="Challenge a livelli / Challenge / Master · Acqui Badminton",
      lv="A C D", extra="U15 · M35 · M55", type="d", venue="Palestra Ex Caserma Battisti", addr="Piazza Facelli, Acqui Terme (AL)",
      st="prev", stl="Sede 2026", km=198, t="2 h 20", w=83, page=None, prev=("D2785C8A-DD65-4264-A135-A894A11A17DF", "2026")),
 dict(m="OTT", d="30–31", s="2027-10-30", e="2027-10-31", name="2° Torneo Casella", org="Challenge a livelli · Genova BC",
      lv="A C E", extra="", flag="niente D", type="e", venue="Palazzetto dello Sport", addr="Via Aldo Moro 2, Casella (GE)",
      st="prev", stl="Sede 2026", km=196, t="2 h 20", w=82, page=None, prev=("12ABFED1-389E-4E24-BA71-1ABD8E5653E5", "2026")),
 dict(m="NOV", d="13–14", s="2027-11-13", e="2027-11-14", name="3° Torneo Novi", org="Challenge a livelli · Boccardo Novi",
      lv="B C D E", extra="", type="both", venue="Palestra Boccardo", addr="Via Ferrando Scrivia 24, Novi Ligure (AL)",
      st="prev", stl="Sede 2026", km=168, t="1 h 55", w=70, page=None, prev=("90F8E7BA-6B03-4161-B8E6-E2AB31CE5C46", "2026")),
 dict(m="NOV", d="27–28", s="2027-11-27", e="2027-11-28", name="Torneo Alba (novembre)", org="Challenge a livelli / Master · Alba Shuttle",
      lv="A C D E", extra="M35 · M55", type="both", venue="PalaShuttle Montessori", addr="Corso Europa 74, Alba (CN)",
      st="prob", km=221, t="2 h 30", w=92, page=None, prev=None),
]

ST = {"ok": "Sede 2027 confermata", "prob": "Sede probabile"}
PIN = '<svg class="ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
MAP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/></svg>'
SHUTTLE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
CAR = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 17h14M6 17v2M18 17v2M3 13l2-6a2 2 0 0 1 2-1.4h10A2 2 0 0 1 19 7l2 6v4H3z"/><circle cx="7.5" cy="13.5" r="1"/><circle cx="16.5" cy="13.5" r="1"/></svg>'

def e(s): return html.escape(s, quote=True)

def card(i, x):
    levels = "".join(f'<span class="c {l if l in "DE" else ""}">{l}</span>' for l in x["lv"].split())
    extra = f'<span class="extra">+ {e(x["extra"])}</span>' if x.get("extra") else ""
    flag = f'<span class="flag {x.get("flag_cls","")}">{e(x["flag"])}</span>' if x.get("flag") else ""
    badge = ""
    if x.get("badge"):
        badge = f'<span class="badge {x.get("badge_cls","")}">{e(x["badge"])}</span>'
    elif x["type"] == "both":
        badge = '<span class="badge">D + E</span>'
    stl = x.get("stl") or ST[x["st"]]
    warn = f'<span class="warn">⚠ {e(x["warn"])}</span>' if x.get("warn") else ""
    maps = "https://www.google.com/maps/dir/?api=1&origin=Parma&destination=" + quote_plus(x["addr"].replace(" (", ", ").replace(")", ""))
    if x["page"]:
        fiba = f'{TS}/tournament/{x["page"]}'
        fiba_lbl = "Torneo su FIBa"
        fiba_note = '<span class="pub ok">✓ Pagina 2027 già pubblicata su FIBa</span>'
    else:
        fiba = f'{TS}/find?DateFilterType=0&StartDate={x["s"]}&EndDate={x["e"]}'
        fiba_lbl = "Cerca su FIBa"
        prev = ""
        if x["prev"]:
            prev = f' · <a href="{TS}/tournament/{x["prev"][0]}" target="_blank" rel="noopener noreferrer">vedi edizione {x["prev"][1]} ↗</a>'
        fiba_note = f'<span class="pub">Pagina 2027 non ancora pubblicata{prev}</span>'
    return f'''
<article class="card{' both' if x['type']=='both' else ''}" data-type="{x['type']}" data-km="{x['km']}" data-order="{i}">
  <header class="ch">
    <div class="date"><span class="m">{x['m']}</span><span class="d">{x['d']}</span><span class="w">sab–dom</span></div>
    {badge}
  </header>
  <div class="cb">
    <h3>{e(x['name'])}</h3>
    <p class="org">{e(x['org'])}</p>
    <div class="lv">{levels}{extra}{flag}</div>
    <div class="venue">{PIN}<div><b>{e(x['venue'])}</b><span class="addr">{e(x['addr'])}</span><span class="st {x['st']}">{e(stl)}</span>{warn}</div></div>
    <div class="trip">{CAR}<div class="nums"><b>{x['km']} km</b><span>≈ {x['t']} da Parma</span></div><div class="bar" aria-hidden="true"><i style="--w:{x['w']}%"></i></div></div>
    <div class="actions">
      <a class="btn primary" href="{e(maps)}" target="_blank" rel="noopener noreferrer">{MAP}<span>Percorso</span></a>
      <a class="btn fiba" href="{e(fiba)}" target="_blank" rel="noopener noreferrer">{SHUTTLE}<span>{fiba_lbl}</span></a>
    </div>
    {fiba_note}
  </div>
</article>'''

n_all = len(T); n_both = sum(t["type"]=="both" for t in T); n_d = sum(t["type"]=="d" for t in T); n_e = sum(t["type"]=="e" for t in T)
cards = "".join(card(i+1, x) for i, x in enumerate(T))

with open(sys.argv[2], encoding="utf-8") as f:
    tpl = f.read()
page = (tpl.replace("{{CARDS}}", cards).replace("{{N_ALL}}", str(n_all)).replace("{{N_BOTH}}", str(n_both))
          .replace("{{N_D}}", str(n_d)).replace("{{N_E}}", str(n_e)))
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(page)
print("ok", n_all, n_both, n_d, n_e)
