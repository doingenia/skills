#!/usr/bin/env python3
"""Contrôles techniques du skill diagnostic-ia, sans JavaScript ni IA.

Usage :
  python3 controle_site.py <url du site> [pages supplémentaires ...] [--json]

Lit robots.txt, sitemap, llms.txt, puis l'accueil et les pages données, telles
que le serveur les envoie (sans exécuter le JavaScript, comme la plupart des
robots IA). Relit aussi l'accueil sous le nom de trois robots de recherche IA,
pour repérer un blocage par le pare-feu ou le CDN. Rend, pour les contrôles
1 à 6 et 12, un résultat et sa preuve. Les contrôles 7 à 11 demandent une
lecture du texte : ils restent au modèle.

Résultats : ok, a_corriger, a_voir, non_teste.
Codes de sortie : 0 terminé, 2 site injoignable.

Bibliothèque standard uniquement. Do Ingenia, licence MIT (voir LICENSE-CODE).
"""
import argparse
import gzip
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

UA = "Mozilla/5.0 (compatible; diagnostic-ia/0.1; +https://doingenia.com/nos-outils/skills/)"
TIMEOUT = 15

# Robots qui servent aux réponses en direct : les bloquer rend le site invisible.
ROBOTS_RECHERCHE = ["OAI-SearchBot", "ChatGPT-User", "Claude-SearchBot", "Claude-User",
                    "PerplexityBot", "Perplexity-User", "MistralAI-User",
                    "Googlebot", "Bingbot", "Applebot"]
# Robots d'entraînement : les bloquer est un choix, pas une erreur.
ROBOTS_ENTRAINEMENT = ["GPTBot", "ClaudeBot", "Google-Extended", "Applebot-Extended", "CCBot"]

# Nom sous lequel l'accueil est relu pour tester le pare-feu. Le test imite le
# nom du robot, pas ses adresses IP : un blocage est « à voir », pas une preuve.
UA_ROBOTS = {
    "OAI-SearchBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; "
                     "OAI-SearchBot/1.3; +https://openai.com/searchbot",
    "PerplexityBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; "
                     "PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)",
    "Claude-User": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; "
                   "Claude-User/1.0; +Claude-User@anthropic.com)",
}

MOTS_MIN = 80  # en dessous, la page est presque vide sans JavaScript
RACINES_SPA = re.compile(r'<div[^>]+id=["\'](root|app|__next|__nuxt|svelte)["\'][^>]*>\s*</div>', re.I)
SITEMAPS_HABITUELS = ["/sitemap.xml", "/sitemap_index.xml", "/wp-sitemap.xml"]
# Compteur animé : le HTML brut affiche 0, le JavaScript fait monter jusqu'à la
# valeur cible (Elementor data-to-value, et attributs courants d'autres thèmes).
COMPTEUR = re.compile(r'<[a-z0-9]+[^>]*\bdata-(?:to-value|count|target|end-value|number)=["\']'
                      r'([0-9][0-9 .,\u00a0]*)["\'][^>]*>\s*0\s*<', re.I)
# Pages où un noindex est souvent voulu : à voir, pas à corriger.
PAGES_SECONDAIRES = re.compile(r"mentions|legal|cgv|cgu|conditions|confidentialit|privacy|cookies", re.I)


def lire(url, ua=UA):
    """Renvoie (statut, en-têtes, texte, url finale) ou (None, {}, erreur, url)."""
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Language": "fr"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            brut = r.read(3_000_000)
            if brut[:2] == b"\x1f\x8b":  # sitemap.xml.gz
                try:
                    brut = gzip.decompress(brut)
                except (OSError, EOFError):
                    pass
            jeu = r.headers.get_content_charset() or "utf-8"
            return r.status, dict(r.headers), brut.decode(jeu, "replace"), r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), "", url
    except Exception as e:  # réseau, TLS, délai
        return None, {}, f"{type(e).__name__}: {e}", url


def entete(entetes, nom):
    return {k.lower(): v for k, v in entetes.items()}.get(nom.lower(), "")


def domaine(netloc):
    """Domaine sans port ni www., pour comparer deux URL du même site."""
    d = netloc.lower().split(":")[0]
    return d[4:] if d.startswith("www.") else d


# ---------- robots.txt (RFC 9309, simplifié au chemin demandé) ----------

