# GAYP Travel and Service — site vitrine (proposition)

## Arborescence
    source/build.py            contenus, composants, réglages (PROPOSAL, SITE_URL)
    src/style.css       design
    src/app.js          menu, formulaire, WhatsApp
    test.py             tests (Playwright)
    (les pages générées sont à la racine du dépôt)
      index.html  a-propos.html  services.html  destinations.html
      comment-ca-marche.html  contact.html  credits.html  404.html
      style.css  app.js  favicon.svg  robots.txt

Reconstruire : `python3 source/build.py`. Tester : `python3 source/test.py`.

## Déploiement
- GitHub Pages : créer un dépôt, envoyer le CONTENU de `dist/` à la racine, puis Settings > Pages > Deploy from a branch > main / root.
- Netlify : glisser le dossier `dist/` sur app.netlify.com/drop.

## À valider avec l'agence avant publication officielle
- Accord pour publier sous son nom.
- Adresse, numéro, e-mail, textes (mission, vision, engagements).
- Liens exacts des réseaux sociaux (non inventés, donc absents).
- Logo officiel (le symbole actuel est provisoire).
- Photos : auteur et licence sur chaque page Wikimedia (lien dans credits.html) ; idéalement les copier dans le site et les compresser.
- Ensuite : PROPOSAL=False et SITE_URL dans build.py, puis ajouter un sitemap.
