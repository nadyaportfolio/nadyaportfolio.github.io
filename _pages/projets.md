---
title: "Projets"
permalink: /projets/
layout: single
author_profile: false
classes: wide projets
projets_powerbi:
  - image_path: /assets/images/p4-trieuse.png
    alt: "Aperçu du tableau de bord trieuse"
    title: "Sorties, retours et investissement dans une trieuse"
    excerpt: "Analyse des sorties et des retours pour décider d'investir ou non dans une trieuse."
    url: "https://github.com/nadyaportfolio/powerbi-retours-produits-usine"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
projets_sql:
  - image_path: /assets/images/p5-remboursements.png
    alt: "Aperçu du projet remboursements e-commerce"
    title: "Analyse des remboursements e-commerce"
    excerpt: "Identifier les causes de remboursement pour limiter les retours."
    url: "https://github.com/nadyaportfolio/sql-retours-colis-ecommerce"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
  - image_path: /assets/images/p8-production.png
    alt: "Aperçu du projet ligne de production"
    title: "Capacité d'une ligne de production"
    excerpt: "Répondre aux questions de la production sur deux lignes."
    url: "https://github.com/nadyaportfolio/sql-capacite-ligne-production"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
projets_ia:
  - image_path: /assets/images/p11-assistant-ia.png
    alt: "Illustration du projet IA : mes règles, l'IA, et la proposition que je valide"
    title: "Détecter les anomalies avant le nettoyage, avec l'IA"
    excerpt: "Reprendre mon notebook du P6 avec l'IA : tester, comparer, vérifier."
    url: "https://github.com/nadyaportfolio/python-projet-ia"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
projets_excel:
  - image_path: /assets/images/p2-entrepot.png
    alt: "Aperçu du projet suivi d'activité d'un entrepôt"
    title: "Suivi d'activité d'un entrepôt"
    excerpt: "Comprendre pourquoi les stocks d'un entrepôt augmentent."
    url: "https://github.com/nadyaportfolio/excel-suivi-stocks-entrepots"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
  - image_path: /assets/images/p3-transport.png
    alt: "Aperçu du projet données transport"
    title: "Données transport, coûts et CO2"
    excerpt: "Fiabiliser les données transport pour réduire les coûts et le CO2, dans le respect du RGPD."
    url: "https://github.com/nadyaportfolio/excel-trajets-livraison-co2"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
  - image_path: /assets/images/excel_drp.png
    alt: "Aperçu de l'outil de simulation des commandes"
    title: "Outil de simulation des commandes (DRP)"
    excerpt: "Limiter les ruptures et les surstocks en boutique."
    url: "https://github.com/nadyaportfolio/excel-simulation-commandes"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
projets_python:
  - image_path: /assets/images/caviste.png
    alt: "Aperçu du projet caviste"
    title: "Nettoyage et analyse des stocks d'un caviste en ligne"
    excerpt: "Fiabiliser 3 exports et analyser stock, ventes et marges."
    url: "https://github.com/nadyaportfolio/python-nettoyage-stocks-boutique"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
  - image_path: /assets/images/p9-saisonnalite.png
    alt: "Aperçu du projet saisonnalité des ventes"
    title: "Saisonnalité des ventes de fruits et légumes"
    excerpt: "Anticiper les pics saisonniers pour organiser l'entrepôt."
    url: "https://github.com/nadyaportfolio/python-saisonnalite-ventes"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
  - image_path: /assets/images/p10-magasins.png
    alt: "Aperçu du projet typologie des magasins"
    title: "Typologie et prévision des ventes de magasins"
    excerpt: "Regrouper les magasins et prévoir leurs ventes."
    url: "https://github.com/nadyaportfolio/python-ventes-pharmacies"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
---

<div class="duo">
<div class="duo__bloc duo__powerbi">
<h2><i class="fas fa-chart-bar"></i> Power BI</h2>
<p>Tableau de bord pour décider d'un investissement.</p>
{% include feature_row id="projets_powerbi" %}
</div>
<div class="duo__bloc duo__sql">
<h2><i class="fas fa-database"></i> SQL</h2>
<p>Requêtes sur des données de production et de retours e-commerce.</p>
{% include feature_row id="projets_sql" %}
</div>
</div>

## <i class="fas fa-wand-magic-sparkles"></i> IA
Un de mes projets Python, repris avec l'IA : tester, comparer, vérifier.

{% include feature_row id="projets_ia" %}

## <i class="fab fa-python"></i> Python
Nettoyage d'exports, saisonnalité, segmentation et prévision des ventes.

{% include feature_row id="projets_python" %}

## <i class="fas fa-file-excel"></i> Excel avancé
Suivi de stocks d'entrepôt, données transport, outil DRP.

{% include feature_row id="projets_excel" %}
