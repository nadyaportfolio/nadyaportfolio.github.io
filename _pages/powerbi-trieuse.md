---
title: "Sorties, retours et investissement dans une trieuse"
permalink: /projets/trieuse/
layout: single
author_profile: false
classes: wide
---

<style>
.pbi-intro { color: #5a6270; margin-bottom: 1.2em; }
.pbi-onglets { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.5em; margin-bottom: 0.8em; }
.pbi-onglet {
  border: 2px solid #1B2E4B; border-radius: 8px; background: #fff; color: #1B2E4B;
  font: inherit; font-size: 0.85rem; font-weight: 700; letter-spacing: 0.04em;
  padding: 0.55em 0.2em; cursor: pointer; transition: background 0.15s, color 0.15s;
}
.pbi-onglet:hover { background: #eef2f6; }
.pbi-onglet[aria-selected="true"] { background: #1B2E4B; color: #fff; }
.pbi-ecran {
  position: relative; border-radius: 6px; overflow: hidden;
  box-shadow: 0 2px 12px rgba(27, 46, 75, 0.18); background: #1F2A58; line-height: 0;
}
.pbi-ecran img { width: 100%; height: auto; display: block; }
.pbi-zone { position: absolute; display: block; border-radius: 10px; }
.pbi-zone:hover, .pbi-zone:focus-visible { outline: 3px solid #B8872A; outline-offset: -3px; }
.pbi-legende { margin-top: 0.9em; color: #1B2E4B; font-size: 0.95rem; min-height: 3em; }
.pbi-aide { color: #8a93a3; font-size: 0.8rem; margin-top: 0.3em; }
.pbi-fin { margin-top: 2em; padding: 1em 1.2em; border-left: 6px solid #B8872A; background: #f5f7fa; border-radius: 4px; }
@media (max-width: 600px) { .pbi-onglet { font-size: 0.7rem; letter-spacing: 0; } }
</style>

<p class="pbi-intro"><i class="fas fa-chart-bar"></i> Power BI · Des articles sortent et reviennent plusieurs fois par jour. Faut-il investir dans une trieuse ? Parcourez le tableau de bord comme dans l'application.</p>

<div class="pbi-onglets" role="tablist" aria-label="Pages du tableau de bord">
  <button class="pbi-onglet" role="tab" data-page="accueil" aria-selected="true">ACCUEIL</button>
  <button class="pbi-onglet" role="tab" data-page="sorties" aria-selected="false">SORTIES</button>
  <button class="pbi-onglet" role="tab" data-page="retours" aria-selected="false">RETOURS</button>
  <button class="pbi-onglet" role="tab" data-page="trieuse" aria-selected="false">TRIEUSE</button>
</div>

<div class="pbi-ecran" role="tabpanel">
  <img id="pbi-image" src="/assets/images/trieuse/accueil.webp" width="1600" height="896" alt="">
  <div id="pbi-zones"></div>
</div>
<p class="pbi-legende" id="pbi-legende"></p>
<p class="pbi-aide">Cliquez sur les boutons du rapport ou sur les onglets ci-dessus. Captures du tableau de bord, mars 2017.</p>

<div class="pbi-fin">
<strong>Décision :</strong> les données justifient l'investissement. La trieuse couvre 81 % des flux, avec 8 834 emplacements sur 10 000.<br>
<a href="https://github.com/nadyaportfolio/powerbi-retours-produits-usine">Le fichier Power BI et la présentation sur GitHub →</a>
</div>

<script>
(function () {
  var PAGES = {
    accueil: {
      alt: "Page d'accueil du tableau de bord : la question posée et les boutons de navigation",
      legende: "La question : certains articles sortent et reviennent très souvent. Une trieuse ferait-elle gagner du temps en préparation et en retours ?",
      zones: [
        ["accueil", 51.3, 20.6, 46.8, 17.2], ["sorties", 51.3, 40.4, 46.8, 16.8],
        ["retours", 51.3, 60.0, 46.8, 16.8], ["trieuse", 51.3, 79.5, 46.8, 16.7]
      ]
    },
    sorties: {
      alt: "Page Sorties : 1 619 532 sorties, évolution par date et répartition ABC",
      legende: "1 619 532 sorties en mars. 25 % des articles représentent 80 % des sorties.",
      zones: "nav"
    },
    retours: {
      alt: "Page Retours : 112 570 retours, taux de retour de 6,95 % et répartition ABC",
      legende: "112 570 retours, soit un taux de retour de 6,95 %. 41 % des articles représentent 80 % des retours.",
      zones: "nav"
    },
    trieuse: {
      alt: "Page Trieuse : 8 834 emplacements sur 10 000 et 81 % de couverture des flux",
      legende: "La trieuse couvre 81 % des flux, avec 8 834 emplacements sur 10 000.",
      zones: "nav"
    }
  };
  var NAV = [["accueil", 0, 0, 24, 7], ["sorties", 25, 0, 24.5, 7], ["retours", 50.5, 0, 24.5, 7], ["trieuse", 76, 0, 24, 7]];
  var NOMS = { accueil: "Accueil", sorties: "Sorties", retours: "Retours", trieuse: "Trieuse" };

  var image = document.getElementById("pbi-image");
  var zones = document.getElementById("pbi-zones");
  var legende = document.getElementById("pbi-legende");
  var onglets = document.querySelectorAll(".pbi-onglet");

  // Précharge les 4 pages pour un changement instantané
  for (var nom in PAGES) { new Image().src = "/assets/images/trieuse/" + nom + ".webp"; }

  function afficher(nom) {
    var page = PAGES[nom];
    image.src = "/assets/images/trieuse/" + nom + ".webp";
    image.alt = page.alt;
    legende.textContent = page.legende;
    onglets.forEach(function (o) { o.setAttribute("aria-selected", o.dataset.page === nom ? "true" : "false"); });

    zones.innerHTML = "";
    var liste = page.zones === "nav" ? NAV : page.zones;
    liste.forEach(function (z) {
      var a = document.createElement("a");
      a.href = "#" + z[0];
      a.className = "pbi-zone";
      a.setAttribute("aria-label", "Aller à la page " + NOMS[z[0]]);
      a.style.left = z[1] + "%"; a.style.top = z[2] + "%";
      a.style.width = z[3] + "%"; a.style.height = z[4] + "%";
      a.addEventListener("click", function (e) { e.preventDefault(); afficher(z[0]); });
      zones.appendChild(a);
    });
  }

  onglets.forEach(function (o) { o.addEventListener("click", function () { afficher(o.dataset.page); }); });
  afficher("accueil");
})();
</script>
