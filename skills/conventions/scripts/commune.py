#!/usr/bin/env python3
"""Localise une commune française pour les champs de géolocalisation du wiki.

Interroge l'API Découpage administratif (https://geo.api.gouv.fr) et affiche,
pour chaque commune trouvée, les lignes à reprendre dans un modèle :

    | Département = Gers (département)
    | Adresse = 32240 Estang
    | Coordonnées GPS = 43.8761, -0.1043

Les coordonnées sont celles du centre de la commune, arrondies à 4 décimales,
comme sur les pages existantes. Le script vérifie aussi que la page du
département existe sur le wiki.

Exemples :
    python3 commune.py "Estang"
    python3 commune.py "Saint-Martin" --departement 32
    python3 commune.py "Laval" --cp 53000
    python3 commune.py "Auch" --json

Code de sortie : 0 si une seule commune correspond, 2 si plusieurs (préciser
avec --departement ou --cp), 1 si aucune.
"""

import argparse
import json
import sys
import unicodedata
import urllib.parse
import urllib.request

USER_AGENT = "tripleperformance-skills (https://github.com/neayi/tripleperformance-skills)"
GEO_API = "https://geo.api.gouv.fr/communes"
WIKI_API = "https://wiki.tripleperformance.fr/api.php"


def get_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def find_communes(nom, departement=None, cp=None, limit=5):
    params = {
        "fields": "nom,code,codesPostaux,centre,departement",
        "boost": "population",
        "limit": str(limit),
    }
    if cp:
        params["codePostal"] = cp
    if nom:
        params["nom"] = nom
    if departement:
        params["codeDepartement"] = departement
    return get_json(f"{GEO_API}?{urllib.parse.urlencode(params)}")


def normalize(name):
    text = unicodedata.normalize("NFKD", name or "").encode("ascii", "ignore").decode()
    return " ".join(text.lower().replace("-", " ").replace("'", " ").split())


def keep_exact(communes, nom):
    """Ne garde que les homonymes exacts, s'il y en a (« Laval » écarte « Lavalade »)."""
    if not nom:
        return communes
    exact = [c for c in communes if normalize(c["nom"]) == normalize(nom)]
    return exact or communes


def existing_pages(titles):
    if not titles:
        return set()
    params = {
        "action": "query",
        "titles": "|".join(titles),
        "redirects": "1",
        "format": "json",
        "formatversion": "2",
    }
    data = get_json(f"{WIKI_API}?{urllib.parse.urlencode(params)}")
    query = data.get("query", {})
    found = {p["title"] for p in query.get("pages", []) if not p.get("missing")}
    for redirect in query.get("redirects", []):
        if redirect["to"] in found:
            found.add(redirect["from"])
    return found


def to_fields(commune, cp=None):
    lon, lat = commune["centre"]["coordinates"]
    codes = commune.get("codesPostaux") or [""]
    code_postal = cp if cp in codes else codes[0]
    return {
        "commune": commune["nom"],
        "code_insee": commune["code"],
        "Département": f"{commune['departement']['nom']} (département)",
        "Adresse": f"{code_postal} {commune['nom']}".strip(),
        "Coordonnées GPS": f"{round(lat, 4)}, {round(lon, 4)}",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("nom", nargs="?", help="nom de la commune")
    parser.add_argument("--departement", help="code du département (ex. 32, 2A)")
    parser.add_argument("--cp", help="code postal")
    parser.add_argument("--json", action="store_true", help="sortie JSON")
    args = parser.parse_args()
    if not args.nom and not args.cp:
        parser.error("indiquer un nom de commune ou --cp")

    communes = keep_exact(find_communes(args.nom, args.departement, args.cp), args.nom)
    results = [to_fields(c, args.cp) for c in communes if c.get("centre")]
    pages = existing_pages(sorted({r["Département"] for r in results}))
    for r in results:
        r["page_departement_existe"] = r["Département"] in pages

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    elif not results:
        print(f"Aucune commune trouvée pour « {args.nom or args.cp} ».", file=sys.stderr)
    else:
        if len(results) > 1:
            print(f"{len(results)} communes possibles : préciser avec --departement ou --cp.\n")
        for r in results:
            print(f"# {r['commune']} (INSEE {r['code_insee']})")
            print(f"| Département = {r['Département']}")
            print(f"| Adresse = {r['Adresse']}")
            print(f"| Coordonnées GPS = {r['Coordonnées GPS']}")
            if not r["page_departement_existe"]:
                print(f"  ! La page « {r['Département']} » n'existe pas sur le wiki.")
            print()

    if not results:
        return 1
    return 0 if len(results) == 1 else 2


if __name__ == "__main__":
    sys.exit(main())
