"""Télécharge les logos des chaînes de dist/livebox-tv-card.js vers dist/logos/ (PNG redimensionnés à 256 px max, ou SVG).

Usage : python tools/fetch_logos.py [dossier_du_depot] [--force]   (nécessite Pillow : pip install pillow)
Sources : tools/commons_logos.json (Wikimedia Commons), tools/picons_logos.json (picons) et les vignettes OWN ci-dessous.
Par défaut, seuls les logos absents de dist/logos/ sont téléchargés ; --force les retélécharge tous.
"""
import html, io, json, re, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

args = [a for a in sys.argv[1:] if not a.startswith("--")]
force = "--force" in sys.argv
repo = Path(args[0] if args else ".")
card = repo / "dist" / "livebox-tv-card.js"
if not card.is_file():
    sys.exit(f"Fichier introuvable : {card} (indiquez le dossier du dépôt)")
src = card.read_text(encoding="utf-8")

# Tolérant à la mise en forme (espaces, guillemets simples ou doubles, virgule finale, commentaires).
m = re.search(r"\bconst\s+CHANNEL_LOGOS\s*=\s*\{([\s\S]*?)^\s*\}\s*;?", src, flags=re.M)
if not m:
    sys.exit("Table CHANNEL_LOGOS introuvable dans livebox-tv-card.js")

STR = r"""("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')"""
ENTRY = re.compile(rf"""^\s*({STR[1:-1]}|[\w$]+)\s*:\s*{STR}\s*,?\s*(?://.*)?$""")

def unquote(s):
    if s[0] in "\"'":
        s = s[1:-1]
    return re.sub(r"\\(.)", r"\1", s)

table = {}
for line in m.group(1).splitlines():
    if not line.strip() or line.strip().startswith("//"):
        continue
    e = ENTRY.match(line)
    if not e:
        sys.exit(f"Ligne non comprise dans CHANNEL_LOGOS : {line.strip()}")
    table[unquote(e.group(1))] = unquote(e.group(2))
if not table:
    sys.exit("Table CHANNEL_LOGOS vide")

def resolve(name, path):
    """Suit un alias « =AUTRE NOM » vers l'entrée visée."""
    if path.startswith("="):
        target = path[1:]
        if target not in table or table[target].startswith("="):
            raise SystemExit(f"Alias invalide pour {name} : {path}")
        return target, table[target]
    return name, path

m = re.search(r"\bconst\s+SVG_LOGOS\s*=\s*new Set\(\[([\s\S]*?)\]\)", src)
if not m:
    sys.exit("Constante SVG_LOGOS introuvable dans livebox-tv-card.js")
SVG_LOGOS = set(re.findall(r'"([^"]+)"', m.group(1)))

def local_name(name, path):
    """Doit rester identique à _builtinLogos() dans la carte."""
    name, path = resolve(name, path)
    return path + (".svg" if path in SVG_LOGOS else ".png")

def light_on_dark(im):
    """Logo clair sur fond sombre uni -> logo blanc sur fond transparent, recadré."""
    g = im.convert("L")
    # zone du logo : pixels nettement clairs (le fond peut être un dégradé), avec une petite marge
    box = g.point(lambda v: 255 if v > 110 else 0).getbbox()
    if box:
        m = 6
        box = (max(0, box[0] - m), max(0, box[1] - m), min(g.width, box[2] + m), min(g.height, box[3] + m))
        im, g = im.crop(box), g.crop(box)
    hist, acc, bg = g.histogram(), 0, 0
    for bg, n in enumerate(hist):  # niveau du fond : 10e centile de luminosité
        acc += n
        if acc >= (g.width * g.height) // 2:  # médiane : la majorité de la zone est du fond
            break
    alpha = g.point(lambda v: 0 if v <= bg + 12 else min(255, int((v - bg) * 255 / max(1, 255 - bg))))
    out_im = Image.new("RGBA", im.size, (255, 255, 255, 0))
    out_im.putalpha(alpha)
    return out_im.crop(alpha.getbbox())

def trim_background(im):
    """Retire un fond uni (blanc ou de couleur) opaque autour d'un logo JPEG et recadre."""
    rgb = im.convert("RGB")
    w, h = rgb.size
    corners = [rgb.getpixel(p) for p in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]]
    ref = max(set(corners), key=corners.count)
    def close(c):
        return sum(abs(a - b) for a, b in zip(c, ref)) < 40
    if sum(close(c) for c in corners) < 3:
        return im.convert("RGBA")
    px = rgb.load()
    alpha = Image.new("L", (w, h), 255)
    ap = alpha.load()
    for y in range(h):
        for x in range(w):
            if close(px[x, y]):
                ap[x, y] = 0
    res = rgb.convert("RGBA")
    res.putalpha(alpha)
    bbox = alpha.getbbox()
    return res.crop(bbox) if bbox else res

