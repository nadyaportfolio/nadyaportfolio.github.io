---
title: "Veille"
permalink: /veille/
layout: single
author_profile: false
classes: wide veille
---

<p class="veille-intro">Je consacre 30 minutes par semaine à ma veille, sur trois thèmes : IA et data, supply chain, industrie du futur. Mes sources sont regroupées dans Feedly et choisies avec la même grille que mes outils : pertinence, fiabilité, sobriété.</p>

{% assign s = site.data.veille_selection %}
{% if s %}
<h2>La sélection du {{ s.date_affichee }}</h2>

<div class="selection">
<a class="selection__image" href="{{ s.url }}" target="_blank" rel="noopener">
<img src="{{ '/assets/images/veille/theme-' | append: s.theme | append: '.svg' | relative_url }}" alt="Illustration du thème {{ s.theme_nom }}">
</a>
<div class="selection__texte">
<p class="selection__theme">{{ s.theme_nom }}</p>
<h3 class="selection__titre"><a href="{{ s.url }}" target="_blank" rel="noopener">{{ s.titre }}</a></h3>
<p class="selection__source">{{ s.source }}</p>
<p class="selection__resume">{{ s.resume }}</p>
<p class="selection__lien"><a href="{{ s.url }}" target="_blank" rel="noopener">Lire l'article →</a></p>
</div>
</div>

<div class="selection__methode"><details>
<summary>Comment cet article est choisi</summary>
<p>Chaque lundi, un script GitHub lit les flux RSS de mes sources sur le thème de la semaine (les trois thèmes alternent). Gemini, le modèle d'IA de Google, compare les articles des 8 derniers jours et retient celui qui répond le mieux à six critères :</p>
<ol>
<li><strong>Pertinence métier</strong> : lien avec la data en supply chain ou en industrie.</li>
<li><strong>Tendance émergente</strong> : une technologie ou une pratique qui comptera dans les années à venir et qui n'est pas encore généralisée.</li>
<li><strong>Exemple concret</strong> : une expérimentation, un cas réel ou un résultat de recherche, plutôt qu'un rapport chiffré.</li>
<li><strong>Fiabilité</strong> : source neutre, pas de contenu sponsorisé ni d'annonce commerciale.</li>
<li><strong>Durée de vie</strong> : pas de levée de fonds, nomination ou polémique.</li>
<li><strong>Accessibilité</strong> : lisible sans abonnement de préférence.</li>
</ol>
<p>Le code est public : <a href="https://github.com/nadyaportfolio/nadyaportfolio.github.io/blob/master/scripts/selection_veille.py" target="_blank" rel="noopener">voir le script</a>.</p>
</details></div>
{% endif %}

<h2>Mes sources</h2>

<div class="sources">
<div class="source">
<div class="source__carte">
<img src="{{ '/assets/images/veille/theme-ia-data.svg' | relative_url }}" alt="Illustration du thème IA et data">
<div class="source__corps">
<h3><i class="fas fa-microchip" aria-hidden="true"></i> IA et data</h3>
<ul>
<li><a href="https://www.actuia.com/" target="_blank" rel="noopener">ActuIA</a><span>Actualité de l'IA, en français</span></li>
<li><a href="https://www.kdnuggets.com/" target="_blank" rel="noopener">KDnuggets</a><span>Méthodes et comparatifs d'outils data</span></li>
<li><a href="https://www.youtube.com/@AlexTheAnalyst" target="_blank" rel="noopener">Alex The Analyst</a><span>SQL, Excel et Power BI en vidéo</span></li>
</ul>
<p class="source__sous-titre">Tendances émergentes</p>
<ul>
<li><a href="https://www.technologyreview.com/topic/artificial-intelligence/" target="_blank" rel="noopener">MIT Technology Review</a><span>Où va l'IA, par la revue du MIT</span></li>
<li><a href="https://theconversation.com/fr" target="_blank" rel="noopener">The Conversation</a><span>Articles de chercheurs, en français</span></li>
</ul>
</div>
</div>
<p class="source__demarche">Un média français pour l'actualité, un blog pour les méthodes, une chaîne pour SQL et Excel. MIT Technology Review et les chercheurs de The Conversation pour voir où va l'IA.</p>
</div>
<div class="source">
<div class="source__carte">
<img src="{{ '/assets/images/veille/theme-supply-chain.svg' | relative_url }}" alt="Illustration du thème supply chain">
<div class="source__corps">
<h3><i class="fas fa-truck" aria-hidden="true"></i> Supply chain</h3>
<ul>
<li><a href="https://abcsupplychain.com/" target="_blank" rel="noopener">AbcSupplyChain</a><span>Référence française du métier</span></li>
<li><a href="https://www.supplychainmagazine.fr/" target="_blank" rel="noopener">Supply Chain Magazine</a><span>Actualité supply chain en France</span></li>
<li><a href="https://www.scdigest.com/" target="_blank" rel="noopener">Supply Chain Digest</a><span>Vue internationale, en anglais</span></li>
</ul>
<p class="source__sous-titre">Tendances émergentes</p>
<ul>
<li><a href="https://ctl.mit.edu/news" target="_blank" rel="noopener">MIT CTL</a><span>Recherche appliquée : stocks, IA, résilience</span></li>
<li><a href="https://sloanreview.mit.edu/topic/operations/" target="_blank" rel="noopener">MIT Sloan Management Review</a><span>Nouvelles pratiques : prévision, automatisation</span></li>
</ul>
</div>
</div>
<p class="source__demarche">Deux références françaises et une source internationale, complétées par les avis d'experts sur LinkedIn. Le MIT pour les pratiques qui sortent de la recherche.</p>
</div>
<div class="source">
<div class="source__carte">
<img src="{{ '/assets/images/veille/theme-industrie-futur.svg' | relative_url }}" alt="Illustration du thème industrie du futur">
<div class="source__corps">
<h3><i class="fas fa-industry" aria-hidden="true"></i> Industrie du futur</h3>
<ul>
<li><a href="https://www.usine-digitale.fr/" target="_blank" rel="noopener">L'Usine Digitale</a><span>Numérique et data dans l'industrie</span></li>
<li><a href="https://www.techniques-ingenieur.fr/actualite/thematique/innovations-sectorielles/" target="_blank" rel="noopener">Techniques de l'Ingénieur</a><span>Innovations industrielles, en accès libre</span></li>
<li><a href="https://www.industrie-dufutur.org/" target="_blank" rel="noopener">Alliance Industrie du Futur</a><span>Programme français et sites vitrines</span></li>
</ul>
<p class="source__sous-titre">Tendances émergentes</p>
<ul>
<li><a href="https://www.polytechnique-insights.com/" target="_blank" rel="noopener">Polytechnique Insights</a><span>Revue des chercheurs de l'Institut Polytechnique de Paris</span></li>
<li><a href="https://spectrum.ieee.org/" target="_blank" rel="noopener">IEEE Spectrum</a><span>Revue de l'association mondiale des ingénieurs</span></li>
</ul>
</div>
</div>
<p class="source__demarche">L'Usine Digitale plutôt que le flux général de L'Usine Nouvelle : moins de volume, plus ciblé data. Polytechnique Insights et IEEE Spectrum pour les technologies encore en laboratoire.</p>
</div>
</div>
