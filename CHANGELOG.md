# Journal des modifications

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), versionnage [sémantique](https://semver.org/lang/fr/).

## 0.3.5 - 2026-12-17

### Modifié

- `conventions`, `nouvel-article` : garder les mots-clés sans page sur le wiki (pas de lien rouge à l'affichage, lien sémantique prêt pour une page future), même si `preview.py` les signale.
- `traduction` : un libellé resté en français dans une page traduite vient du modèle (`Translation for …`), pas de la page.

## 0.3.4 - 2026-12-16

### Ajouté

- `video-youtube` : géolocalisation des vidéos explicitement situées (`Département`, `Adresse` et désormais `Coordonnées GPS` du modèle Vidéo), avec les cas département seul et hors de France.
- `conventions` : script `commune.py` qui donne département, adresse et coordonnées GPS d'une commune française (geo.api.gouv.fr).

## 0.3.3 - 2026-12-04

### Ajouté

- `video-youtube` : champs `Département` et `Adresse` du modèle Vidéo (lieu de tournage), ajoutés au modèle et au formulaire sur le wiki.

## 0.3.2 - 2026-11-26

### Modifié

- `images` : les images de Wikimedia Commons s'affichent sans téléversement (InstantCommons).
- `conventions` : LinkTitles casse les noms de références (`<ref name="...">`) ; les vérifier après son passage.
- `graphiques` : gabarit de courbe de levée d'adventice (`type = Courbe de levée`).
- `traduction` : traduire tout le titre (y compris après « : »), liste d'homonymes mal traduits (Taille, Verse, Gel, Élevage…) et cible des liens = titre réel dans la langue cible, avec la syntaxe `[[pea]]s` pour les pluriels.

## 0.3.1 - 2026-11-24

### Ajouté

- Scripts d'installation : raccourci « Mettre à jour les skills » (`.bat` sous Windows, `.command` sous macOS, `.sh` sous Linux) dans le dossier de travail, qui relance la dernière version du script d'installation.
- `nouvel-article` : paramètres du modèle Contributeur et lien entre `Nom de l'agriculteur` et la page `Utilisateur:`.

### Modifié

- Scripts d'installation : si Claude Desktop est installé (Windows, macOS), le raccourci « Ouvrir Claude » lance `claude --desktop`, qui ouvre Claude Code dans l'application (sous Windows, directement `claude.exe`, sans fenêtre PowerShell).
- `images`, `conventions` : galeries entourées de `<noautolinks>`, LinkTitles posant sinon des liens dans les noms de fichiers.
- Tableaux (`conventions`, `tableau-depuis-image`) : classe par défaut `wikitable` seule ; `table-responsive` réservée aux tableaux de plus de 10 colonnes.

## 0.3.0 - 2026-11-24

### Ajouté

- `traduction` : script `verifier.py`, qui compare une page source et sa traduction (modèles, paramètres, valeurs protégées, fichiers, références, liens interlangues, espaces de noms, longueur) ou deux sous-pages JSON (structure, nombres, dates, couleurs, `id`).
- `traduction` : script `interlangues.py` (lecture seule), qui reconstitue toutes les versions linguistiques d'une page, signale conflits et liens vers des pages absentes, et prépare pour chaque page le wikitext corrigé à montrer en diff.
- `traduction` : référence `parametres-proteges.md` (paramètres dont la valeur ne se traduit pas, sous-pages JSON, pièges observés), reprise de l'outil `gpt_wiki_translator`.

### Modifié

- `traduction` : décision avant de traduire (déjà traduite, page cible existante à relier seulement, retraduction sous le titre existant), sous-pages JSON pour tout paramètre `json=`, vérification avant publication, liens interlangues propagés à toutes les versions, traduction vers plusieurs langues, wikis de développement.

## 0.2.4 - 2026-11-12

### Ajouté

- `install.ps1` : installe winget depuis GitHub (avec ses dépendances) quand il est absent, au lieu de s'arrêter.
- `install.ps1` : signale le Contrôle intelligent des applications de Windows 11, qui bloque les outils non signés, et explique comment le désactiver (choix définitif).
- Scripts d'installation : raccourci « Ouvrir Claude » dans le dossier de travail (Windows : `.lnk` qui lance Claude Code dans PowerShell ; macOS : `.command` ouvert par Terminal), pour lancer Claude Code depuis l'Explorateur ou le Finder.
- Scripts d'installation : à la fin, ouvrent le dossier de travail dans l'Explorateur, le Finder ou le gestionnaire de fichiers et expliquent les prochaines étapes (déposer les documents, lancer Claude, demander une page), au lieu de proposer de lancer Claude Code. Juste avant, si l'utilisateur n'est pas connecté au wiki, ils proposent de lancer `mediawiki login https://tripleperformance.fr`.

### Modifié

- Référence wikitext : format des numéros de téléphone (`+33 6 12 34 56 78`, sans le 0 initial).

## 0.2.3 - 2026-11-06

### Modifié

- `tableau-depuis-image` et référence wikitext : classes de mise en forme des tableaux (`table`, `table-striped`, `table-sm`, `table-responsive`, `small`). Par défaut `wikitable table-responsive`, les autres classes selon le besoin.

## 0.2.2 - 2026-11-02

### Corrigé

- `search.py` : sortie en UTF-8, pour que les accents restent intacts sous Windows.

### Modifié

- `video-youtube` : ne demande plus la licence de la vignette, le site étant sous CC-BY-SA 4.0.

## 0.2.1 - 2026-11-02

### Corrigé

- Skills : scripts cités par `${CLAUDE_SKILL_DIR}` et `${CLAUDE_PLUGIN_ROOT}`, pour que Claude n'ait plus à les chercher dans le cache du plugin ; `validate_skills.py` refuse les anciennes étiquettes.
- Windows : consigne d'utiliser `python` ou `py`, car `python3` ouvre le raccourci du Microsoft Store.

### Modifié

- `install.sh`, `install.ps1` : autorisent la lecture du cache du plugin depuis le dossier de travail.
- `install.sh`, `install.ps1` : proposent de lancer Claude Code à chaque lancement sans vérification seule, pas seulement à la première installation.
- README : badge de la CI.
- `install.sh`, `install.ps1` : proposent de lancer Claude Code dans le dossier de travail à la fin de la première installation (même terminal sous Linux et macOS, nouvelle fenêtre sous Windows).

## 0.2.0 - 2026-11-02

### Modifié

- `install.sh`, `install.ps1` : créent un `CLAUDE.md` dans le dossier de travail, sans jamais l'écraser.
- `install.sh`, `install.ps1` : affichent les premiers pas après l'installation des skills.
- `CLAUDE.md`, `CONTRIBUTING.md` : toute fusion sur `main` qui modifie `skills/` change la version du plugin.
- `install.sh`, `install.ps1` : créent un dossier de travail, y installent les skills (portée locale), signalent une mise à jour avec la vérification et l'appliquent quand on relance l'installation.
- `install.sh` : fonctionne sans clone du dépôt ; README et skills renvoient à la commande directe.
- README : installation Windows par lancement direct du script, sans clone du dépôt.
- `install.ps1` et CI : passage de Python 3.12 à 3.14.
- `install.sh`, `install.ps1` : indiquent si l'utilisateur est connecté au wiki français, sans influencer le code de sortie.
- `install.sh`, `install.ps1` : vérifient et installent Claude Code (installeur officiel ou `winget`) ; README mis à jour.
- `install.ps1` : recharge le PATH depuis le registre pendant l'installation (`openpyxl` s'installe dès le premier passage, `-Check` fonctionne dans un terminal déjà ouvert), ne réinstalle pas une dépendance déjà présente (Deno) et vérifie les outils à la fin.
- `install.ps1` : encodé en UTF-8 avec BOM pour Windows PowerShell 5.1 (erreur de syntaxe au lancement), et plus d'arrêt du script quand `openpyxl` est absent. `validate_skills.py` vérifie ce BOM.
- `nouvel-article` : modèle Portrait de ferme — `Organisme` renvoie à une page `Structure:`, valeurs attendues de `pH`, lien `Utilisateur:` créé par `Nom de l'agriculteur`.
- `conventions` : LinkTitles n'est relancé qu'après une création ou une modification qui ajoute ou réécrit du texte, pas après l'ajout d'une image ou d'un graphique, une correction de paramètre ou de lien, ni un renommage.
- `conventions` : LinkTitles n'est relancé qu'après un ajout ou une réécriture de texte, pas pour une image, un graphique ou une correction.
- `conventions` : balise `<noautolinks>` pour empêcher LinkTitles de reposer un lien retiré.
- `graphique-depuis-image` se limite à la lecture de l'image et confie le JSON, la sous-page et la publication à la skill `graphiques` ; sa référence ECharts y est déplacée. `conventions`, `traduction` et `article-depuis-pdf` renvoient vers `graphiques`.
- Les skills n'écrivent plus de liens internes elles-mêmes : après publication, elles appellent l'API `linktitles` (extension LinkTitles) via `mediawiki api`, puis montrent les liens ajoutés (`diff -u`). Nouvelle étape 9 des règles de publication dans `conventions`.

### Ajouté

- `nouvel-article/references/modeles.md`, `images` : modèle `ITK` (itinéraire technique d'une culture, dans une ferme ou un cahier des charges), paramètres, image par défaut et pièges ; `conventions/references/titres.md` : titre « ITK <culture> à la <ferme> » ou « ITK <culture> en <cahier des charges> ».
- `graphiques` : dans un assolement, une couleur distincte par culture (cohérente avec la rotation de la page), et non la seule couleur du groupe.
- Skill `graphiques` : graphiques stockés en sous-pages JSON (`<Page>/<Nom>.json`, modèle de contenu `json`) et appelés par `{{Graphique Triple Performance}}` ; gabarits ECharts (assolement, barres, radar, ombrothermique, camembert), schéma des rotations et itinéraires techniques TIKA (frise ou donut, interventions), graphiques en ligne et à paramètres. Script `graphique.py` : `verifie` (format et cohérence des dates), `apercu` (page HTML rendue comme sur le wiki), `liste` (graphiques d'une page et état de leurs sous-pages).
- `images` : diagnostic et correction des photos affichées couchées (balise EXIF `Orientation` conservée dans les miniatures du wiki).
- `conventions` : après LinkTitles, proposer `__NOAUTOLINKTARGET__` sur les pages cibles homonymes (vérifiable via `prop=pageprops`).
- `video-youtube` : le champ `Programme` prend le titre exact de la page du projet (`NBSOIL Knowledge Marketplace`, pas la redirection `NBSOIL`).
- `nouvel-article/references/modeles.md` : formulaire associé et pièges de chaque modèle de `Catégorie:Modèles de catégories` ; les paramètres se lisent dans la TemplateData du modèle (API `action=templatedata`).
- `conventions/references/titres.md` : règles de choix du titre par type de page (retour d'expérience, portrait de ferme, fiche technique, concept, livre, vidéo), appliquées par `nouvel-article`, `article-depuis-pdf` et `traduction`.
- Skill `images` : nommage explicite, photos en JPEG de 1000 px de large, PNG conservé pour schémas, tableaux et logos, choix de l'image d'illustration selon le modèle (partage OpenGraph), images dans le corps (vignette, centrée, galerie), proposition de conversion des tableaux et graphiques. Script `analyse_images.py`.
- Paragraphe introductif obligatoire avant le premier titre (sauf pages Vidéo) : il sert de description OpenGraph via l'extension Description2, tronquée vers 300 caractères.
- Skill `video-youtube` : import d'une vidéo YouTube (modèle Vidéo, vignette `thumbnail_youtube_<id>.jpg`, transcription brute, article mis en forme), avec le script `youtube.py`, qui vérifie d'abord par Semantic MediaWiki (`A une URL de vidéo`) que la vidéo n'est pas déjà sur le wiki.
- yt-dlp et Deno ajoutés aux outils installés (exécutable officiel de yt-dlp sous Linux, Homebrew sur macOS, winget sous Windows).
- `search.py --exists` : vérifie en une requête l'existence d'une liste de titres, redirections comprises.
- `search.py --langlinks` : liste les liens interlangues d'une ou plusieurs pages.
- Skill `traduction` : liaison réciproque des versions par liens interlangues (`[[en:...]]` / `[[fr:...]]`).
- `conventions/scripts/preview.py` : rendu d'un wikitext par l'API sans enregistrement, avec détection des erreurs de références, de modèles et des liens rouges. Étape ajoutée aux règles de publication.
- openpyxl ajouté aux outils installés (paquet système, ou pip `--user` sur macOS et Windows), pour lire les fichiers Excel.

## 0.1.0 - 2026-10-27

### Ajouté

- Structure du dépôt en plugin Claude Code avec marketplace.
- Scripts d'installation des outils pour Linux, macOS, WSL (`install.sh`) et Windows (`install.ps1`).
- Skills initiales : `conventions`, `recherche`, `nouvel-article`, `article-depuis-pdf`, `traduction`, `tableau-depuis-image`, `graphique-depuis-image`.
- Validation des skills (`scripts/validate_skills.py`) et intégration continue GitHub Actions.