def analyser_robots(texte):
    """Liste de groupes : (liste d'agents en minuscules, liste de (allow?, motif))."""
    groupes, agents, regles, dans_regles = [], [], [], False
    for ligne in texte.splitlines():
        ligne = ligne.split("#", 1)[0].strip()
        if ":" not in ligne:
            continue
        cle, val = (p.strip() for p in ligne.split(":", 1))
        cle = cle.lower()
        if cle == "user-agent":
            if dans_regles:
                groupes.append((agents, regles))
                agents, regles, dans_regles = [], [], False
            agents.append(val.lower())
        elif cle == "sitemap":
            continue  # hors groupe
        else:
            dans_regles = True
            if cle in ("allow", "disallow"):
                regles.append((cle == "allow", val))
    if agents:
        groupes.append((agents, regles))
    return groupes


def motif_correspond(motif, chemin):
    if motif == "":
        return False
    rx = "^" + re.escape(motif).replace(r"\*", ".*")
    if rx.endswith(r"\$"):
        rx = rx[:-2] + "$"
    return re.match(rx, chemin) is not None


def verdict_robot(groupes, robot, chemin="/"):
    """Renvoie (autorisé, preuve). Le groupe retenu est celui dont le nom
    d'agent correspond le plus précisément au robot (Applebot ne prend pas
    les règles de Applebot-Extended)."""
    nom = robot.lower()
    longueur = max((len(a) for g in groupes for a in g[0] if a != "*" and a in nom), default=0)
    choisis = [g for g in groupes if any(a != "*" and a in nom and len(a) == longueur for a in g[0])]
    agent_vu = robot
    if not choisis:
        choisis = [g for g in groupes if "*" in g[0]]
        agent_vu = "*"
    if not choisis:
        return True, "aucune règle"
    regles = [r for g in choisis for r in g[1]]
    meilleure = None
    for allow, motif in regles:
        if motif_correspond(motif, chemin):
            if meilleure is None or len(motif) > len(meilleure[1]) or (
                    len(motif) == len(meilleure[1]) and allow):
                meilleure = (allow, motif)
    if meilleure is None:
        return True, f"User-agent: {agent_vu}, aucune règle sur {chemin}"
    mot = "Allow" if meilleure[0] else "Disallow"
    return meilleure[0], f"User-agent: {agent_vu} / {mot}: {meilleure[1]}"


# ---------- HTML ----------

