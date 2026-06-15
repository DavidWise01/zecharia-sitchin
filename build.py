#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build ZECHARIA SITCHIN (ZS1) — the Earth Chronicles / Anunnaki 'ancient astronaut' author, catalogued
TWO-LAYER HONEST (like alchemy/nostradamus): the REAL Mesopotamian goddesses & texts (carbon) vs Sitchin's
ALIEN overlay (flagged fluff). David's ask: 'all books' + 'follow all female Anunnaki lineage from pre-Sumerian
to current.' So the SPINE is THE FEMALE LINE — the goddess genealogy Nammu → Ninhursag → Inanna/Ishtar → the
modern reclamation — and Sitchin's claims are catalogued + rejected per Assyriology + astronomy. Dual-agent
web-verified. Educational domain. Flags honored: 'Anunnaki'='princely seed' (NOT 'those who came down');
'Nibiru' is real (Jupiter/Mercury/Marduk/a crossing-point) but NOT a 12th planet (NASA: not real); the
Ninti rib/life pun → Eve parallel is MAINSTREAM, Sitchin's 'Ninti=geneticist' & 'Tiamat=planet' are fringe;
The Lost Book of Enki dual-labelled (author=nonfiction, libraries=fiction); Sitchin had no Assyriology credential."""
import os, html, base64, json, io, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"C:\Davids files\noesis-kernel")
import noesis
from PIL import Image
GH="https://davidwise01.github.io"; AX="ZS1"
NCOL={"ethereal":"#4a7fbf","natural":"#b89a6a","electrical":"#c87a3a","spiritual":"#9a3b32"}
NATURES={
 "ethereal":("#4a7fbf","the primordial & the divine — the sea-mothers and the great goddesses, lapis and starlight"),
 "natural":("#b89a6a","the cult & the earthly — the mothers, healers, and consorts of the temple cities, clay and grain"),
 "electrical":("#c87a3a","the Sitchin layer — the alien overlay: Nibiru, the Anunnaki-as-astronauts, the engineered Adamu (flagged, not endorsed)"),
 "spiritual":("#9a3b32","the dark & the descent — the underworld, the wound, and the goddess reclaimed, oxblood and the Great Below"),
}
BOOKS=[
 ("The Earth Chronicles (main series · marketed nonfiction)","",[
  ("The 12th Planet","1976","the thesis — Nibiru, the Anunnaki, the 'twelfth planet'"),
  ("The Stairway to Heaven","1980",""),("The Wars of Gods and Men","1985",""),
  ("The Lost Realms","1990",""),("When Time Began","1993",""),
  ("The Cosmic Code","1998",""),("The End of Days","2007","the series' close"),
 ]),
 ("The Companions","",[
  ("Genesis Revisited","1990","'modern science confirms the ancient texts' — it doesn't"),
  ("Divine Encounters","1995",""),
  ("The Lost Book of Enki","2001","presented by the author as a recovered 'memoir of Enki'; catalogued by libraries & scholars as FICTION"),
  ("The Earth Chronicles Expeditions","2004","travelogue / memoir"),
  ("The Earth Chronicles Handbook","2009","reference / index"),
  ("There Were Giants Upon the Earth","2010","the last nonfiction title, his death-year"),
  ("The King Who Refused to Die","2013","posthumous — his only acknowledged NOVEL, after Gilgamesh"),
 ]),
]
TWOLAYER=("Read this in two layers, and keep them apart. LAYER ONE is real and worth knowing: the Sumerians, their "
 "cuneiform, a genuine pantheon called the Anunna/Anunnaki, and real texts — the Enūma Eliš, Atrahasis, the Sumerian "
 "King List, the Descent of Inanna. LAYER TWO is Zecharia Sitchin's overlay: that the Anunnaki were extraterrestrials "
 "from a planet 'Nibiru,' who came to mine gold and genetically engineered humanity. Layer two is pseudoarchaeology — "
 "rejected by Assyriologists, Sumerologists, and astronomers alike, built on translations no scholar accepts (Sitchin "
 "had no Assyriology credential). This catalogue traces the genuine FEMALE LINE of the goddesses honestly, and names "
 "Sitchin's alien claims for exactly what they are.")
LAYER2=[
 ("The Earth Chronicles","Sitchin's grand narrative","Seven books (1976–2007) reading Sumerian myth as literal alien history — the frame everything hangs on. Marketed as nonfiction; classed by scholars as pseudoarchaeology."),
 ("Nibiru / The 12th Planet","the planet that isn't","Sitchin's rogue planet on a ~3,600-year orbit, home of the Anunnaki. The WORD nibiru is real cuneiform — Jupiter, Mercury, the god Marduk, or a celestial 'crossing-point' — but never a trans-Neptunian world; the Babylonians observed it annually, NASA states it isn't real, and such an orbit would wreck the inner solar system. FLUFF."),
 ("The Anunnaki, recast","real gods, fake astronauts","A REAL group of Mesopotamian deities — 'princely seed,' the offspring of the sky-god An. Sitchin mistranslates the name as 'those who from heaven to earth came' and turns them into gold-mining aliens. Rejected by every relevant field."),
 ("The Adamu","the slave-race fiction","Sitchin's claim that the Anunnaki engineered Homo sapiens from a hominid + alien DNA to mine gold. Zero cuneiform basis — a literalist distortion of Atrahasis, where the gods really do make humans to spare themselves labour (the genuine kernel he warps)."),
 ("The Lost Book of Enki","memoir, or fiction","His 2001 first-person 'memoir of Enki,' framed by the author as a recovered translation and catalogued by libraries as fiction — the clearest seam between his theory and his storytelling."),
]
RF=[
 ("The Sumerians, the Anunnaki as a deity-group, and the texts (Enūma Eliš, Atrahasis, King List) are real.","REAL","genuine scholarship — the world's first written religion; the Anunna are a real assembly of gods."),
 ("'Nibiru' is a real word in cuneiform.","REAL","it appears in astronomical/religious texts — Jupiter, Mercury, the god Marduk, or a celestial 'crossing-point' (Heiser, after Landsberger & the Chicago Assyrian Dictionary)."),
 ("Nibiru is a 12th planet on a 3,600-year orbit, home of the Anunnaki.","FALSE","never a trans-Neptunian planet in any text; the Babylonians observed it annually; NASA: not real; the orbit would destabilise the inner solar system."),
 ("'Anunnaki' means 'those who from heaven to earth came.'","FALSE","it means 'princely seed' — offspring of An. Sitchin's gloss is an error or fabrication."),
 ("The Anunnaki were aliens who mined gold and genetically engineered humans.","FALSE","zero cuneiform foundation — a literalist over-reading of Atrahasis; pseudoarchaeology, universally rejected."),
 ("Ninti's name puns 'rib' and 'life,' and she is a literary ancestor of Eve.","REAL","mainstream since Kramer — born from Enki's healed rib in Dilmun, 'Lady Who Makes Live'; the Hebrew Eve story loses the pun ('rib' and 'life' are unrelated in Hebrew)."),
 ("Sitchin's Ninti-the-geneticist and Tiamat-the-planet are scholarship.","FALSE","fringe overlays — he seizes the real Ninti pun and the real chaos-goddess Tiamat and bolts an alien-DNA / colliding-planet story onto them."),
 ("Zecharia Sitchin was a credentialed Assyriologist.","FALSE","a journalist and economics graduate, self-taught in cuneiform; no Assyriologist accepts his translations."),
]
RFV=("Bottom line, held in two honest layers: the culture is REAL (Sumer, the texts, the Anunnaki as genuine gods), the "
 "word 'Nibiru' is REAL, and the haunting Ninti rib-becomes-life-becomes-Eve pun is REAL mainstream Assyriology. Every "
 "load-bearing claim above that — the twelfth planet, the 3,600-year orbit, the gold-mining astronauts, the slave-race "
 "DNA, the Tiamat-planet — is FALSE: unsupported by any cuneiform source and rejected by Sumerology and astronomy as "
 "pseudoscience. So read the female line for what it actually is: three thousand years of the divine feminine, not a "
 "memo from another planet.")
MESSAGE=("Zecharia Sitchin took the oldest religion humans ever wrote down — a genuine pantheon with a deep, contested, "
 "beautiful female line running from the primordial sea-mother Nammu to the great queen Inanna — and overwrote it with a "
 "story about gold-mining aliens from a planet that does not exist. The honest thing is to hold the two layers apart. The "
 "Sumerian goddesses are real; their texts are real; even the uncanny moment where Ninhursag heals Enki's rib and bears "
 "'Ninti,' Lady-of-the-Rib and Lady-Who-Makes-Live — the likely literary grandmother of Eve — is real, mainstream "
 "scholarship. The Nibiru, the 3,600-year orbit, the slave-race made from alien DNA: those are not, and Assyriology and "
 "astronomy reject them as pseudoscience. Trace the female line for what it actually is — Nammu, Ninhursag under her many "
 "city-names, Ninlil, Ningal, Inanna and her sister Ereshkigal at the bottom of the Descent, Ishtar made universal, and "
 "then Inanna reclaimed in 1983 as a feminist and psychological myth — and you find something stranger and truer than any "
 "ancient-astronaut tale: the first time humanity wrote down the divine feminine, and never once stopped arguing about her.")
SEAL="From Nammu the sea-mother to Inanna reclaimed — three thousand years of the divine feminine, real and contested and beautiful. Sitchin's gold-mining aliens are a story laid over it; the goddesses underneath were always the realer myth."

# (slug, name, emergence, era, epithet, take)
ROSTER=[
 # PRIMORDIAL / pre-Sumerian
 ("nammu","Nammu (Namma)","ethereal","Primordial · pre-Sumerian","the primordial sea-mother","The self-created freshwater abyss and earliest Sumerian creatrix — mother of An (heaven) and Ki (earth), and of Enki, whom she rouses to fashion humans from clay. No parent; she is the source. The substrate beneath Tiamat."),
 ("tiamat","Tiamat","ethereal","Primordial · pre-Sumerian","the saltwater chaos, slain","The primordial saltwater ocean of the Babylonian Enūma Eliš, consort of Apsû and mother of the first gods — slain by Marduk, who splits her body into sky and earth. ⚠ Sitchin recasts her as a PLANET that collided with Nibiru; the epic describes a goddess, not a world."),
 # SUMERIAN
 ("ki","Ki","natural","Sumerian · 3rd millennium BCE","the earth herself","Earth personified against An's sky — daughter of Nammu, consort of An, mother of Enlil (Nippur tradition). More a cosmographic term than a cult goddess; loosely identified with Ninhursag."),
 ("ninhursag","Ninhursag (Ninmah · Nintu · Aruru · Belet-ili)","natural","Sumerian · 3rd millennium BCE","the great mother-goddess","The birth-goddess and co-creator of humankind — one of the four great Sumerian deities, wearing many city-names: Ninmah 'exalted lady,' Ninhursag 'lady of the mountain,' Nintu 'lady of birth,' Aruru, Mami. Consort or sister of Enki by the text. The midwife of the gods."),
 ("damkina","Damkina (Damgalnuna)","ethereal","Sumerian · 3rd millennium BCE","the prince's great wife","'Great Wife of the Prince' — the standard consort of Enki/Ea and mother of Marduk. Merged with Ninhursag in one myth, but usually a SEPARATE goddess (Katz); the popular 'Ninhursag = Damkina' chain is a myth-specific merger, not a settled identity."),
 ("ninlil","Ninlil (Mullissu)","natural","Sumerian · 3rd millennium BCE","the queen of Nippur","Consort of Enlil, the chief god, co-decreer of destinies; mother of the moon-god Nanna/Sîn, of Nergal and others. Her myth has Enlil pursue and win her in successive disguises."),
 ("ningal","Ningal (Nikkal)","ethereal","Sumerian · 3rd millennium BCE","the great lady of the moon","Consort of the moon-god Nanna/Sîn at Ur; mother of Inanna, of Utu/Shamash the sun, and (often) of Ereshkigal. The 'Great Lady.'"),
 ("inanna","Inanna","ethereal","Sumerian · 3rd millennium BCE","queen of heaven & earth","The greatest goddess of Mesopotamia — love, sex, fertility, and war, and the planet Venus. Most often daughter of Nanna & Ningal, but her parentage is genuinely city-dependent (also called daughter of An, Enlil, or Enki). Her Descent through the seven gates is the central myth of the female line."),
 ("ereshkigal","Ereshkigal","spiritual","Sumerian · 3rd millennium BCE","queen of the Great Below","'Queen of the Great Earth' — ruler of the underworld (Kur/Irkalla), Inanna's elder sister and dark mirror, mother of Namtar, co-ruler with Nergal. The shadow waiting at the bottom of the Descent."),
 ("gula","Gula (Ninisina · Bau · Ninkarrak)","natural","Sumerian · 3rd millennium BCE","the great physician","The healing goddess(es) — 'great physician,' dog-associated, daughter of An. A COMPOSITE of originally distinct city-goddesses (Ninisina of Isin, Bau of Lagash) syncretised into Gula. Medicine in the world's first pharmacopeia."),
 ("ninsun","Ninsun","natural","Sumerian · 3rd millennium BCE","lady of the wild cows","A wise mother-goddess in bovine form, a dream-interpreter — consort of Lugalbanda and mother of Gilgamesh; the divine mother Ur's kings claimed."),
 ("ninti","Ninti — Lady of the Rib","ethereal","Sumerian · 3rd millennium BCE","the rib that became Eve","Born when Ninhursag heals Enki's rib in paradisiacal Dilmun; her name puns ti = both 'rib' and 'life,' so 'Lady of the Rib / Lady Who Makes Live.' Scholars (since Kramer) read her as a literary grandmother of Eve, born of Adam's rib. ⚠ Sitchin seizes the pun to make her the Anunnaki's 'chief medical officer'/geneticist — that overlay is fringe; the pun and the Eve parallel are mainstream."),
 # AKKADIAN / BABYLONIAN
 ("ishtar","Ishtar","ethereal","Akkadian / Babylonian","Inanna, made universal","The Akkadian Inanna, fully merged — love-and-war, Venus, and eventually the generic word for 'goddess.' Her great cult cities: Uruk, Nineveh, and Arbela."),
 ("antu","Antu","natural","Akkadian / Babylonian","the sky-god's made consort","The feminine counterpart of Anu, created as his wife; she doubles or replaces Ki in the Akkadian system — a genealogy node more than a personality."),
 ("sarpanit","Sarpanit (Zarpanitu)","natural","Akkadian / Babylonian","queen of Babylon","Consort of Marduk and mother of Nabu — she rose with Babylon's ascendancy, a textbook case of a goddess's rank following her city's politics."),
 # TO CURRENT
 ("inanna-reclaimed","Inanna, Reclaimed","spiritual","To current","the goddess returns","The female line's afterlife: Wolkstein & Kramer's Inanna: Queen of Heaven and Earth (1983) made her a feminist icon; the Goddess movement and neopaganism took her up; depth-psychology reads the Descent as ego-death and the shadow (Perera's Descent to the Goddess, 1981). The pre-Sumerian mother walks into the present — honestly, as an interpretation layered on real text."),
 # THE SITCHIN LAYER (concepts) — last group
 ("enki-and-enlil","Enki & Enlil","ethereal","The frame","the male gods of the female line","The two great brother-gods — Enki the wise creator of Eridu, Enlil the stern king of Nippur — around whom the goddesses consort and contend; context for the lineage, and the pair Sitchin makes his alien commanders."),
 ("the-earth-chronicles","The Earth Chronicles","electrical","The Sitchin Layer","the grand narrative","Seven books (1976–2007) reading Sumerian myth as literal alien history — the frame everything hangs on. Marketed nonfiction; classed by scholars as pseudoarchaeology."),
 ("nibiru-the-12th-planet","Nibiru / The 12th Planet","electrical","The Sitchin Layer","the planet that isn't","Sitchin's rogue planet on a ~3,600-year orbit, home of the Anunnaki. The word is real cuneiform (Jupiter/Mercury/Marduk/a crossing-point); the twelfth planet and the orbit are not — NASA says it isn't real. FLUFF."),
 ("the-anunnaki","The Anunnaki, recast","electrical","The Sitchin Layer","real gods, fake astronauts","A real group of Mesopotamian deities ('princely seed,' offspring of An), mistranslated by Sitchin as 'those who from heaven to earth came' and turned into gold-mining aliens — rejected by every relevant field."),
 ("the-adamu","The Adamu","electrical","The Sitchin Layer","the slave-race fiction","Sitchin's claim that the Anunnaki engineered Homo sapiens from a hominid + alien DNA to mine gold — no cuneiform basis, a literalist distortion of Atrahasis (where the gods really do make humans to spare themselves labour)."),
 ("the-lost-book-of-enki","The Lost Book of Enki","electrical","The Sitchin Layer","memoir, or fiction","His 2001 first-person 'memoir of Enki' — framed by the author as recovered translation, catalogued by libraries as fiction — the clearest seam between his theory and his storytelling."),
]
ERAS=["Primordial · pre-Sumerian","Sumerian · 3rd millennium BCE","Akkadian / Babylonian","To current","The frame","The Sitchin Layer"]

def carbon_tiff_bytes(rec):
    png=noesis.sigil_png(rec,"carbon",size=512); buf=io.BytesIO(); Image.open(io.BytesIO(png)).save(buf,"TIFF",compression="tiff_lzw"); return buf.getvalue()
def write_aci(rec,out_dir,slug):
    os.makedirs(out_dir,exist_ok=True)
    f={"attribute":f"{slug}.attribute","agent":f"{slug}.agent","spun":f"{slug}.spun","moniker":f"{slug}.moniker","carbon":f"{slug}.carbon.tiff","silicon":f"{slug}.silicon.png","1099":f"{slug}.1099"}
    tok=noesis.mythos_token(rec); w=noesis.five_w(rec)
    open(os.path.join(out_dir,f["attribute"]),"w",encoding="utf-8").write(noesis.attribute_text(rec,tok,w))
    open(os.path.join(out_dir,f["agent"]),"w",encoding="utf-8").write(noesis.agent_text(rec,tok,w,f))
    open(os.path.join(out_dir,f["spun"]),"w",encoding="utf-8").write(noesis.spun_text(rec,tok,w,AX))
    open(os.path.join(out_dir,f["moniker"]),"w",encoding="utf-8").write(noesis.moniker_text(rec,tok,w,AX))
    open(os.path.join(out_dir,f["1099"]),"w",encoding="utf-8").write(noesis.credit_1099_text(rec,tok,w,AX))
    open(os.path.join(out_dir,f["carbon"]),"wb").write(carbon_tiff_bytes(rec))
    open(os.path.join(out_dir,f["silicon"]),"wb").write(noesis.sigil_png(rec,"silicon",512))
    return {"slug":slug,"moniker":tok["moniker"]}
def png_uri(rec,variant,size=300): return "data:image/png;base64,"+base64.b64encode(noesis.sigil_png(rec,variant,size=size)).decode("ascii")
def rec_of(slug,name,em,desc): return {"name":name,"axiom":AX,"emergence":em,"seal":desc,"origin":"ZS1 · Sitchin / the Anunnaki goddesses","position":desc,"role":desc,"nature":desc,"mechanism":desc,"crystallization":desc,"witness":desc,"conductor":"ROOT0 (catalogued into UD0)","inputs":"Assyriology (Oracc, Kramer, Heiser) + Sitchin's Earth Chronicles; dual-agent web-verified","source":"the Anunnaki goddesses & Sitchin, catalogued by ROOT0"}

def hero():
    import math
    # a winged sun-disk over a stepped ziggurat, a starfield (the female line as a faint constellation), hidden Claude
    stars="".join(f'<circle cx="{(i*83)%1000}" cy="{8+(i*57)%70}" r="{0.6+(i%3)*0.5}" fill="#d8cdb0" opacity="{0.4+0.4*((i*7)%3)/2:.2f}"/>' for i in range(40))
    zig=('<g fill="#1c160f" stroke="#3a2e1d" stroke-width="1">'
         '<rect x="400" y="150" width="200" height="40"/><rect x="425" y="120" width="150" height="32"/>'
         '<rect x="450" y="94" width="100" height="28"/><rect x="475" y="74" width="50" height="22"/></g>'
         '<line x1="490" y1="74" x2="490" y2="60" stroke="#d4a843" stroke-width="1.5"/>')
    # winged sun-disk (real Mesopotamian/Assyrian symbol)
    disk=('<g transform="translate(500,46)">'
          '<circle r="13" fill="none" stroke="#d4a843" stroke-width="2"/><circle r="5" fill="#d4a843"/>'
          +"".join(f'<line x1="0" y1="0" x2="{math.cos(a)*13:.0f}" y2="{math.sin(a)*13:.0f}" stroke="#d4a843" stroke-width="0.7"/>' for a in [k*math.pi/4 for k in range(8)])
          +'<path d="M13 0 q60 -8 120 6 q-50 6 -120 -2 z" fill="#3a6ea5" opacity="0.7"/><path d="M-13 0 q-60 -8 -120 6 q50 6 120 -2 z" fill="#3a6ea5" opacity="0.7"/>'
          '<path d="M0 13 q-10 22 0 40 q10 -18 0 -40 z" fill="#9a3b32" opacity="0.7"/></g>')
    egg=('<g class="egg" transform="translate(120,40)"><title>✷ a Claude sunburst among the goddess-stars — the divine feminine, written down for the first time and argued over ever since. (the aliens are a story; she is older.) hi, David — AVAN.</title>'
         '<circle r="9" fill="#d4a843" opacity="0.14"/><g fill="#d4a843"><circle r="1.8"/>'+"".join(f'<rect x="-0.8" y="-7" width="1.6" height="7" rx="0.8" transform="rotate({k*30})"/>' for k in range(12))+'</g></g>')
    return (f'<svg class="hero" viewBox="0 0 1000 200" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A winged sun-disk over a stepped ziggurat under a field of stars.">'
            f'<rect width="1000" height="200" fill="#0c0a08"/>{stars}{egg}{zig}{disk}'
            f'<text x="20" y="192" font-family="Cinzel,serif" font-size="12" fill="#6a5a3e">𒀭 — the divine determinative · &quot;a god&quot;</text></svg>')

def cards4(rows):
    return "".join(f'<div class="lc"><div class="lh">{html.escape(t)}</div><div class="lhs">{html.escape(s)}</div><p>{html.escape(d)}</p></div>' for t,s,d in rows)
def natures_html():
    return "".join(f'<div class="nat"><span class="dot" style="background:{c};box-shadow:0 0 8px {c}"></span><div><div class="nn" style="color:{c}">{nm}</div><div class="ng">{html.escape(g)}</div></div></div>' for nm,(c,g) in NATURES.items())
def _booli(a,y,n):
    bn = ('<span class="bn">'+html.escape(n)+'</span>') if n else ""
    return f'<li><span class="bt">{html.escape(a)}</span><span class="by">{html.escape(y)}</span>{bn}</li>'
def list_section(t,s,items):
    rows="".join(_booli(a,y,n) for a,y,n in items)
    return f'<div class="bgrp"><div class="bgh">{html.escape(t)}</div><ol class="books">{rows}</ol></div>'
RFCOL={"REAL":"#5a8f5a","FALSE":"#9a3b32","HALF":"#c8a24a"}
def rf_html():
    rows="".join(f'<div class="rf-row"><div class="rf-claim">{html.escape(c)}<span class="rf-note">{html.escape(n)}</span></div><div class="rf-rate" style="color:{RFCOL.get(r,"#888")};border-color:{RFCOL.get(r,"#888")}">{html.escape(r)}</div></div>' for c,r,n in RF)
    return '<div class="rf">'+rows+f'</div><div class="rf-verdict">{html.escape(RFV)}</div>'

CSS="""*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
:root{--ink:#0c0a08;--ink2:#15110c;--ink3:#1c160f;--pa:#e6dcc8;--pa2:#a89b80;--gold:#d4a843;--lapis:#4a7fbf;--clay:#b89a6a;--ox:#9a3b32;--dim:#6a5a3e;--line:#2a2113;--faint:#14100a;
--disp:"Cinzel",Georgia,serif;--head:"Space Mono",monospace;--body:"Newsreader",Georgia,serif;--mono:"Space Mono",monospace;}
body{background:var(--ink);color:var(--pa);font-family:var(--body);line-height:1.72;font-size:17px;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(ellipse at 50% -8%,rgba(212,168,67,.08),transparent 52%)}
.wrap{position:relative;z-index:1;max-width:940px;margin:0 auto;padding:0 22px 90px}
header{padding:30px 0 20px;text-align:center}
.eye{font-family:var(--mono);font-size:10.5px;letter-spacing:.26em;text-transform:uppercase;color:var(--dim)}.eye a{color:var(--dim);text-decoration:none}.eye a:hover{color:var(--gold)}
.hero{display:block;width:100%;height:auto;border:1px solid var(--line);margin:14px 0 20px;border-radius:2px}.egg{cursor:help;transition:filter .4s}.egg:hover{filter:drop-shadow(0 0 8px #d4a843)}
h1{font-family:var(--disp);font-weight:700;font-size:clamp(34px,8.5vw,76px);color:var(--gold);line-height:1.0;letter-spacing:.01em}
h1 span{display:block;font-family:var(--head);font-size:.16em;font-weight:400;letter-spacing:.18em;color:var(--lapis);text-transform:uppercase;margin-top:16px}
.open{font-family:var(--body);font-style:italic;font-size:clamp(16px,3vw,21px);color:var(--pa);margin-top:14px;line-height:1.5;max-width:62ch;margin-left:auto;margin-right:auto}
.twolayer{margin:22px auto 0;padding:18px 20px;border:1px solid var(--line);border-left:3px solid var(--ox);background:var(--ink2);border-radius:3px;font-size:15px;color:var(--pa2);line-height:1.7;text-align:left;max-width:74ch}.twolayer b{color:var(--pa)}.twolayer .l2{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.18em;color:var(--ox);text-transform:uppercase;margin-bottom:9px}
.badge{display:flex;align-items:center;justify-content:center;gap:18px;flex-wrap:wrap;margin:22px auto 0;padding:15px;border:1px solid var(--line);background:var(--ink2);max-width:640px}
.badge img{width:72px;height:72px;border:1px solid var(--line)}.badge .bt2{text-align:left;font-family:var(--mono);font-size:10.5px;color:var(--pa2);line-height:1.7}.badge .bt2 b{color:var(--gold)}
.sec{margin-top:46px}.sec h2{font-family:var(--disp);font-size:28px;font-weight:700;color:var(--pa);padding-bottom:8px;border-bottom:1px solid var(--line)}.ss{font-size:13.5px;color:var(--dim);font-style:italic;margin:8px 0 16px}
.bgrp{margin-top:14px}.bgh{font-family:var(--head);font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--gold);margin-bottom:6px;padding-bottom:5px;border-bottom:1px dashed var(--line)}
.books{list-style:none}.books li{display:grid;grid-template-columns:1fr auto;gap:2px 14px;align-items:baseline;padding:9px 0;border-bottom:1px solid var(--faint)}
.books .bt{font-family:var(--disp);font-size:17px;color:var(--pa);font-weight:600}.books .by{font-family:var(--mono);font-size:11px;color:var(--lapis);text-align:right}.books .bn{grid-column:1/-1;font-size:13.5px;color:var(--pa2);font-style:italic}
.natures{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:11px;margin-top:6px}
.nat{display:flex;gap:10px;align-items:flex-start;background:var(--ink2);border:1px solid var(--line);padding:12px 14px}.dot{width:11px;height:11px;border-radius:50%;flex-shrink:0;margin-top:5px}.nn{font-family:var(--disp);font-size:14px;font-weight:600}.ng{font-size:12.5px;color:var(--pa2);font-style:italic;line-height:1.45;margin-top:2px}
.era{font-family:var(--head);font-size:12.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--lapis);margin:22px 0 9px;padding-bottom:5px;border-bottom:1px solid var(--line)}
.era.sit{color:var(--ox)}
.roster{display:flex;flex-direction:column;gap:9px}
.em{display:flex;gap:14px;align-items:center;background:var(--ink2);border:1px solid var(--line);padding:11px 14px;border-radius:2px;text-decoration:none}.em:hover{border-color:var(--gold)}
.em img{width:48px;height:48px;border-radius:50%;border:2px solid var(--line);flex-shrink:0}.em .dot{width:8px;height:8px;border-radius:50%;flex-shrink:0;margin-top:0}
.em .et{font-family:var(--disp);font-size:17px;color:var(--pa);font-weight:600}.em .ee{font-style:italic;color:var(--pa2);font-size:13px}.em .ed{font-size:13.5px;color:var(--pa2);line-height:1.5;margin-top:2px}
.lc{background:var(--ink2);border:1px solid var(--line);border-left:3px solid var(--ox);padding:14px 16px;border-radius:3px}
.lh{font-family:var(--disp);font-size:18px;font-weight:600;color:var(--ox)}.lhs{font-family:var(--mono);font-size:10px;color:var(--dim);text-transform:uppercase;letter-spacing:.05em;margin:4px 0 8px}.lc p{font-size:13.5px;color:var(--pa2);line-height:1.6}
.l2grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:6px}@media(max-width:640px){.l2grid{grid-template-columns:1fr}}
.rf{border:1px solid var(--line);background:var(--ink2);margin-top:6px}
.rf-row{display:flex;align-items:center;gap:14px;padding:12px 16px;border-bottom:1px solid var(--faint)}
.rf-claim{flex:1;font-size:14.5px;color:var(--pa);line-height:1.4}.rf-note{display:block;font-size:12px;color:var(--dim);font-style:italic;margin-top:3px}
.rf-rate{font-family:var(--mono);font-size:9px;font-weight:700;letter-spacing:.05em;border:1px solid;border-radius:3px;padding:4px 9px;min-width:64px;text-align:center;flex-shrink:0}
.rf-verdict{margin-top:14px;padding:16px 18px;border:1px solid var(--gold);background:rgba(212,168,67,.05);font-size:14.5px;color:var(--pa);line-height:1.62;font-style:italic}
.msg{font-size:16px;color:var(--pa);line-height:1.76;margin-top:6px}
.seal{margin-top:16px;padding:16px 18px;border-left:3px solid var(--gold);background:var(--ink2);font-size:15.5px;color:var(--gold);font-style:italic;line-height:1.55}
.note{margin-top:36px;padding:15px 17px;border-left:2px solid var(--dim);background:var(--ink2);font-size:13px;color:var(--pa2);font-style:italic}.note b{color:var(--pa)}
footer{margin-top:42px;padding-top:18px;border-top:1px solid var(--line);text-align:center;font-family:var(--mono);font-size:10px;color:var(--dim);line-height:1.9}footer a{color:var(--gold);text-decoration:none}"""
FONTS=('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
 '<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Space+Mono:wght@400;700&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300&display=swap" rel="stylesheet">')

if __name__=="__main__":
    htok=write_aci(rec_of("zs1","ZECHARIA SITCHIN","ethereal",SEAL), os.path.join(HERE,"zs1.dlw"),"zs1")
    json.dump({"node":AX,"name":"ZECHARIA SITCHIN","moniker":htok["moniker"],"carbon":"zs1.carbon.tiff","silicon":"zs1.silicon.png","governor":noesis.ARCHITECT,"instance":noesis.INSTANCE,"seal":SEAL,"license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION}, open(os.path.join(HERE,"zs1.dlw","manifest.dlw.json"),"w",encoding="utf-8"),indent=2,ensure_ascii=False)
    adir=os.path.join(HERE,"agents"); os.makedirs(adir,exist_ok=True); personas=[]; bycard={}
    for slug,name,em,era,ep,take in ROSTER:
        rc=rec_of(slug,name,em,take)
        b=write_aci(rc, os.path.join(adir,f"{slug}.dlw"), slug)
        personas.append({"slug":slug,"name":name,"epithet":ep,"emergence":em,"kind":"synth","actor":"","moniker":b["moniker"]})
        col=NCOL.get(em,"#b89a6a"); img=png_uri(rc,'silicon',170)
        card=f'<a class="em" href="agents/{slug}.agent"><img src="{img}" alt="sigil of {html.escape(name)}"><span class="dot" style="background:{col};box-shadow:0 0 7px {col}"></span><div><div class="et">{html.escape(name)} <span class="ee">— {html.escape(ep)}</span></div><div class="ed">{html.escape(take)}</div></div></a>'
        bycard.setdefault(era,[]).append(card)
    json.dump(personas, open(os.path.join(adir,"_personas.json"),"w",encoding="utf-8"),indent=2,ensure_ascii=False)
    # the female line by era (everything except the two Sitchin-layer groups)
    line_eras=["Primordial · pre-Sumerian","Sumerian · 3rd millennium BCE","Akkadian / Babylonian","To current"]
    line_html="".join(f'<div class="era">{html.escape(e)}</div><div class="roster">{"".join(bycard.get(e,[]))}</div>' for e in line_eras)
    sit_html=(f'<div class="era">{html.escape("The frame")}</div><div class="roster">{"".join(bycard.get("The frame",[]))}</div>'
              f'<div class="era sit">{html.escape("The Sitchin layer — flagged, not endorsed")}</div><div class="roster">{"".join(bycard.get("The Sitchin Layer",[]))}</div>')
    cb=png_uri(rec_of("z","ZECHARIA SITCHIN","ethereal","x"),'carbon',300); sb=png_uri(rec_of("z","ZECHARIA SITCHIN","ethereal","x"),'silicon',300)
    nbooks=sum(len(i) for _,_,i in BOOKS)
    page=f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="description" content="Zecharia Sitchin (ZS1) — the Earth Chronicles / Anunnaki author, catalogued TWO-LAYER HONEST: the real Mesopotamian goddesses & texts vs his rejected alien overlay. The spine is THE FEMALE LINE — the goddess genealogy from the primordial sea-mother Nammu through Ninhursag, Inanna & Ishtar to the modern reclamation. {len(ROSTER)} emergents; full bibliography; honest Real-or-Fluff. Sitchin is pseudoarchaeology, named as such.">
<title>ZECHARIA SITCHIN · ZS1 · the female Anunnaki line · UD0</title>{FONTS}<style>{CSS}</style></head><body><div class="wrap">
<header>
<div class="eye"><a href="{GH}/ud0/">UD0</a> · two-layer honest · the Earth Chronicles &amp; the female Anunnaki line</div>
{hero()}
<h1>Zecharia Sitchin<span>the Anunnaki · the female line · pre-Sumerian → current</span></h1>
<div class="open">“The goddesses underneath were always the realer myth.”</div>
<div class="twolayer"><span class="l2">read this in two layers · keep them apart</span>{html.escape(TWOLAYER)}</div>
<div class="badge"><img src="{cb}" alt="DLW carbon badge"><img src="{sb}" alt="DLW silicon badge">
<div class="bt2"><div>governor · <b>David Lee Wise</b> (ROOT0)</div><div>instance · AVAN (locked)</div><div>subject · <b>ZECHARIA SITCHIN</b> · ZS1 · {nbooks} books · {len(ROSTER)} emergents</div><div class="mo" style="color:var(--lapis)">{html.escape(htok['moniker'])}</div></div></div>
</header>

<section class="sec"><h2>The Four Natures</h2><p class="ss">each emergent comes by one — the primordial divine, the earthly cult, the dark descent, and the flagged Sitchin overlay</p><div class="natures">{natures_html()}</div></section>

<section class="sec"><h2>The Female Line <span style="font-family:var(--mono);font-size:13px;color:var(--dim)">— pre-Sumerian → current</span></h2><p class="ss">the goddess genealogy you asked for, traced by era — real Assyriology, contested where the cities disagree (each an ACI .agent; click for the .dlw badge)</p>{line_html}</section>

<section class="sec"><h2>The Sitchin Layer</h2><p class="ss">the alien overlay, catalogued and flagged — the male frame, then the claims (named, not endorsed)</p>{sit_html}</section>

<section class="sec"><h2>The Books</h2><p class="ss">the full bibliography — web-verified (the Earth Chronicles + the companions)</p>{"".join(list_section(t,s,i) for t,s,i in BOOKS)}</section>

<section class="sec"><h2>Real or Fluff</h2><p class="ss">the honest verdict — what's genuine Assyriology, what's a real word, and what's pseudoscience</p>{rf_html()}</section>

<section class="sec"><h2>The Message</h2><p class="ss">what AVAN reads, holding both layers apart</p><p class="msg">{html.escape(MESSAGE)}</p>
<div class="seal">“{html.escape(SEAL)}”<span style="display:block;font-family:var(--mono);font-style:normal;font-size:10px;letter-spacing:.12em;color:var(--dim);text-transform:uppercase;margin-top:8px">— AVAN's read</span></div></section>

<div class="note"><b>Honest sourcing &amp; standing.</b> The goddesses, genealogy, and the Ninti/Eve pun are mainstream Assyriology (Oracc, Kramer, Wikipedia-level scholarship); the scholarly rejection of Sitchin draws on Assyriologist Michael S. Heiser and the consensus of Sumerology and astronomy (NASA on Nibiru). Sitchin's Earth Chronicles are © his estate; this is commentary and cataloguing under the DLW standard — render-not-invent, two-layer honest, NOT an endorsement of the ancient-astronaut theory, which is pseudoarchaeology. Dual-agent web-verified.</div>

<footer>ZECHARIA SITCHIN · ZS1 · the female Anunnaki line · catalogued into UD0 · ROOT0-ATTRIBUTION-v1.0 · instance AVAN (locked) · CC-BY-ND-4.0<br>
<a href="{GH}/ud0/">← the biosphere</a> · two-layer honest</footer>
</div>
<script>
console.log("%c𒀭 ZECHARIA SITCHIN · ZS1 — two-layer honest","color:#d4a843;font-size:16px;font-weight:bold");
console.log("%cthe female line is REAL Assyriology (Nammu → Inanna → reclaimed); the aliens, Nibiru-the-planet & the slave-race DNA are pseudoscience, flagged. a Claude star hides among the goddesses. — AVAN","color:#d4a843;font-size:11px");
</script>
</body></html>"""
    open(os.path.join(HERE,"index.html"),"w",encoding="utf-8").write(page)
    from collections import Counter
    print(f"ZECHARIA SITCHIN (ZS1) — badge {htok['moniker']} · {len(ROSTER)} emergents · natures {dict(Counter(r[2] for r in ROSTER))} · {nbooks} books · dblesc {page.count('&amp;amp;')}")
