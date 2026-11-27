#!/usr/bin/env python3
"""Erzeugt alle Seiten von davidundschlieker.de aus einer Quelle (gemeinsamer Kopf, Fuß, Raster)."""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
MAIL = "kontakt@mortimer-schlieker.de"
MAILTO = f"mailto:{MAIL}?subject=Erstgespr%C3%A4ch%20mit%20David%20%26%20Schlieker"
BASE = "https://davidundschlieker.de/"
# Zugangsschlüssel von web3forms.com (leitet Formularnachrichten an das hinterlegte Postfach weiter).
# Solange leer, öffnet das Formular ersatzweise das E-Mail-Programm mit der fertigen Nachricht.
FORM_KEY = ""

ICONS = json.loads((Path(__file__).parent / "icons.json").read_text())  # Lucide, ISC-Lizenz


def icon(name, cls="icon"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>')


def photo(slug, caption):
    for ext in ("jpg", "webp", "png"):
        f = OUT / "assets" / "fotos" / f"{slug}.{ext}"
        if f.exists():
            return f'<figure><img src="assets/fotos/{slug}.{ext}" alt="{caption}" loading="lazy" width="800" height="600"><figcaption>{caption}</figcaption></figure>'
    return f'<figure class="photo-slot">{icon("camera")}<span>Foto folgt</span><figcaption>{caption}</figcaption></figure>'

MENU = [
    ("index.html", "Start", [
        ("index.html#angebot", "Was wir anbieten"),
        ("index.html#fragen", "Die Fragen, mit denen wir anfangen"),
        ("index.html#ansatz", "Unser Ansatz"),
        ("index.html#team", "Wer wir sind"),
        ("index.html#erfahrung", "Erfahrung"),
    ]),
    ("angebot.html", "Angebot", [
        ("angebot.html#vortraege", "Vorträge und Keynotes"),
        ("angebot.html#workshops", "Workshops und Weiterbildung"),
        ("angebot.html#beratung", "Beratung und Lösungen"),
        ("angebot.html#ablauf", "So arbeiten wir"),
        ("angebot.html#foerderung", "Fördermöglichkeiten"),
    ]),
    ("ueber-uns.html", "Über uns", [
        ("ueber-uns.html#bastian-david", "Dr. Bastian David"),
        ("ueber-uns.html#mortimer-schlieker", "Dr. Mortimer Schlieker"),
    ]),
]


def header(current, has_contact=True):
    items = []
    for href, label, sub in MENU:
        cur = ' aria-current="page"' if href == current else ""
        subs = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in sub)
        items.append(f'<li class="has-sub"><a href="{href}"{cur}>{label}</a><ul class="sub">{subs}</ul></li>')
    contact = "#kontakt" if has_contact else "index.html#kontakt"
    items.append(f'<li><a class="nav-contact" href="{contact}">Kontakt</a></li>')
    return f"""<header class="site-header">
<div class="wrap header-inner">
<a class="brand" href="index.html">David &amp; Schlieker<small>KI, Kompetenz und Arbeit</small></a>
<nav aria-label="Hauptnavigation"><ul class="menu">{''.join(items)}</ul></nav>
</div>
</header>"""


CONTACT = f"""<section class="band band-ink" id="kontakt" aria-labelledby="kontakt-titel">
<div class="wrap grid">
<div class="l sec-head"><h2 id="kontakt-titel">Womit können wir Sie unterstützen?</h2><p>Schreiben Sie uns kurz, was Sie vorhaben: einen Vortrag, einen Workshop oder die Frage, wo KI in Ihrer Organisation weiterhilft. Wir melden uns persönlich und kommen gern zu Ihnen.</p></div>
<form class="r contact-form" action="https://api.web3forms.com/submit" method="POST" data-key="{FORM_KEY}">
<input type="hidden" name="access_key" value="{FORM_KEY}">
<input type="hidden" name="subject" value="Neue Anfrage über die Website David &amp; Schlieker">
<input type="hidden" name="from_name" value="Website David &amp; Schlieker">
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
<div class="field"><label for="f-mail">E-Mail</label><input id="f-mail" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="f-org">Organisation <span>(optional)</span></label><input id="f-org" name="organisation" type="text" autocomplete="organization"></div>
<div class="field"><label for="f-topic">Worum geht es?</label><select id="f-topic" name="anliegen"><option>Vortrag oder Keynote</option><option>Workshop oder Weiterbildung</option><option>Beratung und Lösungen</option><option>Etwas anderes</option></select></div>
<div class="field wide"><label for="f-msg">Ihre Nachricht</label><textarea id="f-msg" name="message" rows="5" required></textarea></div>
<div class="field wide check"><input id="f-dsgvo" name="einwilligung" type="checkbox" value="ja" required><label for="f-dsgvo">Ich bin einverstanden, dass meine Angaben zur Bearbeitung der Anfrage verarbeitet werden. Mehr dazu in den <a href="datenschutz.html">Datenschutzhinweisen</a>.</label></div>
<div class="field wide submit"><button class="button button-light" type="submit">Nachricht senden</button><p class="form-status" role="status" aria-live="polite"></p></div>
</form>
</div>
</section>"""