def download(url, tries=4):
    req = urllib.request.Request(url, headers={"User-Agent": "livebox-tv-card-logo-fetch/1.0"})
    for i in range(tries):
        try:
            return urllib.request.urlopen(req, timeout=30).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or i == tries - 1:
                raise
            time.sleep(int(e.headers.get("Retry-After") or 0) or 3 * (i + 1))

# Logos fournis à la verticale par la source : rotation en degrés (sens antihoraire, comme Pillow).
ROTATE = {
    "arte-fr.png": -90,
}

# Chaînes sans logo sous licence libre : vignette neutre avec le nom, faite pour la carte (licence MIT).
OWN = {
    "ligue-1plus-fr.svg": ("LIGUE", "1+"),
    **{f"ligue-1plus-{n}-fr.svg": ("LIGUE", f"1+ {n}") for n in range(2, 10)},
    "pitchoun-tv-fr.svg": ("PITCHOUN", "TV"),
    "aplus-kids.svg": ("A+", "KIDS"),
    "b-one.svg": ("B-ONE",),
    "etv.svg": ("ETV",),
    "imearth.svg": ("IMEARTH",),
    "io-tv.svg": ("IO TV",),
    "kanal-austral.svg": ("KANAL", "AUSTRAL"),
    "kourou-tv.svg": ("KOUROU", "TV"),
    "l-esprit-sorcier.svg": ("L'ESPRIT", "SORCIER"),
    "maisons-travaux-tv.svg": ("MAISONS &", "TRAVAUX"),
    "marmiton-tv.svg": ("MARMITON",),
    "melody-d-afrique.svg": ("MELODY", "D'AFRIQUE"),
    "men-s-up-tv.svg": ("MEN'S UP", "TV"),
    "sqool-tv.svg": ("SQOOL", "TV"),
    "sunu-yeuf.svg": ("SUNU", "YEUF"),
    "tech-co.svg": ("TECH", "& CO"),
    "top-sante-tv.svg": ("TOP", "SANTÉ"),
}

def own_logo(*words):
    """Une ligne par mot, centrée, à la plus grande taille qui tient dans 200 x 150."""
    texts, sizes = "", [min(72, int(190 / (0.72 * len(w)))) for w in words]
    y = (150 - sum(sizes) * 1.05) / 2
    for word, size in zip(words, sizes):
        y += size * 1.05
        fit = ' textLength="190" lengthAdjust="spacingAndGlyphs"' if size < 72 else ""
        texts += f'<text x="100" y="{y - size * 0.17:.0f}" font-size="{size}"{fit}>{html.escape(word, quote=False)}</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 150" width="200" height="150" fill="#fff" '
            'font-family="Arial, Helvetica, sans-serif" font-weight="700" text-anchor="middle">'
            f'<title>{html.escape(" ".join(words), quote=False)}</title>{texts}</svg>\n')

# Versions sous licence libre, prioritaires sur l'URL de la carte : fichier -> titre, URL, licence et auteur sur Commons.
COMMONS = json.loads((Path(__file__).parent / "commons_logos.json").read_text(encoding="utf-8"))

# Logos repris du dépôt picons (GPL-3.0), à une version figée : fichier -> nom du fichier d'origine.
PICONS = json.loads((Path(__file__).parent / "picons_logos.json").read_text(encoding="utf-8"))
PICONS_URL = f"https://cdn.jsdelivr.net/gh/picons/picons@{PICONS['commit']}/build-source/logos/"

def commons_logo(fn, im):
    """Prépare un logo de Commons : fond uni retiré des JPEG, marges transparentes recadrées."""
    if fn == "mieux.png":
        im = light_on_dark(im)  # logo blanc sur fond violet uni
    elif im.format == "JPEG":
        im = trim_background(im)
    im = im.convert("RGBA")
    return im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())

out = repo / "dist" / "logos"
out.mkdir(exist_ok=True)
done, total, fails, fetched, skipped = {}, 0, [], 0, 0
for name, path in table.items():
    if path.startswith("="):
        resolve(name, path)  # vérifie seulement l'alias
        continue
    fn = local_name(name, path)
    if fn in COMMONS:
        url = COMMONS[fn]["url"]
    elif fn in PICONS["files"]:
        url = PICONS_URL + PICONS["files"][fn]
    elif fn in OWN:
        url = "own:" + fn
    else:
        fails.append(f"{name}: aucune source pour {fn}")
        continue
    if fn in done:
        if done[fn] != url:
            fails.append(f"{name}: le fichier {fn} est déjà utilisé par une autre URL")
        continue
    done[fn] = url
    if (out / fn).is_file() and not force:
        skipped += 1
        total += (out / fn).stat().st_size
        continue
    try:
        if fn in OWN:
            (out / fn).write_text(own_logo(*OWN[fn]), encoding="utf-8", newline="\n")
            total += (out / fn).stat().st_size
            continue
        data = download(url)
        fetched += 1
        if fn.endswith(".svg"):
            if b"<svg" not in data[:2000]:
                raise ValueError("pas un SVG")
            (out / fn).write_bytes(data)
        else:
            im = Image.open(io.BytesIO(data))
            im.load()
            if fn in COMMONS:
                im = commons_logo(fn, im)
            elif im.mode not in ("RGBA", "LA", "P") or (im.mode == "P" and "transparency" not in im.info):
                im = trim_background(im)  # JPEG ou image sans transparence : fond uni retiré
            im = im.convert("RGBA")
            if fn in ROTATE:
                im = im.rotate(ROTATE[fn], expand=True)
            im.thumbnail((256, 256), Image.LANCZOS)
            im.save(out / fn, "PNG", optimize=True)
        total += (out / fn).stat().st_size
    except Exception as e:  # noqa: BLE001
        fails.append(f"{name}: {e}")