class Page(HTMLParser):
    IGNORES = {"script", "style", "noscript", "template", "svg"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.texte, self.pile = [], []
        self.titre, self.dans_titre = "", False
        self.meta_robots, self.canonical = "", ""
        self.jsonld, self.dans_jsonld, self.tampon = [], False, []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "script" and "ld+json" in a.get("type", "").lower():
            self.dans_jsonld, self.tampon = True, []
        if tag in self.IGNORES:
            self.pile.append(tag)
        if tag == "title":
            self.dans_titre = True
        if tag == "meta" and a.get("name", "").lower() in ("robots", "googlebot"):
            self.meta_robots += " " + a.get("content", "").lower()
        if tag == "link" and "canonical" in a.get("rel", "").lower():
            self.canonical = a.get("href", "")

    def handle_endtag(self, tag):
        if tag == "script" and self.dans_jsonld:
            self.jsonld.append("".join(self.tampon))
            self.dans_jsonld = False
        if self.pile and self.pile[-1] == tag:
            self.pile.pop()
        if tag == "title":
            self.dans_titre = False

    def handle_data(self, data):
        if self.dans_jsonld:
            self.tampon.append(data)
        elif self.dans_titre:
            self.titre += data
        elif not self.pile:
            self.texte.append(data)


def types_jsonld(blocs):
    """Renvoie [(profondeur, objet)] pour chaque objet JSON-LD typé, y compris
    ceux imbriqués dans un autre (publisher d'un Article, @graph)."""
    objets = []

    def parcourir(o, prof):
        if isinstance(o, list):
            for x in o:
                parcourir(x, prof)
        elif isinstance(o, dict):
            if "@type" in o:
                objets.append((prof, o))
            for k, v in o.items():
                parcourir(v, prof if k == "@graph" else prof + 1)

    for b in blocs:
        try:
            parcourir(json.loads(b), 0)
        except json.JSONDecodeError:
            objets.append((0, {"@type": "__invalide__"}))
    return objets


ORGS = {"organization", "localbusiness", "corporation", "professionalservice",
        "legalservice", "accountingservice", "store", "onlinebusiness", "ngo",
        "educationalorganization", "medicalorganization", "homeandconstructionbusiness"}


def est_org(o):
    t = o.get("@type")
    t = t if isinstance(t, list) else [t]
    return any(isinstance(x, str) and (x.lower() in ORGS or x.lower().endswith("business")) for x in t)


def analyser_page(url, ua=UA):
    statut, entetes, html, finale = lire(url, ua)
    res = {"url": url, "url_finale": finale, "statut": statut}
    if statut is None:
        res["erreur"] = html
        return res, None
    p = Page()
    p.feed(html)
    mots = re.findall(r"\w+", " ".join(p.texte))
    xrt = entete(entetes, "x-robots-tag")
    res.update({
        "titre": p.titre.strip()[:120],
        "mots_sans_js": len(mots),
        "debut_texte": " ".join(" ".join(p.texte).split())[:160],
        "conteneur_spa_vide": bool(RACINES_SPA.search(html)),
        "compteurs_a_zero": [v.strip() for v in COMPTEUR.findall(html)
                             if re.sub(r"\D", "", v).strip("0")][:4],
        "noindex": "noindex" in p.meta_robots or "noindex" in xrt.lower(),
        "preuve_noindex": (p.meta_robots.strip() and f'meta robots="{p.meta_robots.strip()}"')
                          or (xrt and f"X-Robots-Tag: {xrt}") or "",
        "canonical": urljoin(finale, p.canonical) if p.canonical else "",
    })
    return res, types_jsonld(p.jsonld)


def sitemap_valide(url):
    """Renvoie (statut, valide, url finale après redirection)."""
    st, _, texte, finale = lire(url)
    return st, st == 200 and ("<urlset" in texte or "<sitemapindex" in texte), finale


# ---------- contrôles ----------

def controle(numero, nom, resultat, preuve, action=""):
    return {"controle": numero, "nom": nom, "resultat": resultat, "preuve": preuve, "action": action}


def diagnostiquer(site, pages_sup):
    if not re.match(r"https?://", site):
        site = "https://" + site
    base = "{0.scheme}://{0.netloc}".format(urlparse(site))
    out = {"site": base, "controles": [], "pages": [], "limites": []}

    # Robots.txt
    st, _, robots, _ = lire(base + "/robots.txt")
    if st is None:
        out["limites"].append(f"site injoignable : {robots}")
        return out, 2
    erreur_serveur = st >= 500 or st == 429
    groupes = analyser_robots(robots) if st == 200 else []
    if st == 200 and not robots.strip():
        out["limites"].append("robots.txt vide : tout est autorisé, mais un fichier vide masque souvent "
                              "le robots.txt que le CMS aurait généré (WordPress, extension SEO)")
    if st != 200 and not erreur_serveur:
        out["limites"].append(f"robots.txt : statut {st}, traité comme sans règle")

    # Accueil, lu normalement puis sous le nom de robots de recherche IA
    res_accueil, objets_accueil = analyser_page(base + "/")
    if res_accueil["statut"] == 200:
        netloc_site = urlparse(res_accueil["url_finale"]).netloc
    else:
        netloc_site = urlparse(base).netloc
    refuses = []
    if res_accueil["statut"] == 200:
        for robot, ua in UA_ROBOTS.items():
            st_r, ent_r, _, _ = lire(base + "/", ua)
            defi = entete(ent_r, "cf-mitigated").lower() == "challenge"
            if st_r != 200 or defi:
                refuses.append(f"{robot} : statut {st_r}" + (" (défi Cloudflare)" if defi else ""))
    else:
        out["limites"].append("test du pare-feu non fait : l'accueil ne répond pas en 200 à un visiteur")

    bloques = [(r, p) for r in ROBOTS_RECHERCHE for ok, p in [verdict_robot(groupes, r)] if not ok]
    if erreur_serveur:
        out["controles"].append(controle(1, "Robots de recherche IA", "a_corriger",
            f"/robots.txt : statut {st} ; une erreur serveur vaut interdiction totale pour les robots (RFC 9309)",
            "Faire répondre /robots.txt en 200"))
    elif bloques:
        out["controles"].append(controle(1, "Robots de recherche IA", "a_corriger",
            " ; ".join(f"{r} : {p}" for r, p in bloques)
            + (" ; pare-feu : " + " ; ".join(refuses) if refuses else ""),
            "Autoriser ces robots sur / dans robots.txt"))
    elif refuses:
        out["controles"].append(controle(1, "Robots de recherche IA", "a_voir",
            "robots.txt les autorise, mais l'accueil refuse ce nom de robot : " + " ; ".join(refuses)
            + f" (visiteur : statut {res_accueil['statut']})",
            "Vérifier le réglage des robots IA dans le pare-feu ou le CDN (Cloudflare, hébergeur). "
            "Le test imite le nom du robot, pas ses adresses IP : à confirmer"))
    else:
        out["controles"].append(controle(1, "Robots de recherche IA", "ok",
            f"aucun des {len(ROBOTS_RECHERCHE)} robots de recherche bloqué sur / ; "
            f"accueil servi à {', '.join(UA_ROBOTS)}" if UA_ROBOTS and res_accueil["statut"] == 200
            else f"aucun des {len(ROBOTS_RECHERCHE)} robots de recherche bloqué sur /"))

    bloques_e = [(r, p) for r in ROBOTS_ENTRAINEMENT for ok, p in [verdict_robot(groupes, r)] if not ok]
    out["controles"].append(controle(2, "Robots d'entraînement",
        "a_voir" if bloques_e else "ok",
        " ; ".join(f"{r} : {p}" for r, p in bloques_e) or "aucun bloqué",
        "Choix à confirmer : le contenu ne sert plus à l'entraînement, il reste citable en recherche"
        if bloques_e else ""))

    # Pages
    urls = [u if re.match(r"https?://", u) else urljoin(base + "/", u) for u in pages_sup][:5]
    orgs, vides, non_index, non_index_sec, jsonld_invalide = [], [], [], [], False
    compteurs = []
    lues = [(res_accueil, objets_accueil)] + [analyser_page(u) for u in urls]
    for i, (res, objets) in enumerate(lues):
        u = res["url"]
        out["pages"].append(res)
        if res["statut"] != 200:
            if i == 0:
                non_index.append(f"{u} : statut {res['statut']}")
            else:  # chemin deviné : une page introuvable n'est pas une erreur du site
                out["limites"].append(f"{u} : statut {res['statut']}, page non lue")
            continue
        if res["noindex"]:
            secondaire = i > 0 and PAGES_SECONDAIRES.search(urlparse(res["url_finale"]).path)
            (non_index_sec if secondaire else non_index).append(f"{u} : {res['preuve_noindex']}")
        if res["compteurs_a_zero"]:
            compteurs.append(f"{u} : {len(res['compteurs_a_zero'])} chiffre(s) affiché(s) 0 dans le HTML brut, "
                             f"valeur cible {', '.join(res['compteurs_a_zero'])}")
        if res["canonical"] and domaine(urlparse(res["canonical"]).netloc) not in ("", domaine(netloc_site)):
            non_index.append(f"{u} : canonical vers {res['canonical']}")
        if res["mots_sans_js"] < MOTS_MIN:
            vides.append(f"{u} : {res['mots_sans_js']} mots dans le HTML brut"
                         + (", conteneur d'application vide" if res["conteneur_spa_vide"] else ""))
        for prof, o in objets or []:
            if o.get("@type") == "__invalide__":
                jsonld_invalide = True
            elif est_org(o):
                orgs.append((prof, o))

    lues_ok = [p for p in out["pages"] if p.get("statut") == 200]
    if lues_ok:
        if vides or compteurs:
            actions = (["Servir le contenu dans le HTML (rendu côté serveur ou pré-rendu)"] if vides else []) + (
                ["Écrire la valeur finale des compteurs dans le HTML (animation de 0 à désactiver)"]
                if compteurs else [])
            out["controles"].append(controle(3, "Texte lisible sans JavaScript", "a_corriger",
                " ; ".join(vides + compteurs), " ; ".join(actions)))
        else:
            out["controles"].append(controle(3, "Texte lisible sans JavaScript", "ok",
                " ; ".join(f"{p['url']} : {p['mots_sans_js']} mots" for p in lues_ok)))
    else:
        out["controles"].append(controle(3, "Texte lisible sans JavaScript", "non_teste",
            "aucune page lue en statut 200"))

    if non_index:
        res4, act4 = "a_corriger", "Retirer le noindex ou corriger la page"
    elif non_index_sec:
        res4, act4 = "a_voir", ("Noindex souvent voulu sur cette page : à confirmer. Les faits d'identité "
                                "qu'elle porte doivent aussi figurer sur une page indexée")
    else:
        res4, act4 = "ok", ""
    out["controles"].append(controle(4, "Pages clés indexables", res4,
        " ; ".join(non_index + non_index_sec) or "statut 200, pas de noindex, canonical sur le domaine", act4))

    # Sitemap : celui déclaré dans robots.txt, sinon les emplacements habituels
    declares = re.findall(r"(?im)^\s*sitemap\s*:\s*(\S+)", robots) if st == 200 else []
    essais = []
    trouve = None
    for cible in declares[:3] + [base + c for c in SITEMAPS_HABITUELS]:
        st_sm, ok, finale = sitemap_valide(cible)
        essais.append(f"{cible} : statut {st_sm}" + (f" (redirige vers {finale})" if finale != cible else "")
                      + ("" if ok or st_sm != 200 else ", pas un sitemap XML"))
        if ok:
            trouve = cible if cible in declares else finale
            break
    if not trouve:
        res_sm, act_sm = "a_corriger", "Publier un sitemap XML et le déclarer dans robots.txt"
    elif trouve not in declares:
        res_sm, act_sm = "a_voir", f"Ajouter « Sitemap: {trouve} » dans robots.txt"
    else:
        res_sm, act_sm = "ok", ""
    preuve_sm = " ; ".join(essais) + ("" if not trouve or trouve in declares else " (non déclaré dans robots.txt)")
    out["controles"].append(controle(5, "Sitemap", res_sm, preuve_sm, act_sm))

    # JSON-LD Organization : l'objet le moins imbriqué d'abord
    if orgs:
        o = sorted(orgs, key=lambda x: x[0])[0][1]
        manque = [c for c in ("name", "url", "logo", "sameAs") if not o.get(c)]
        t = o.get("@type")
        preuve = f"@type {t}, name « {o.get('name', '')} »" + (
            f", sameAs : {len(o['sameAs']) if isinstance(o.get('sameAs'), list) else 1} lien(s)"
            if o.get("sameAs") else "")
        res = "a_corriger" if {"name", "url"} & set(manque) else ("a_voir" if manque else "ok")
        out["controles"].append(controle(6, "Données structurées d'organisation", res, preuve,
            f"Ajouter : {', '.join(manque)}" if manque else ""))
    else:
        out["controles"].append(controle(6, "Données structurées d'organisation", "a_corriger",
            "aucun JSON-LD Organization ou LocalBusiness dans les pages lues"
            + (" (un bloc JSON-LD est invalide)" if jsonld_invalide else ""),
            "Ajouter un bloc Organization avec name, url, logo et sameAs"))

    # llms.txt : un 200 qui renvoie une page HTML (application, page d'erreur) ne compte pas
    st_l, ent_l, txt_l, _ = lire(base + "/llms.txt")
    html_l = "html" in entete(ent_l, "content-type").lower() or txt_l.lstrip()[:1] == "<"
    present = st_l == 200 and txt_l.strip() and not html_l
    out["controles"].append(controle(12, "llms.txt", "ok" if present else "a_voir",
        f"/llms.txt : statut {st_l}" + (", page HTML et non fichier texte" if st_l == 200 and html_l else ""),
        "" if present else "Facultatif : aucun moteur majeur n'a confirmé s'en servir"))

    out["controles"].sort(key=lambda c: c["controle"])
    return out, 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("site")
    ap.add_argument("pages", nargs="*", help="chemins ou URL de pages à lire en plus de l'accueil (5 au plus)")
    ap.add_argument("--json", action="store_true", help="sortie JSON")
    a = ap.parse_args()
    out, code = diagnostiquer(a.site, a.pages)
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        libelles = {"ok": "OK", "a_corriger": "À corriger", "a_voir": "À voir", "non_teste": "Non testé"}
        for c in out["controles"]:
            print(f"{c['controle']:>2}. {c['nom']} : {libelles[c['resultat']]}\n    preuve : {c['preuve']}")
            if c["action"]:
                print(f"    action : {c['action']}")
        for l in out["limites"]:
            print(f"limite : {l}")
    sys.exit(code)


if __name__ == "__main__":
    main()