FOOTER = """<footer class="site-footer"><div class="wrap footer-inner"><span>Bastian David und Mortimer Schlieker</span><nav aria-label="Rechtliches"><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a></nav></div></footer>"""


def page(name, title, desc, body, current=None, contact=True, extra_head=""):
    canon = BASE if name == "index.html" else BASE + name
    html = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="David &amp; Schlieker">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<link rel="preload" href="assets/fonts/ibm-plex-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/ibm-plex-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
{extra_head}{'<script src="assets/kontakt.js" defer></script>' if contact else ''}
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt</a>
<div class="draft">Website-Entwurf zur gemeinsamen Durchsicht</div>
{header(current, contact)}
<main id="inhalt">
{body}
{CONTACT if contact else ''}
</main>
{FOOTER}
</body>
</html>
"""
    (OUT / name).write_text(html.replace("\n\n\n", "\n\n"))


PILLARS = [
    ("vortraege", "presentation", "Vorträge und Keynotes",
     "Maßgeschneiderte Vorträge für Tagungen, Führungskreise und Belegschaften: was KI heute kann, was sie für Arbeit, Ausbildung und Weiterbildung bedeutet und wo ihre Grenzen liegen.",
     "Zu den Vorträgen"),
    ("workshops", "users-round", "Workshops und Weiterbildung",
     "Wir konzipieren und leiten Workshops für Teams, Führungskräfte und Gremien und moderieren Ihre Veranstaltungen. Geübt wird an Aufgaben aus Ihrem Arbeitsalltag.",
     "Zu den Workshops"),
    ("beratung", "compass", "Beratung und Lösungen",
     "Keine Beratung von der Stange: Gemeinsam machen wir eine Bestandsaufnahme und klären, was in Ihrer Organisation relevant, umsetzbar und sinnvoll ist, bis zur Einführung im Arbeitsalltag.",
     "Zur Beratung"),
]


def pillar_cards(prefix):
    return "\n".join(
        f'<a class="pillar third" href="{prefix}#{pid}"><span class="icon-badge">{icon(ic)}</span><h3>{t}</h3><p>{d}</p><span class="more">{m}</span></a>'
        for pid, ic, t, d, m in PILLARS)


# ---------------------------------------------------------------- Startseite
QA = [
    ("Wo kann uns KI in <em>unseren</em> Prozessen wirklich Arbeit abnehmen?",
     "Das klären wir an Ihren Abläufen, nicht am Werkzeug. Gemeinsam schauen wir, welche Aufgaben viel Zeit binden und wo KI verlässlich hilft, etwa bei Entwürfen, Dokumentation, Zusammenfassungen oder Recherchen. Wir sagen auch offen, wo sie nicht hilft."),
    ("Welches Werkzeug passt zu uns, und was passiert dabei mit unseren Daten?",
     "Wir vergleichen Anwendungen und Modelle nach Ihren Anforderungen, von Copilot oder ChatGPT bis zu offenen Modellen, die auf eigenen Servern laufen. Datenschutz und Vertraulichkeit gehören von Anfang an dazu. Wir verkaufen keine Lizenzen und empfehlen, was zu Ihnen passt."),
    ("Wie nehmen wir alle mit und stärken das Menschliche?",
     "Indem alle beteiligt werden, bevor entschieden ist, und Sorgen um Qualität oder den eigenen Arbeitsplatz ernst genommen werden. KI soll Menschen entlasten und Raum schaffen für das, was sie auszeichnet: Erfahrung, Urteilsvermögen und der Umgang miteinander. Wer versteht, wie KI funktioniert und wo sie irrt, kann selbst beurteilen, wann sie hilft."),
    ("Wo fangen wir an, ohne gleich viel Geld auszugeben?",
     "Mit einem überschaubaren ersten Schritt: einem Vortrag, einem Workshop oder einer Bestandsaufnahme. Danach wissen Sie, wo sich weitere Schritte lohnen. Ob Fördermittel infrage kommen, prüfen wir gemeinsam mit Ihnen."),
    ("Was bedeutet KI für Ausbildung, Weiterbildung und die Arbeitsplätze bei uns?",
     "Mortimer forscht am Bundesinstitut für Berufsbildung genau zu dieser Frage. Wir zeigen, was über veränderte Tätigkeiten und Berufe bekannt ist, und überlegen mit Ihnen, wie Ausbildung und Weiterbildung darauf reagieren können. Unser Ziel ist, Arbeitsplätze zu erhalten und aufzuwerten."),
    ("Woran erkennen wir, ob die Ergebnisse stimmen?",
     "Wir legen vorher fest, woran sich Erfolg messen lässt, und werten Pilotphasen nachvollziehbar aus. In unseren Workshops üben wir, KI-Ergebnisse gegen Quellen und eigenes Fachwissen zu prüfen."),
]
faq = "\n".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in QA)

PRINCIPLES = [
    ("ear", "Erst zuhören", "Wir verschaffen uns gemeinsam mit Ihnen ein Bild: Aufgaben, Abläufe, Sorgen und Ideen. Erst danach sprechen wir über Werkzeuge, und nur über solche, die bei Ihnen umsetzbar sind."),
    ("sprout", "Produktiver und kompetenter zugleich", "Gute Lösungen nehmen Arbeit ab und machen die Menschen, die damit arbeiten, sicherer und fähiger. So werden Arbeitsplätze aufgewertet, statt ersetzt zu werden."),
    ("handshake", "Das Miteinander im Blick", "KI verändert, wer was macht und wie Teams zusammenarbeiten. Wir achten darauf, dass Arbeit dabei nicht nur schneller wird, sondern das Miteinander besser."),
    ("search-check", "Grundlagen kritisch vermitteln", "Wir versprechen keine schnellen Prozentzahlen. Wir zeigen, wie KI funktioniert, wo sie irrt und wann sie sich lohnt. So entsteht Urteilsvermögen, das bleibt."),
]
principles = "\n".join(f'<article>{icon(ic, "icon icon-line")}<h3>{t}</h3><p>{d}</p></article>' for ic, t, d in PRINCIPLES)

QUOTES = [
    ("Tolles Dozententeam mit breitem praxisnahen Wissen. Ich kann mir nicht vorstellen, dass teure externe Angebote bedeutend passender sind.", "Workshop am BIBB, 2025"),
    ("Vorbildlicher Einsatz moderner Didaktik und super Teamplay zwischen beiden Dozierenden", "Workshop am BIBB, 2025"),
    ("Beide Dozenten sind Fische im Wasser in den Themen […] Wichtig war aber auch die Mischung der beiden Dozenten und deren Hintergrund.", "Workshop am BIBB, 2026"),
]
quotes = "\n".join(f'<blockquote class="third"><p>„{q}“</p><footer>{f}</footer></blockquote>' for q, f in QUOTES)

LD = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"ProfessionalService","name":"David & Schlieker","url":"https://davidundschlieker.de/","description":"Vorträge, Workshops und Beratung zu künstlicher Intelligenz in der Arbeitswelt.","areaServed":["Münsterland","Deutschland"],"founder":[{"@type":"Person","name":"Dr. Bastian David"},{"@type":"Person","name":"Dr. Mortimer Schlieker"}],"knowsAbout":["Künstliche Intelligenz","Generative KI","Weiterbildung","Kompetenzentwicklung","KI-Einführung in Organisationen"]}
</script>
"""