def source_of(url):
    if url in COMMONS_URLS:
        return "commons"
    if url.startswith("own:"):
        return "carte"
    return "picons"

def origin(fn):
    """Lien vers la source ; auteur et licence pour les logos de Commons (exigés par CC BY et CC BY-SA)."""
    if fn in OWN:
        return "—", "MIT"
    if source_of(done[fn]) == "picons":
        page = re.sub(r"https://cdn\.jsdelivr\.net/gh/picons/picons@(\w+)/",
                      r"https://github.com/picons/picons/blob/\1/", done[fn])
        return f"[lien]({page})", "[GPL-3.0](LICENSE-picons-GPL-3.0.txt)"
    if fn not in COMMONS:
        raise SystemExit(f"Source sans licence connue : {fn}")
    c = COMMONS[fn]
    page = "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(c["title"].replace(" ", "_"))
    lic = "Domaine public" if c["license"] == "Public domain" else c["license"]
    if c["license_url"]:
        lic = f"[{lic}]({c['license_url']})"
    if c["license"].startswith("CC BY"):
        lic += " — " + c["author"].replace("|", "/")
    return f"[lien]({page})", lic

COMMONS_URLS = {c["url"] for c in COMMONS.values()}
SOURCES = {
    "commons": ("[Wikimedia Commons](https://commons.wikimedia.org/)",
                "versions sous licence libre ou dans le domaine public ; licence et auteur indiqués dans le tableau. "
                "Images redimensionnées et recadrées, fond uni retiré pour certaines"),
    "picons": ("[picons/picons](https://github.com/picons/picons)",
               "dépôt sous licence [GPL-3.0](LICENSE-picons-GPL-3.0.txt), texte joint ; SVG repris tels quels, "
               "PNG redimensionnés"),
    "carte": ("Livebox TV Card",
              "vignettes neutres avec le nom de la chaîne, faites pour la carte faute de logo sous licence libre"),
}
channels_by_file = {}
for name, path in table.items():
    channels_by_file.setdefault(local_name(name, path), []).append(name)
lines = [
    "# Crédits des logos",
    "",
    "Les logos de ce dossier sont des **marques déposées appartenant à leurs détenteurs respectifs** "
    "(chaînes et groupes audiovisuels). Ils sont fournis uniquement pour identifier les chaînes, dans le cadre "
    "d'un usage personnel et non commercial. Ils ne sont **pas** couverts par la licence MIT du projet, "
    "sauf les vignettes faites pour la carte.",
    "",
    "Les images ont été redimensionnées (256 px max) et converties en PNG, sauf les SVG.",
    "Si vous êtes détenteur d'un de ces logos et souhaitez son retrait, ouvrez une issue sur le dépôt.",
    "",
    "## Sources",
    "",
]
for key, (link, note) in SOURCES.items():
    count = sum(1 for u in done.values() if source_of(u) == key)
    if count:
        lines.append(f"- {link} — {count} fichier{'s' if count > 1 else ''} : {note}.")
lines += ["", "## Fichiers", "", "| Fichier | Chaînes | Source | Origine | Licence et auteur |", "| --- | --- | --- | --- | --- |"]
for fn in sorted(done):
    chans = ", ".join(channels_by_file[fn][:3]) + (f" (+{len(channels_by_file[fn]) - 3})" if len(channels_by_file[fn]) > 3 else "")
    link, lic = origin(fn)
    lines.append(f"| `{fn}` | {chans.replace('|', '/')} | {source_of(done[fn])} | {link} | {lic} |")
(out / "CREDITS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

print(f"{len(table)} chaînes -> {len(done)} fichiers ({fetched} téléchargés, {skipped} déjà présents), "
      f"{total / 1024:.0f} Ko, échecs : {len(fails)}")
for f in fails:
    print("  ", f)
sys.exit(1 if fails else 0)
