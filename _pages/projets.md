---
title: "Projets"
permalink: /projets/
layout: single
author_profile: false
classes: wide projets
projets_top:
  - image_path: /assets/images/p4-trieuse.png
    alt: "Aperçu du tableau de bord trieuse"
    title: "Sorties, retours et investissement dans une trieuse"
    excerpt: "Analyse des sorties et des retours pour décider d'investir ou non dans une trieuse."
    url: "https://github.com/nadyaportfolio/powerbi-retours-produits-usine"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
  - image_path: /assets/images/p5-remboursements.png
    alt: "Aperçu du projet remboursements e-commerce"
    title: "Analyse des remboursements e-commerce"
    excerpt: "Identifier les causes de remboursement pour limiter les retours."
    url: "https://github.com/nadyaportfolio/sql-retours-colis-ecommerce"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
  - image_path: /assets/images/p11-assistant-ia.png
    alt: "Illustration du projet IA : mes règles, l'IA, et la proposition que je valide"
    title: "Détecter les anomalies avant le nettoyage, avec l'IA"
    excerpt: "Gérer un projet avec l'IA : tester, comparer, vérifier."
    url: "https://github.com/nadyaportfolio/python-projet-ia"
    btn_label: "Voir le projet →"
    btn_class: "btn--primary"
---

<style>
.autres { margin-top: 0.5em; border-top: 1px solid #e0e3e8; }
.autre {
  display: flex; align-items: center; gap: 1.2em;
  padding: 0.9em 0.5em; border-bottom: 1px solid #e0e3e8;
  text-decoration: none !important; color: inherit !important;
  transition: background 0.15s;
}
.autre:hover { background: #f5f7fa; }
.autre__outil { flex: 0 0 6.5em; color: #1B2E4B; font-weight: 700; font-size: 0.85rem; white-space: nowrap; }
.autre__outil i { opacity: 0.75; margin-right: 0.2em; }
.autre__texte { flex: 1; display: flex; flex-direction: column; }
.autre__titre { color: #1B2E4B; font-weight: 700; font-size: 1rem; }
.autre__phrase { color: #5a6270; font-size: 0.85rem; }
.autre__lien { color: #B8872A; font-weight: 700; font-size: 0.85rem; white-space: nowrap; }
@media (max-width: 600px) { .autre { flex-wrap: wrap; } .autre__lien { display: none; } }
</style>

## <i class="fas fa-star"></i> Projets phares
Trois projets pour voir ma démarche : un tableau de bord, une analyse SQL, un projet géré avec l'IA.

{% include feature_row id="projets_top" %}

## <i class="fas fa-list"></i> Autres projets
SQL, Python et Excel : chacun part d'une question de terrain.

<div class="autres">
<a class="autre" href="https://github.com/nadyaportfolio/sql-capacite-ligne-production">
<span class="autre__outil"><i class="fas fa-database"></i> SQL</span>
<span class="autre__texte"><span class="autre__titre">Capacité d'une ligne de production</span><span class="autre__phrase">Répondre aux questions de la production sur deux lignes.</span></span>
<span class="autre__lien">Voir le projet →</span>
</a>
<a class="autre" href="https://github.com/nadyaportfolio/python-nettoyage-stocks-boutique">
<span class="autre__outil"><i class="fab fa-python"></i> Python</span>
<span class="autre__texte"><span class="autre__titre">Nettoyage et analyse des stocks d'un caviste en ligne</span><span class="autre__phrase">Fiabiliser 3 exports et analyser stock, ventes et marges.</span></span>
<span class="autre__lien">Voir le projet →</span>
</a>
<a class="autre" href="https://github.com/nadyaportfolio/python-saisonnalite-ventes">
<span class="autre__outil"><i class="fab fa-python"></i> Python</span>
<span class="autre__texte"><span class="autre__titre">Saisonnalité des ventes de fruits et légumes</span><span class="autre__phrase">Anticiper les pics saisonniers pour organiser l'entrepôt.</span></span>
<span class="autre__lien">Voir le projet →</span>
</a>
<a class="autre" href="https://github.com/nadyaportfolio/python-ventes-pharmacies">
<span class="autre__outil"><i class="fab fa-python"></i> Python</span>
<span class="autre__texte"><span class="autre__titre">Typologie et prévision des ventes de magasins</span><span class="autre__phrase">Regrouper les magasins et prévoir leurs ventes.</span></span>
<span class="autre__lien">Voir le projet →</span>
</a>
<a class="autre" href="https://github.com/nadyaportfolio/excel-suivi-stocks-entrepots">
<span class="autre__outil"><i class="fas fa-file-excel"></i> Excel</span>
<span class="autre__texte"><span class="autre__titre">Suivi d'activité d'un entrepôt</span><span class="autre__phrase">Comprendre pourquoi les stocks d'un entrepôt augmentent.</span></span>
<span class="autre__lien">Voir le projet →</span>
</a>
<a class="autre" href="https://github.com/nadyaportfolio/excel-trajets-livraison-co2">
<span class="autre__outil"><i class="fas fa-file-excel"></i> Excel</span>
<span class="autre__texte"><span class="autre__titre">Données transport, coûts et CO2</span><span class="autre__phrase">Fiabiliser les données transport pour réduire les coûts et le CO2, dans le respect du RGPD.</span></span>
<span class="autre__lien">Voir le projet →</span>
</a>
<a class="autre" href="https://github.com/nadyaportfolio/excel-simulation-commandes">
<span class="autre__outil"><i class="fas fa-file-excel"></i> Excel</span>
<span class="autre__texte"><span class="autre__titre">Outil de simulation des commandes (DRP)</span><span class="autre__phrase">Limiter les ruptures et les surstocks en boutique.</span></span>
<span class="autre__lien">Voir le projet →</span>
</a>
</div>