page("index.html", "David &amp; Schlieker · KI in der Arbeitswelt, mit den Menschen",
     "Vorträge, Workshops und Beratung zu KI in der Arbeitswelt. Dr. Bastian David und Dr. Mortimer Schlieker aus dem Münsterland begleiten Unternehmen und Organisationen: erst zuhören, dann Lösungen, die Arbeit erleichtern und Menschen kompetenter machen.",
     f"""<section class="hero wrap">
<p class="hero-lead">Künstliche Intelligenz stellt uns als Gesellschaft vor eine große Aufgabe. Damit die KI-Transformation für alle gut gelingt, braucht es mehr als Technik.</p>
<h1>KI gelingt<br>mit Menschen.</h1>
<div class="hero-body">
<p class="intro">Wir begleiten Unternehmen und Organisationen dabei, KI sinnvoll in die Arbeit zu bringen. Zuerst hören wir zu: Was bewegt Ihre Organisation, was bewegt die Menschen, die dort arbeiten? Dann entwickeln wir gemeinsam Lösungen, die spürbar Arbeit abnehmen, die Menschen kompetenter machen und Arbeitsplätze erhalten und aufwerten.</p>
<p class="hero-note">Aus dem Münsterland. Für Unternehmen jeder Größe, Kommunen und Verwaltungen, Verbände und Interessenvertretungen.</p>
</div>
</section>

<section class="band band-green" id="angebot" aria-labelledby="angebot-titel">
<div class="wrap grid">
<h2 class="l" id="angebot-titel">Was wir anbieten</h2>
<p class="r sec-lead">Drei Formate, die sich gut kombinieren lassen: vom Vortrag zum Einstieg über Workshops bis zur Begleitung bei der Einführung.</p>
{pillar_cards("angebot.html")}
</div>
</section>

<section class="band band-sage" id="fragen" aria-labelledby="fragen-titel">
<div class="wrap grid">
<div class="l sec-head"><h2 id="fragen-titel">Die Fragen, mit denen wir anfangen</h2><p>Ob Handwerksbetrieb oder Großunternehmen, Kommunalverwaltung, Verband oder Betriebsrat: Am Anfang stehen oft ähnliche Fragen. Hier lesen Sie, wie wir sie angehen.</p></div>
<div class="r faq">
{faq}
</div>
</div>
</section>

<section class="band" id="ansatz" aria-labelledby="ansatz-titel">
<div class="wrap grid">
<div class="l sec-head"><h2 id="ansatz-titel">Unser Ansatz</h2><p>Vier Grundsätze, die für jeden Auftrag gelten.</p></div>
<div class="r principles">
{principles}
</div>
</div>
</section>

<section class="band band-rule" id="team" aria-labelledby="team-titel">
<div class="wrap grid">
<div class="l sec-head"><h2 id="team-titel">Wer wir sind</h2><p>Zwei Perspektiven, ein Ansatz.</p></div>
<div class="r team">
<div class="people">
<a class="person" href="ueber-uns.html#bastian-david"><img src="assets/bastian-david.jpg" alt="" width="720" height="900" loading="lazy"><span><strong>Dr. Bastian David</strong>KI-Technologie und Data Science</span></a>
<a class="person" href="ueber-uns.html#mortimer-schlieker"><img src="assets/mortimer-schlieker.jpg" alt="" width="600" height="750" loading="lazy"><span><strong>Dr. Mortimer Schlieker</strong>Lernen, Arbeit und Organisation</span></a>
</div>
<p>Bastian arbeitet in leitender Funktion bei DeepL und hat zuvor zu KI in der medizinischen Bildgebung geforscht. Mortimer forscht am Bundesinstitut für Berufsbildung dazu, wie Beschäftigte im Betrieb lernen und wie KI den Zugang zu Weiterbildung verändert.</p>
<p>Wir kommen beide aus dem Münsterland und bringen unsere Erfahrung gern in der Region ein. Vorträge, Workshops und Beratung bieten wir bundesweit an.</p>
<a class="text-link" href="ueber-uns.html">Mehr über uns</a>
</div>
</div>
</section>

<section class="band band-sage" id="erfahrung" aria-labelledby="erfahrung-titel">
<div class="wrap grid">
<div class="l sec-head"><h2 id="erfahrung-titel">Erfahrung</h2><p>Mehrjährige Praxis auf der Bühne, im Seminarraum und in der Forschung.</p></div>
<div class="r experience">
<p>Unsere Workshops haben wir für ganz unterschiedliche Gruppen entwickelt: für Beschäftigte in Verwaltung und Wissenschaft, Studierende, Fachkräfte aus Produkt und Vertrieb und für Betriebsräte.</p>
<h3>Stationen</h3>
<ul class="stations"><li>Bundesinstitut für Berufsbildung (BIBB)</li><li>Bergische Universität Wuppertal</li><li>DeepL</li><li>Betriebsräte im Projekt transform.by, Nürnberg</li></ul>
<h3>Vorträge und Auftritte (Auswahl)</h3>
<ul class="talks">
<li><strong>Deutscher Bundestag</strong><span>Sachverständiger im Fachgespräch des Bildungsausschusses zu KI und Berufsorientierung, 2026</span></li>
<li><strong>BIBB-Bildungskonferenz „Zukunft gestalten! KI in der beruflichen Bildung“</strong><span>Leitung der Podiumsdiskussion, 2026</span></li>
<li><strong>Cedefop-Netzwerk</strong><span>KI im deutschen Berufsbildungssystem, 2026</span></li>
<li><strong>GIZ, TVET Digi Talks</strong><span>Generative KI in der internationalen Berufsbildung, 2025</span></li>
</ul>
</div>
<h3 class="quotes-title">Was Teilnehmende sagen</h3>
{quotes}
</div>
</section>""", current="index.html", extra_head=LD)

