# Sélection de veille de la semaine
# ---------------------------------
# Lancé chaque lundi par GitHub Actions (.github/workflows/veille.yml).
# 1. Choisit le thème de la semaine (les 3 thèmes tournent).
# 2. Lit les flux RSS des sources retenues pour ce thème.
# 3. Garde les articles publiés ces 8 derniers jours.
# 4. Demande à Gemini (Google) de choisir le meilleur article
#    selon mes critères de veille et d'écrire un résumé en une phrase.
# 5. Écrit le résultat dans _data/veille_selection.json, lu par la page Veille.

import datetime
import json
import os
import re
import time
import urllib.request

import feedparser


# ---------- Sources retenues (voir ma grille de veille) ----------

THEMES = [
    {
        "code": "ia-data",
        "nom": "IA et data",
        "flux": [
            {"source": "ActuIA", "url": "https://www.actuia.com/feed/"},
            {"source": "KDnuggets", "url": "https://www.kdnuggets.com/feed"},
            {"source": "MIT Technology Review", "url": "https://www.technologyreview.com/topic/artificial-intelligence/feed"},
            {"source": "The Conversation", "url": "https://theconversation.com/fr/articles.atom"},
        ],
    },
    {
        "code": "supply-chain",
        "nom": "Supply chain",
        "flux": [
            {"source": "AbcSupplyChain", "url": "https://abcsupplychain.com/feed/"},
            {"source": "Supply Chain Magazine", "url": "https://www.supplychainmagazine.fr/feed/"},
            {"source": "MIT Sloan Management Review", "url": "https://sloanreview.mit.edu/feed/"},
        ],
    },
    {
        "code": "industrie-futur",
        "nom": "Industrie du futur",
        "flux": [
            {"source": "L'Usine Digitale", "url": "https://www.usine-digitale.fr/rss"},
            {"source": "Techniques de l'Ingénieur", "url": "https://www.techniques-ingenieur.fr/actualite/thematique/innovations-sectorielles/feed/"},
            {"source": "Polytechnique Insights", "url": "https://www.polytechnique-insights.com/feed/"},
            {"source": "IEEE Spectrum", "url": "https://spectrum.ieee.org/feeds/feed.rss"},
        ],
    },
]

NB_JOURS = 8
NB_ARTICLES_MAX = 25
# Les noms "latest" suivent toujours la dernière version de Gemini :
# le script ne casse pas quand Google retire un ancien modèle.
# Si le premier modèle est surchargé, le script essaie le second, plus léger.
MODELES = ["gemini-flash-latest", "gemini-flash-lite-latest"]
URL_MODELE = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
FICHIER_SORTIE = "_data/veille_selection.json"

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]


# ---------- 1. Thème de la semaine ----------

aujourd_hui = datetime.date.today()
numero_semaine = aujourd_hui.isocalendar()[1]
position = numero_semaine % len(THEMES)

# Ordre d'essai : le thème de la semaine, puis les autres si aucun article.
ordre_themes = []
for i in range(len(THEMES)):
    ordre_themes.append(THEMES[(position + i) % len(THEMES)])


# ---------- 2 et 3. Lecture des flux ----------

def nettoyer_texte(texte):
    texte = re.sub(r"<[^>]+>", " ", texte)
    texte = re.sub(r"\s+", " ", texte)
    return texte.strip()


def date_de(article):
    return article["date"]


def lire_articles(theme):
    limite = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=NB_JOURS)
    articles = []
    for flux in theme["flux"]:
        lecture = feedparser.parse(flux["url"], agent="Mozilla/5.0 (veille portfolio)")
        print(flux["source"], ":", len(lecture.entries), "articles dans le flux")
        for entree in lecture.entries:
            date = entree.get("published_parsed") or entree.get("updated_parsed")
            if date is None:
                continue
            date_article = datetime.datetime(*date[:6], tzinfo=datetime.timezone.utc)
            if date_article < limite:
                continue
            articles.append({
                "source": flux["source"],
                "titre": nettoyer_texte(entree.get("title", "")),
                "url": entree.get("link", ""),
                "date": date_article,
                "extrait": nettoyer_texte(entree.get("summary", ""))[:500],
            })
    articles.sort(key=date_de, reverse=True)
    return articles[:NB_ARTICLES_MAX]


