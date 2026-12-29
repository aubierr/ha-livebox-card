// Contrôles de la carte, lancés à chaque push : node tools/check.mjs [tag]
// (traductions complètes, logos locaux présents, même version dans la carte, le CHANGELOG et le tag)
import { readFileSync, existsSync } from "node:fs";
import vm from "node:vm";

const src = readFileSync(new URL("../dist/livebox-tv-card.js", import.meta.url), "utf8");
const errors = [];

/** Évalue une constante objet déclarée au premier niveau de la carte. */
function constant(name) {
  const m = src.match(new RegExp(`^const ${name} = (\\{[\\s\\S]*?^\\});`, "m"));
  if (!m) throw new Error(`Constante ${name} introuvable`);
  return vm.runInNewContext(`(${m[1]})`);
}

const i18n = constant("I18N");
const ref = Object.keys(i18n.en);
for (const [lang, texts] of Object.entries(i18n)) {
  const missing = ref.filter((k) => !(k in texts));
  const extra = Object.keys(texts).filter((k) => !ref.includes(k));
  if (missing.length) errors.push(`${lang} : traductions manquantes : ${missing.join(", ")}`);
  if (extra.length) errors.push(`${lang} : clés inconnues : ${extra.join(", ")}`);
}

// Même nom de fichier que _builtinLogos() dans la carte
const slugify = (s) =>
  s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase()
    .replace(/\+/g, "plus").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
const logos = constant("CHANNEL_LOGOS");
for (const [name, path] of Object.entries(logos)) {
  if (path.startsWith("=")) {
    if (!logos[path.slice(1)]) errors.push(`${name} : alias vers « ${path.slice(1)} », absent`);
    continue;
  }
  const file = /^https?:/.test(path)
    ? `${slugify(name)}${/\.svg$/i.test(path) ? ".svg" : ".png"}`
    : `${path.replace(/^@/, "").split("/").pop()}.png`;
  if (!existsSync(new URL(`../dist/logos/${file}`, import.meta.url))) errors.push(`${name} : dist/logos/${file} absent`);
}

const version = src.match(/^const CARD_VERSION = "([^"]+)";/m)?.[1];
const changelog = readFileSync(new URL("../CHANGELOG.md", import.meta.url), "utf8").match(/^## (\S+)/m)?.[1];
const tag = process.argv[2];
if (!version || version !== changelog) errors.push(`Version ${version} dans la carte, ${changelog} en tête du CHANGELOG`);
if (tag && tag !== `v${version}`) errors.push(`Tag ${tag}, mais version ${version} dans la carte`);

if (errors.length) {
  console.error(errors.join("\n"));
  process.exit(1);
}
console.log(`OK : version ${version}, ${Object.keys(i18n).length} langues, ${ref.length} textes, ${Object.keys(logos).length} chaînes`);