# ---------------------------------------------------------------- Angebot
PHOTOS = {
    "vortraege": ("Vortrag auf einer Tagung", "Diskussion auf dem Podium"),
    "workshops": ("Übungsphase im Workshop", "Austausch in der Gruppe"),
    "beratung": ("Bestandsaufnahme im Gespräch", "Ergebnisse gemeinsam sortieren"),
}
PILLAR_ICON = {"vortraege": "presentation", "workshops": "users-round", "beratung": "compass"}


def pillar_section(pid, title, lead, articles, tone):
    arts = "\n".join(f'<article><h3>{t}</h3>{b}</article>' for t, b in articles)
    photos = "".join(photo(f"{pid}-{i}", c) for i, c in enumerate(PHOTOS[pid], 1))
    arts = f'<div class="photos">{photos}</div>\n' + arts
    return f"""<section class="band {tone}" id="{pid}" aria-labelledby="{pid}-titel">
<div class="wrap grid">
<div class="l sec-head sticky"><span class="icon-badge icon-badge-soft">{icon(PILLAR_ICON[pid])}</span><h2 id="{pid}-titel">{title}</h2><p>{lead}</p></div>
<div class="r offers">
{arts}
</div>
</div>
</section>"""

S_VORTRAG = pillar_section("vortraege", "Vorträge und Keynotes", "Orientierung geben: für Tagungen, Führungskreise und Belegschaften.", [
    ("Vorträge und Impulse", """<p>Ein Vortrag kann der Auftakt sein: für eine Tagung, eine Führungsklausur, einen Unternehmens- oder Verbandstag, eine Betriebs- oder Personalversammlung. Wir bereiten jeden Vortrag für Ihr Publikum neu auf.</p>
<ul><li>Was generative KI kann, wie sie funktioniert und wo sie irrt</li><li>Was KI für Arbeit, Berufe, Ausbildung und Weiterbildung bedeutet, mit aktuellen Befunden aus der Forschung</li><li>Wie Organisationen die Einführung so gestalten, dass die Beschäftigten mitgehen</li></ul>
<p class="note">Als Keynote, Impulsvortrag oder Gespräch auf dem Podium, einzeln oder als Duo.</p>"""),
    ("Moderation und Veranstaltungsbegleitung", """<p>Wir konzipieren und moderieren Formate für Ihre Veranstaltungen: Workshops auf Tagungen, Podiumsdiskussionen oder Strategietage. Auf Wunsch fassen wir die Ergebnisse anschließend für Sie zusammen.</p>"""),
], "")