theme_choisi = None
articles = []
for theme in ordre_themes:
    print("Thème :", theme["nom"])
    articles = lire_articles(theme)
    print(len(articles), "articles récents retenus")
    if len(articles) > 0:
        theme_choisi = theme
        break

if theme_choisi is None:
    print("Aucun article récent : la sélection précédente reste affichée.")
    raise SystemExit(0)


# ---------- 4. Choix par l'IA ----------

cle = os.environ.get("GEMINI_API_KEY", "")
if cle == "":
    print("Clé Gemini absente : ajouter le secret GEMINI_API_KEY dans le dépôt.")
    raise SystemExit(1)

liste = ""
for i, article in enumerate(articles):
    liste += f"[{i}] {article['source']} | {article['titre']}\n{article['extrait']}\n\n"

consigne = f"""Tu choisis l'article de veille de la semaine affiché sur le portfolio
d'une Supply Chain Data Analyst. Les lecteurs sont des recruteurs et des
managers supply chain ou data dans l'industrie.

Thème de la semaine : {theme_choisi['nom']}

Critères, par ordre d'importance :
1. Pertinence métier : lien avec l'analyse de données en supply chain ou en industrie.
2. Tendance émergente : une technologie ou une pratique qui comptera dans les
   années à venir et qui n'est pas encore généralisée. L'article doit donner
   envie d'en savoir plus.
3. Exemple concret : expérimentation, cas réel ou résultat de recherche.
   Écarter les rapports purement chiffrés, les classements et les sondages.
4. Fiabilité : écarter les contenus sponsorisés, communiqués commerciaux,
   annonces de produit.
5. Durée de vie : écarter levées de fonds, nominations, résultats financiers,
   plans sociaux, polémiques et sujets politiques.
6. Accessibilité : préférer un article lisible sans abonnement.

Résumé : une seule phrase en français, 25 mots maximum, qui dit ce que le lecteur
apprend. Ton factuel et précis. Interdits : point d'exclamation, question,
emoji, et les mots « découvrez », « plongez », « révolution », « incontournable »,
« clé », « essentiel », « au cœur de », « game changer ».

Réponds uniquement en JSON : {{"numero": <numéro de l'article>, "resume": "<phrase>"}}

Articles :
{liste}"""

# Le modèle est parfois lent ou surchargé : 2 essais par modèle, avec une pause entre deux.
corps = ""
for modele in MODELES:
    requete = urllib.request.Request(
        URL_MODELE,
        data=json.dumps({
            "model": modele,
            "messages": [{"role": "user", "content": consigne}],
            "temperature": 0.2,
            "stream": False,
        }).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + cle,
        },
        method="POST",
    )
    for essai in range(1, 3):
        try:
            with urllib.request.urlopen(requete, timeout=180) as reponse:
                corps = reponse.read().decode("utf-8")
                print("Modèle", modele, "- statut de la réponse :", reponse.status)
        except Exception as erreur:
            print("Modèle", modele, "- essai", essai, "sans réponse :", erreur)
        if corps.strip() != "":
            break
        time.sleep(30)
    if corps.strip() != "":
        break

if corps.strip() == "":
    print("Aucun modèle n'a répondu : la sélection précédente reste affichée.")
    raise SystemExit(0)
resultat = json.loads(corps)

texte = resultat["choices"][0]["message"]["content"]
print("Réponse du modèle :", texte)
choix = json.loads(re.search(r"\{.*\}", texte, re.DOTALL).group(0))
article = articles[int(choix["numero"])]


# ---------- 5. Écriture du fichier lu par la page ----------

selection = {
    "date": aujourd_hui.isoformat(),
    "date_affichee": f"{aujourd_hui.day} {MOIS[aujourd_hui.month - 1]} {aujourd_hui.year}",
    "theme": theme_choisi["code"],
    "theme_nom": theme_choisi["nom"],
    "titre": article["titre"],
    "url": article["url"],
    "source": article["source"],
    "resume": choix["resume"].strip(),
}

with open(FICHIER_SORTIE, "w", encoding="utf-8") as fichier:
    json.dump(selection, fichier, ensure_ascii=False, indent=2)

print("Sélection enregistrée :", selection["titre"])
