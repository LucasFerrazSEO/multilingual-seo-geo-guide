"""Validate the data and examples and write the tables of the guide.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Reads data/cases.json and data/url-structures.json, writes the CSV files and
the blocks between <!-- BEGIN:name --> and <!-- END:name --> in the READMEs.
Also checks that examples/sitemap.xml is reciprocal and that internal anchors
exist. Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = {"en": "README.md", "pt": "README.pt-BR.md", "es": "README.es.md"}
EVIDENCE = {
    "controlled": ("controlled test", "teste controlado", "prueba controlada"),
    "observational": ("observational", "observacional", "observacional"),
    "self-reported": ("self-reported", "relato da própria empresa", "relato de la propia empresa"),
    "survey": ("survey", "pesquisa de opinião", "encuesta"),
    "academic": ("academic, laboratory", "acadêmico, laboratório", "académico, laboratorio"),
}
OUTCOMES = {"positive", "negative", "neutral", "mixed"}
HEAD = {
    "cases": ("| Case | Date | Evidence | What happened | Limits |",
              "| Case | Data | Evidência | O que aconteceu | Limites |",
              "| Caso | Fecha | Evidencia | Qué pasó | Límites |"),
    "structures": ("| Site | Structure | Default home | US home | Brazil or Portuguese home | Default content hub | Hub in Portuguese | x-default on the home |",
                   "| Site | Estrutura | Home padrão | Home dos EUA | Home do Brasil ou em português | Área de conteúdo padrão | Área em português | x-default na home |",
                   "| Sitio | Estructura | Home por defecto | Home de EE. UU. | Home de Brasil o en portugués | Área de contenido por defecto | Área en portugués | x-default en la home |"),
    "unconfirmed": ("| Claim | What the source says |", "| Afirmação | O que a fonte diz |", "| Afirmación | Lo que dice la fuente |"),
}
STRUCT = {"subfolder": ("folder", "subpasta", "subcarpeta"), "subdomain": ("subdomain", "subdomínio", "subdominio"),
          "ccTLD": ("country domain", "domínio de país", "dominio de país"),
          "subdomain and ccTLD": ("subdomain and country domain", "subdomínio e domínio de país", "subdominio y dominio de país")}
YES = {"yes": ("yes", "sim", "sí"), "no": ("no", "não", "no")}


def fail(msg: str) -> None:
    sys.exit(f"error: {msg}")


def table(name: str, i: int, rows: list[list[str]]) -> str:
    head = HEAD[name][i]
    return "\n".join([head, "|" + "---|" * (head.count("|") - 1), *("| " + " | ".join(r) + " |" for r in rows)])


def to_csv(rows: list[list[str]]) -> str:
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def slug(text: str) -> str:
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


def main() -> None:
    data = json.loads((ROOT / "data/cases.json").read_text(encoding="utf-8"))
    urls = json.loads((ROOT / "data/url-structures.json").read_text(encoding="utf-8"))
    ids = [c["id"] for c in data["cases"]]
    if len(ids) != len(set(ids)):
        fail("duplicate case id")
    for c in data["cases"]:
        if c["evidence"] not in EVIDENCE or c["outcome"] not in OUTCOMES or c["group"] not in ("seo", "geo"):
            fail(f"{c['id']}: invalid evidence, outcome or group")
    for c in data["cases"] + data["unconfirmed"]:
        if not c["url"].startswith("https://"):
            fail(f"{c}: url must be https")
        for v in c.values():
            if isinstance(v, dict) and (set(v) != set(READMES) or any("|" in t or not t for t in v.values())):
                fail(f"{c['url']}: text must exist in en, pt and es, without pipe")

    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    groups = {u.find("s:loc", ns).text: {(a.get("hreflang"), a.get("href")) for a in u.findall("x:link", ns)}
              for u in ET.parse(ROOT / "examples/sitemap.xml").getroot()}
    for loc, alts in groups.items():
        if loc not in {h for _, h in alts} or any(groups.get(h) != alts for _, h in alts):
            fail(f"examples/sitemap.xml: {loc} is not reciprocal")
    json.loads((ROOT / "examples/article.jsonld").read_text(encoding="utf-8"))

    files = {
        "data/cases.csv": to_csv([["id", "group", "name", "date", "evidence", "outcome", "finding", "limits", "url"]]
                                 + [[c["id"], c["group"], c["name"], c["date"], c["evidence"], c["outcome"],
                                     c["finding"]["en"], c["limit"]["en"], c["url"]] for c in data["cases"]]),
        "data/url-structures.csv": to_csv([["site", "structure", "default_home", "us_home", "pt_home",
                                            "default_hub", "pt_hub", "home_x_default"]] + urls["sites"]),
    }
    for i, (lang, name) in enumerate(READMES.items()):
        text = (ROOT / name).read_text(encoding="utf-8")
        blocks = {f"cases-{g}": table("cases", i, [[f"[{c['name']}]({c['url']})", c["date"], EVIDENCE[c["evidence"]][i],
                                                    c["finding"][lang], c["limit"][lang]]
                                                   for c in data["cases"] if c["group"] == g]) for g in ("seo", "geo")}
        blocks["unconfirmed"] = table("unconfirmed", i, [[u["claim"][lang], f"{u['found'][lang]} ([link]({u['url']}))"]
                                                         for u in data["unconfirmed"]])
        blocks["structures"] = table("structures", i, [[s[0], STRUCT[s[1]][i], *(f"`{p}`" if p else "n/a" for p in s[2:7]),
                                                        YES[s[7]][i]] for s in urls["sites"]])
        for key, body in blocks.items():
            text, n = re.subn(rf"(<!-- BEGIN:{key} -->\n).*?(<!-- END:{key} -->)",
                              lambda m: m[1] + body + "\n" + m[2], text, flags=re.S)
            if n != 1:
                fail(f"{name}: block {key} found {n} times")
        plain = re.sub(r"```.*?```", "", text, flags=re.S)
        anchors = {slug(h) for h in re.findall(r"^#+ (.+)$", plain, flags=re.M)}
        for a in re.findall(r"\]\(#([^)]+)\)", plain):
            if a not in anchors:
                fail(f"{name}: broken anchor #{a}")
        files[name] = text

    stale = []
    for name, body in files.items():
        path = ROOT / name
        if not path.exists() or path.read_text(encoding="utf-8") != body:
            stale.append(name)
            if "--check" not in sys.argv:
                path.write_text(body, encoding="utf-8", newline="\n")
    if "--check" in sys.argv and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    print(f"ok: {len(data['cases'])} cases, {len(urls['sites'])} sites, {'updated ' + ', '.join(stale) if stale else 'nothing to update'}")


if __name__ == "__main__":
    main()