S_WORKSHOP = pillar_section("workshops", "Workshops und Weiterbildung", "Kompetenzen aufbauen: an Aufgaben aus Ihrem Arbeitsalltag.", [
    ("KI im Arbeitsalltag", """<p>Ein verständlicher Einstieg in generative KI: wie sie funktioniert, wofür sie sich eignet und wo ihre Grenzen liegen. Wir vermitteln die Grundlagen kritisch, damit Ihr Team selbst beurteilen kann, wann KI hilft.</p>
<ul><li>Gängige Anwendungen im Vergleich, mit ihren Stärken und Nutzungsbedingungen</li><li>Gute Arbeitsanweisungen formulieren und Ergebnisse prüfen</li><li>Sicherer Umgang mit vertraulichen und personenbezogenen Daten</li><li>Übungen an Aufgaben aus Ihrem Arbeitsalltag</li></ul>
<p class="note">Inhouse, als Tagesworkshop oder auf zwei halbe Tage verteilt. Auf Wunsch zugeschnitten auf Führungskräfte oder auf Betriebs- und Personalräte, etwa mit Blick auf Mitbestimmung.</p>"""),
    ("Workshops nach Maß", """<p>Viele Fragen hängen stark von der eigenen Organisation ab. Deshalb entwickeln wir Workshops auch zu Ihren eigenen Themen, zum Beispiel für Ausbildung und Personalentwicklung, für Verwaltung und Dokumentation oder für den Kundenkontakt.</p>
<p>Ein Beispiel ist unser Vertiefungsworkshop <em>KI in der Arbeit mit Daten</em> für Teams, die mit Tabellen, Dokumenten oder Textdaten arbeiten: Auswertungen mit KI vorbereiten, nachvollziehen und Fehler erkennen.</p>
<p class="note">Voraussetzungen und Übungen stimmen wir vorab mit Ihnen ab.</p>"""),
], "band-sage")

