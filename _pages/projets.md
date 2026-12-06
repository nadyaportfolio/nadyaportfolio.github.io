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
    excerpt: "Gérer un projet avec l'IA : tester, comparer, vérifier."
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

<style>
html { scroll-behavior: smooth; }
.projets-nav {
  position: sticky; top: 0; z-index: 20;
  display: flex; flex-wrap: wrap; justify-content: center; gap: 0.7em;
  background: #fff; padding: 1em 0; margin: 0 0 1.5em;
  border-bottom: 1px solid #e0e3e8;
  box-shadow: 0 8px 12px -12px rgba(27, 46, 75, 0.4);
}
.projets-nav a {
  display: inline-flex; align-items: center; gap: 0.55em;
  padding: 0.55em 1.15em;
  border: 2px solid #1B2E4B; border-radius: 999px;
  background: #fff; color: #1B2E4B !important;
  font-weight: 700; font-size: 1rem; text-decoration: none !important;
  transition: background 0.15s, color 0.15s;
}
.projets-nav a:hover, .projets-nav a:focus { background: #1B2E4B; color: #fff !important; }
.projets-nav a i, .projets-nav a svg { width: 1em; height: 1em; }
.projets-nav .nb {
  min-width: 1.6em; padding: 0.1em 0.45em; border-radius: 999px;
  background: #B8872A; color: #fff; font-size: 0.75em; text-align: center;
}
.projets .page__content h2 { scroll-margin-top: 6.5em; }
</style>

<nav class="projets-nav" aria-label="Aller à une section">
<a href="#powerbi"><i class="fas fa-chart-bar"></i>Power BI <span class="nb">1</span></a>
<a href="#sql"><i class="fas fa-database"></i>SQL <span class="nb">2</span></a>
<a href="#ia"><svg width="16" height="16" fill="currentColor" role="img" aria-label="Claude" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></svg>IA <span class="nb">1</span></a>
<a href="#python"><i class="fab fa-python"></i>Python <span class="nb">3</span></a>
<a href="#excel"><i class="fas fa-file-excel"></i>Excel <span class="nb">3</span></a>
</nav>

<div class="duo">
<div class="duo__bloc duo__powerbi">
<h2 id="powerbi"><i class="fas fa-chart-bar"></i> Power BI</h2>
<p>Tableau de bord pour décider d'un investissement.</p>
{% include feature_row id="projets_powerbi" %}
</div>
<div class="duo__bloc duo__sql">
<h2 id="sql"><i class="fas fa-database"></i> SQL</h2>
<p>Requêtes sur des données de production et de retours e-commerce.</p>
{% include feature_row id="projets_sql" %}
</div>
</div>

## <svg class="icone-marque" width="20" height="20" fill="currentColor" style="width:1em;height:1em;flex-shrink:0;opacity:0.75" role="img" aria-label="Claude" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></svg> IA {#ia}
Un de mes projets Python, repris avec l'IA : tester, comparer, vérifier.

{% include feature_row id="projets_ia" %}

## <i class="fab fa-python"></i> Python {#python}
Nettoyage d'exports, saisonnalité, segmentation et prévision des ventes.

{% include feature_row id="projets_python" %}

## <i class="fas fa-file-excel"></i> Excel avancé {#excel}
Suivi de stocks d'entrepôt, données transport, outil DRP.

{% include feature_row id="projets_excel" %}
