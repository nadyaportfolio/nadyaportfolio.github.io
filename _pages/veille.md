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
<li><strong>Pertinence métier</strong> : lien direct avec l'analyse de données en supply chain ou en industrie.</li>
<li><strong>Utilité concrète</strong> : cas réel, méthode ou chiffres qu'un manager peut appliquer.</li>
<li><strong>Fiabilité</strong> : pas de contenu sponsorisé ni d'annonce commerciale.</li>
<li><strong>Durée de vie</strong> : pas de levée de fonds, nomination ou polémique.</li>
<li><strong>Accessibilité</strong> : lisible sans abonnement de préférence.</li>
<li><strong>Tendance émergente</strong> : à qualité égale, une technologie nouvelle passe avant une actualité déjà reprise partout.</li>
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
<li><a href="https://www.thoughtworks.com/radar" target="_blank" rel="noopener">Thoughtworks Technology Radar</a><span>Outils à évaluer, deux fois par an</span></li>
<li><a href="https://huggingface.co/blog" target="_blank" rel="noopener">Hugging Face</a><span>Nouveaux modèles et outils open source</span></li>
</ul>
</div>
</div>
<p class="source__demarche">Un média français pour l'actualité, un blog pour les méthodes, une chaîne pour SQL et Excel. Le radar Thoughtworks et Hugging Face montrent les outils avant qu'ils se diffusent.</p>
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
<li><a href="https://www.dhl.com/logistics-trend-radar" target="_blank" rel="noopener">DHL Logistics Trend Radar</a><span>Tendances classées par impact et délai d'adoption</span></li>
</ul>
</div>
</div>
<p class="source__demarche">Deux références françaises et une source internationale, complétées par les avis d'experts sur LinkedIn. Le MIT et le radar DHL repèrent ce qui arrive dans 3 à 5 ans.</p>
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
<li><a href="https://initiatives.weforum.org/global-lighthouse-network/home" target="_blank" rel="noopener">Global Lighthouse Network</a><span>Les usines les plus avancées et leurs cas d'usage</span></li>
<li><a href="https://www.therobotreport.com/" target="_blank" rel="noopener">The Robot Report</a><span>Robotique industrielle et d'entrepôt</span></li>
</ul>
</div>
</div>
<p class="source__demarche">L'Usine Digitale plutôt que le flux général de L'Usine Nouvelle : moins de volume, plus ciblé data. Le réseau Lighthouse montre ce que font déjà les usines les plus avancées.</p>
</div>
</div>