S_BERATUNG = pillar_section("beratung", "Beratung und Lösungen", "Den passenden Weg finden: von der Bestandsaufnahme bis zur Einführung.", [
    ("Bestandsaufnahme und Strategie", """<p>Keine Beratung von der Stange. Bevor Lizenzen gekauft oder Systeme eingeführt werden, verschaffen wir uns gemeinsam mit Ihnen ein Bild von Ihren Abläufen und klären, was in Ihrer Organisation relevant, umsetzbar und sinnvoll ist:</p>
<ul><li>für welche Aufgaben sich KI eignet und für welche nicht,</li><li>welche Anwendung und welches Modell passen, von Copilot oder ChatGPT bis zu offenen Modellen auf eigenen Servern,</li><li>welche organisatorischen Voraussetzungen nötig sind, von Datenschutz und Kosten bis zu Zuständigkeiten,</li><li>wie Beschäftigte von Anfang an beteiligt werden.</li></ul>
<p>Am Ende steht eine dokumentierte Empfehlung mit konkreten nächsten Schritten. Wir verkaufen keine Lizenzen und erhalten keine Provisionen.</p>"""),
    ("Lösungen entwickeln und einführen", """<p>Wir erproben eine Anwendung in einem abgegrenzten Pilot und legen vorher fest, woran sich Erfolg messen lässt. Die Erfahrungen der Beschäftigten gehören dazu.</p>
<p>Danach passen wir die Lösung an Ihre Anforderungen an, binden sie in bestehende Abläufe ein und schulen das Team, das mit ihr arbeitet.</p>"""),
], "")

page("angebot.html", "Angebot · David &amp; Schlieker",
     "Vorträge und Keynotes, Workshops und Weiterbildung, Beratung und Lösungen zu KI in der Arbeitswelt. Maßgeschneidert für Unternehmen und Organisationen, aus dem Münsterland.",
     f"""<section class="hero hero-page wrap">
<h1>Vorträge, Workshops<br>und Beratung.</h1>
<div class="hero-body"><p class="intro">Für Unternehmen jeder Größe, Kommunen und Verwaltungen, Verbände und Interessenvertretungen, im Münsterland und bundesweit. Inhalte und Umfang stimmen wir auf Ihr Publikum, Ihre Aufgaben und die Vorkenntnisse im Team ab.</p></div>
</section>

<section class="band band-green band-tight" aria-label="Unsere drei Bereiche">
<div class="wrap grid">
{pillar_cards("")}
</div>
</section>

{S_VORTRAG}

{S_WORKSHOP}

{S_BERATUNG}

<section class="band band-rule" id="ablauf" aria-labelledby="ablauf-titel">
<div class="wrap grid">
<div class="l sec-head"><h2 id="ablauf-titel">So arbeiten wir</h2><p>Vier Schritte, egal ob Vortrag, Workshop oder Beratung.</p></div>
<ol class="r steps">
<li><h3>Zuhören</h3><p>Was bewegt Ihre Organisation und die Menschen dort? Was gibt es schon?</p></li>
<li><h3>Vorschlag</h3><p>Inhalte, Umfang, Termine und Kosten, schriftlich und überschaubar.</p></li>
<li><h3>Durchführung</h3><p>Vor Ort bei Ihnen, auf Ihrer Veranstaltung oder online.</p></li>
<li><h3>Auswertung</h3><p>Wir holen Rückmeldungen ein und besprechen mit Ihnen, was daraus folgt.</p></li>
</ol>
</div>
</section>

<section class="band band-sage" id="foerderung" aria-labelledby="foerderung-titel">
<div class="wrap grid">
<div class="l sec-head"><h2 id="foerderung-titel">Fördermöglichkeiten</h2><p>Für Beratung und Weiterbildung gibt es öffentliche Förderprogramme. Welche für Ihr Vorhaben infrage kommen, prüfen wir gemeinsam mit Ihnen im Vorgespräch.</p></div>
<div class="r funding">
<ul>
<li><a href="https://www.bafa.de/DE/Wirtschaft/Beratung_Finanzierung/Unternehmensberatung/unternehmensberatung_node.html">Förderung von Unternehmensberatungen für KMU</a><span>Bundesprogramm des BAFA, Zuschuss zu Beratungskosten, verlängert bis Ende 2028</span></li>
<li><a href="https://www.nrwbank.de/impuls-ki">NRW.BANK.Impuls KI</a><span>Zuschuss für KI-Beratung und Tests in kleinen und mittleren Unternehmen in NRW; die Antragstellung ist derzeit wegen hoher Nachfrage pausiert</span></li>
<li><a href="https://www.foerderdatenbank.de/FDB/Content/DE/Foerderprogramm/Bund/BMAS/inqa-coaching-2.html">INQA-Coaching</a><span>Bundesprogramm für KMU, wenn Digitalisierung und KI die Arbeitsorganisation verändern</span></li>
<li><a href="https://www.mags.nrw/bildungsscheck">Bildungsscheck 2.0 NRW</a><span>Zuschuss zu beruflicher Weiterbildung, den Beschäftigte selbst beantragen</span></li>
<li><a href="https://www.foerderdatenbank.de/">Förderdatenbank des Bundes</a><span>Überblick über Programme von Bund, Ländern und EU</span></li>
</ul>
<p class="note">Manche Programme setzen voraus, dass Beratende dort registriert oder autorisiert sind. Was davon für uns gilt, sagen wir Ihnen offen. Stand: November 2026. Über eine Förderung entscheidet die jeweilige Förderstelle.</p>
</div>
</div>
</section>""", current="angebot.html")

# ---------------------------------------------------------------- Über uns
page("ueber-uns.html", "Über uns · David &amp; Schlieker",
     "Dr. Bastian David (KI-Technologie, DeepL) und Dr. Mortimer Schlieker (Forschung zu Weiterbildung und KI, BIBB): Vorträge, Workshops und Beratung zu KI in der Arbeitswelt.",
     """<section class="hero hero-page wrap">
<h1>Zwei Perspektiven.<br>Ein Ansatz.</h1>
<div class="hero-body"><p class="intro">Bastian kommt aus der KI-Entwicklung, Mortimer aus der Forschung zu Lernen und Weiterbildung im Betrieb. Wir sind beide im Münsterland zu Hause und bundesweit unterwegs. Uns verbindet eine Frage: Wie bleibt Arbeit gute Arbeit, wenn KI dazukommt?</p></div>
</section>

<section class="band band-rule" id="bastian-david" aria-labelledby="bastian-titel">
<div class="wrap grid profile">
<img class="l portrait" src="assets/bastian-david.jpg" alt="Dr. Bastian David" width="720" height="900" loading="lazy">
<div class="r">
<h2 id="bastian-titel">Dr. Bastian David</h2>
<p class="role">KI-Technologie und Data Science</p>
<p>Bastian ist promovierter Computational Neuroscientist. Er hat über 30 Fachartikel zu KI und Neurowissenschaften veröffentlicht, an der Universität Bonn Lehrveranstaltungen zu KI geleitet und Ärztinnen, Ärzte und andere Heilberufe im Umgang mit KI-gestützter Software für die medizinische Bildgebung geschult.</p>
<p>Heute arbeitet er in leitender Funktion bei DeepL. Dort hat er unter anderem das technische Onboarding für Fachkräfte aus Produktmanagement, Marketing und Vertrieb geleitet.</p>
<p>Bei uns verantwortet Bastian die technische Seite: Was kann eine Anwendung wirklich? Welche Daten und Systeme braucht sie? Und wie lässt sich prüfen, ob die Ergebnisse stimmen?</p>
<a class="text-link" href="https://www.bastiandavid.com/">Persönliche Website von Bastian David</a>
</div>
</div>
</section>

<section class="band band-sage" id="mortimer-schlieker" aria-labelledby="mortimer-titel">
<div class="wrap grid profile">
<img class="l portrait" src="assets/mortimer-schlieker.jpg" alt="Dr. Mortimer Schlieker" width="600" height="750" loading="lazy">
<div class="r">
<h2 id="mortimer-titel">Dr. Mortimer Schlieker</h2>
<p class="role">Lernen, Arbeit und Organisation</p>
<p>Mortimer ist promovierter Soziologe und forscht am Bundesinstitut für Berufsbildung (BIBB) zu betrieblicher Weiterbildung: Wer lernt im Betrieb, wer bleibt außen vor, und was verändert KI daran? Er leitet dort ein Forschungsprojekt zu Weiterbildungsbarrieren und arbeitet in den Gremien mit, die die KI-Transformation des Instituts steuern.</p>
<p>Im Oktober 2026 war er als Sachverständiger zu KI und Berufsorientierung bei einem öffentlichen Fachgespräch des Bundestagsausschusses für Bildung, Familie, Senioren, Frauen und Jugend geladen. Er hat den BIBB-Sammelband „KI in der beruflichen Bildung – wie können wir die Zukunft gestalten?“ mit herausgegeben und auf der BIBB-Bildungskonferenz zu KI 2026 die Podiumsdiskussion geleitet. An der Bergischen Universität Wuppertal lehrt er im Rahmen eines Lehrauftrags und hat dort KI-Workshops geleitet.</p>
<p>Bei uns verbindet Mortimer die Technik mit dem Arbeitsalltag: Was brauchen Beschäftigte, um KI sinnvoll zu nutzen? Wie lassen sich neue Arbeitsweisen vermitteln und in Organisationen verankern, ohne dass jemand zurückbleibt?</p>
<a class="text-link" href="https://mortimer-schlieker.de/">Forschung und persönliche Website von Mortimer Schlieker</a>
</div>
</div>
</section>""", current="ueber-uns.html")

# ---------------------------------------------------------------- Rechtliches (Entwurf)
page("impressum.html", "Impressum · David &amp; Schlieker",
     "Impressum der Website von David &amp; Schlieker.",
     f"""<section class="wrap legal">
<h1>Impressum</h1>
<p class="legal-note">Diese Website ist ein Entwurf zur internen Abstimmung. Die Anbieterangaben sind noch nicht vollständig. Diese Seite ist kein fertiges Impressum.</p>
<h2>Vor Veröffentlichung zu ergänzen</h2>
<ul><li>Namen beider Anbieter und gegebenenfalls Rechtsform (z. B. GbR)</li><li>Ladungsfähige Anschrift</li><li>E-Mail-Adresse und eine weitere schnelle Kontaktmöglichkeit, etwa Telefon</li><li>Umsatzsteuerangaben, soweit einschlägig</li></ul>
<h2>Kontakt zum Entwurf</h2>
<p>Dr. Mortimer Schlieker<br><a href="mailto:{MAIL}">{MAIL}</a></p>
</section>""", contact=False)

page("datenschutz.html", "Datenschutz · David &amp; Schlieker",
     "Datenschutzhinweise der Website von David &amp; Schlieker.",
     """<section class="wrap legal">
<h1>Datenschutz</h1>
<p class="legal-note">Die Datenschutzhinweise müssen vor der öffentlichen Veröffentlichung auf den tatsächlichen Anbieter und Betrieb abgestimmt werden. Diese Seite dokumentiert den technischen Entwurfsstand und ist keine vollständige Datenschutzerklärung.</p>
<h2>Technischer Stand</h2>
<p>Der Entwurf verwendet keine Analysewerkzeuge, keine eingebetteten Drittanbieterinhalte und keine durch die Website gesetzten Cookies. Die Schriftarten (IBM Plex, SIL Open Font License) werden von dieser Website selbst ausgeliefert, nicht von Drittanbietern.</p>
<h2>Hosting</h2>
<p>Die Website wird über GitHub Pages bereitgestellt. Die dort stattfindende Verarbeitung von Verbindungsdaten und mögliche Drittlandübermittlungen sind in den endgültigen Hinweisen zu berücksichtigen.</p>
<h2>Kontaktformular</h2>
<p>Angaben aus dem Kontaktformular (Name, E-Mail-Adresse, Organisation, Anliegen und Nachricht) werden über den Formulardienst Web3Forms an unser E-Mail-Postfach weitergeleitet und nur zur Bearbeitung der Anfrage verwendet. Angaben zum Anbieter des Formulardienstes, zu Rechtsgrundlagen, möglichen Drittlandübermittlungen und Aufbewahrungsfristen sind vor der Veröffentlichung zu ergänzen.</p>
<h2>Noch zu vervollständigen</h2>
<p>Verantwortliche Stelle und Kontakt, Zwecke und Rechtsgrundlagen der Verarbeitung, Hosting und mögliche Drittlandübermittlungen, Löschfristen, Betroffenenrechte sowie das Beschwerderecht bei der zuständigen Aufsichtsbehörde.</p>
</section>""", contact=False)

print("geschrieben:", sorted(p.name for p in OUT.glob("*.html")))
