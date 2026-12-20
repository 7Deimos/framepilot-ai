# Studio : v1.8 maintenant, refonte des agents en v1.9, puis 2.0 (14 déc. 2026)

Le gros point prévu dans `claude/point-studio-v1.7-a-preparer.md`, fait le 14 déc. au soir à partir de la demande de Rafael `[R]` (14 déc., 23 h) : trier les nouvelles compos et les musiques de Marc, lire la synchro d'Alex, analyser les skills trouvés par Gemini, chercher d'autres skills (son, overlays, caméra 3D), écrire une seule fiche de règles, et préparer une refonte des agents de Valentin vers un studio de 30 à 40 agents, chacun sur une tâche, avant la 2.0. Statut de tout ce qui suit : `[H]` (proposé par Claude) sauf mention `[R]`.

## 1. Où on en est
- **Installé** : studio-rafael v1.5.1 (28 experts, 4 critiques), studio 3D v0.2.0, les 15 skills de Valentin. Les v1.5.2 et v1.5.3 de la feuille de route n'ont jamais été fabriquées ; il n'existe pas de v1.6 ni de v1.7.
- **Numéros proposés** : **v1.8** = ce point (fiche unique de règles, banques triées, 3 nouveaux experts, apports de Gemini) ; **v1.9** = refonte des agents (studio de Rafael + Valentin fusionnés, environ 36 skills d'une tâche chacun) ; **v2.0** = quand la v1.9 a passé 2 vrais tests (une vidéo facecam business et un motion de marque) à 8/10 ou plus.

## 2. Fait le 14 déc.
| Chantier | Résultat | Où |
|---|---|---|
| Nouvelles compos | 652 vues, 627 classées (NC001 à NC652), 25 écartées, nouveau type TRANSITION, colonne DA ; banque à 943 | `banque-compos-NC`, `CATALOGUE.csv`, `_planches\nouvelles compos NC\` |
| Musiques de Marc | 369 rangées par émotion (déplacées, sans doublon), 2 nouveaux dossiers (Épique empire, Combat épique), 11 doublons à supprimer, ~125 « à écouter » | `musiques-par-emotion`, `_CATALOGUE musiques de Marc triees par emotion.csv` |
| Synchro d'Alex | lue (12-14 déc.) ; à retenir partie 3 | serveur `/data/projet-visuals/` |
| Skills de Gemini | triés ; à prendre partie 4 | `Downloads\dossiers de skills trouvé by gemini\` |
| Fiche unique de règles | `claude/REGLES-STUDIO.md` (18 parties, contradictions en partie 17) | projet + PC |
| Nouveaux experts | `transitions`, `overlays-calques-effets`, `camera-3d-nuls` (proposés comme skills le 14 déc.) | cartes de skills |

## 3. Ce qu'Alex a fait (synchro du 12 au 14 déc.) et ce qu'on en garde
- **Il est passé de 46 à 17 agents le 14 déc.** (trop cher en jetons, entraînement de midi arrêté le 9 déc.). Chaque agent porte une « casquette » à la fois. **Leçon pour nous** : 30 à 40 *skills* d'une tâche chacun, oui ; mais chargés seulement à leur étape, dans une seule conversation, et seuls les critiques tournent en sous-agents. Sinon le coût explose.
- Sa **bibliothèque de compos** copiée sur la nôtre (329 compos motion, 65 en 3D) et une **extension Chrome maison « Pinterest vers compos »** qui range les épingles dans un dossier à trier : à lui demander, pour remplir notre banque sans captures d'écran.
- **Rendus AE par aerender, par morceaux, en basse priorité, refus sous 3 Go de RAM libre** : même méthode que notre rendu à côté du 11 déc.
- Ses règles Sphinx 24-25 : SFX et musique plus bas par défaut, **SFX d'une seconde au plus**, petits sous-titres gardés en plus des mots « wow ».
- Son skill `motion-regles-posts-rafael` résume tes posts publics (un mot surligné par phrase, test sans le son, 3-4 plans signature par chaîne, plan sans coupe 1-2 par vidéo, bruitages au keyframe puis en enlever) : repris dans `REGLES-STUDIO` (parties 12 et 13). Il te demande de corriger s'il a mal compris.
- Veille (`references/veille-ia-3d-motion/outils.md`) utile pour nous : banana3-25d-parallax (une image → parallaxe 2.5D en calques), HappyWan contre Seedance 2.5 (HappyWan meilleur en action et caméras folles, plans continus de 30 s), castless render (décor Blender + acteurs Seedance).

## 4. Skills de Gemini : ce qu'on prend, ce qu'on laisse
**À prendre (repris dans `REGLES-STUDIO` et dans les 3 nouveaux experts)**
- `gemini-code…430025` (fiche de contrôle) : garde-fous ExtendScript (undo group, calque vérifié, `matchName`), une scène = une précomp, transitions A (calque d'effets de 12 images à cheval sur la coupe), B (volet par cache), C (match cut), vérification image par image.
- `…472265` (overlays) : rôle de chaque overlay, modes de fusion, opacité 8-25 % devant un texte, sources dans l'ordre.
- `…513829` (caméra 3D) : caméra sur nuls, étagement en Z, respiration, profondeur de champ maîtrisée.
- `…877416` (dither) : le dither en touche rare sur un seul élément.
- `…272551` (mixage) : hiérarchie voix > SFX > musique, J-cuts et L-cuts, famille de sons cohérente.
- `…176408` (anti-IA) : courbes vives, décalages de 3 à 8 images, preuves concrètes à l'écran. **Sauf** « pas de fond sombre » qui va contre ta DA Louis Key (contradiction 4).
- `motion-design-with-claude-and-codex` / `aftereffects-motion` : **catalogue des effets avec leurs noms de script**, pièges d'ExtendScript (ES3), limites du connecteur (pas de Trim Paths ni de 3D par le connecteur : passer par .jsx). À copier dans le studio comme référence de `compositeur-motion`.
- `motion-graphics-skills` / `motion-effects` : 16 recettes « un objet qui devient un autre » (bouton → lecteur, barres → courbe, carte → fenêtre), « garder un fantôme de l'état de départ », « décaler d'un temps, pas tout ensemble ». Bonnes idées de transitions fluides.
- `motion-skills-master` / `animation-principles` : courbes dans l'éditeur de graphes, 12 principes.
- `color-grade-ai` : scripts qui mesurent et accordent l'étalonnage de deux plans (`match_grade.py`). À tester pour l'expert `etalonnage`.
- `dither-studio` : appli de dithering (Electron) avec palettes Lospec : fabriquer des textures et des plans en dither pour la DA dithering.
- `claude-animation-skills` : idées de DA (Kurzgesagt plat spatial, trait noir et blanc à la Dan Koe, low-poly PS1 avec dither, carte avec trajet, ligne minimaliste) pour les cartes de DA.
**Déjà couvert ou pas pour nous**
- `SKILL (6)` monteur générique, `story-animator`, `knowledge-easy`, `Motion-graphics-skill` (gros directeur en HTML) : déjà couvert par nos experts, et pensés pour Remotion / HTML.
- `cinematic-3d-video` (three.js) : on fait la 3D dans Blender.
- `SKILL (3)` son générique, `SKILL (4)` sons synthétisés par code : on garde tes vrais SFX.
- `SKILL (5)` Cinema 4D : pas installé. `SKILL (1)` et `(2)` dithered : système d'interface web, pas de la vidéo.

## 5. Skills et outils trouvés sur GitHub (à télécharger si tu es d'accord)
Rien n'est installé. Pour chacun : lire le SKILL.md avant, vérifier la licence (`boucle-amelioration`, partie 10).
| Domaine | Dépôt | Pourquoi |
|---|---|---|
| After Effects | `aedev-tools/adobe-agent-skills` (skill after-effects) | 27 domaines du script AE : calques, images clés, expressions, effets par matchName, nuls de contrôle |
| After Effects | `TerminalSkills/skills` (after-effects) | aerender, expressions, MOGRT |
| Principes | `dylantarre/animation-principles` (after-effects) | les 12 principes en expressions AE |
| Transitions | `tellahq/community-skills` (light-leak-transitions) | light leak et brûlure de pellicule calés sur la coupe |
| Transitions | `digitalsamba/claude-code-video-toolkit` | table des durées : coupe rapide 15-20 images, standard 30-45, dramatique 50-60, glitch 20-30, light leak 45-60 (à 30 i/s) |
| Transition fluide | `feitangyuan/onetake` | films sans coupe, une caméra continue d'une idée à la suivante |
| Son | `guia-matthieu/clawfu-skills` (sound-design-film) | méthode de Walter Murch pour le son de film |
| Son | `jarrodwatts/launch-film` (sound) | « les dix règles » du son d'un film de lancement |
| Son | `kmilo93sd/agent-video-editor` | jugement de montage + 128 sons CC0 |
| Son | `soundza/soundkit` | 250 SFX CC0 |
| Mixage | `audio-mixer` (jeremylongshore) | égaliseur, compression, ducking, cibles de loudness |
| Critique | `echris6/motion-video-kit` | boucle de critique indépendante, principes tirés de 28 films de lancement |
| Cartes | `iart-ai/map-animation-skills` | trajets, zoom sur un lieu, cartes animées |
| Documentaire | `sanskarprajapati/parallax-doc` | plans 2.5D en calques, texte tapé avec un mot rouge, look pellicule |
Aussi déjà dans tes skills : `remotion:remotion-maps` (cartes animées en code).

**Outils pour monter le niveau du motion** (à vérifier, prix compris, avant d'acheter) :
- **Cartes du monde** : données Natural Earth (domaine public) en SVG, importées dans After Effects en calques de forme ; ou le plugin GEOlayers (payant) ; ou `remotion-maps`.
- **Gratuits Video Copilot** : Saber (traits de lumière), Orb (sphères 3D), Sure Target (caméra qui vise des calques) : utiles pour la caméra 3D et la lumière.
- **FX Console** : l'installeur est déjà dans tes Téléchargements.
- **Pexels / Pixabay** : vrais plans libres, en plus d'Artlist.
- **Extension « Pinterest vers compos »** d'Alex : à lui demander.

## 6. Le studio de la v1.9 : un agent par tâche
Principe : **un skill = une étape = une tâche**, réécrit en entier (rôle, déroulé, contrôles, pièges), **sans couches « Ajouts de la v1.x »** ; toutes les règles renvoient à `REGLES-STUDIO`. Les 15 skills de Valentin fusionnent dans le studio (ses DA de clients Axel, Valentin et K&A sont archivées). Environ 36 skills, plus 4 critiques.
| Étape | Agents (nouveau en gras) | Vient de |
|---|---|---|
| Direction | directeur-studio, gardien-regles, greffier-retours, architecte-regles, analyste-bilan | studio |
| Préparation | recit-montage, **structure-hook** (hook, rythme, proportions), concept-da, **bibliothecaire-compos** (choisit dans les 943), documentaliste-plans, plans-ia (5 % au plus) | studio + Valentin (images-archives, storyboard) |
| Montage | **derush** (dérush seul), montage-rafael (placement), **zooms-visage**, **pose-plans** (pose, rapport de pixels, mouvement), **transitions**, etalonnage | studio + Valentin (montage, zooms, broll client et stock) |
| Motion | compositeur-motion, animateur-motion, **camera-3d-nuls**, **overlays-calques-effets**, habillage-textes, motion-donnees (dont cartes), motion-marque, lumiere-couleur, **cartes-da** (Louis Key, cartoon, pixel art, dithering, intro podcast, illustration, gravure, pub en verre) | studio + Valentin (motion, titres) |
| Textes | sous-titres-calage, sous-titres-design | studio |
| Son | **sfx-hook**, **sfx-motion**, **musique** (choix par émotion, nouvelle carte), **mixeur** (voix d'abord, niveaux, reverb), **voix** (brute contre traitée) | studio + Valentin (sfx intro, sfx corps, musique) |
| Contrôle | controle-technique (porte de sortie qui bloque), critique-qualite + 4 critiques, eclaireur-techniques | studio |
| Formats | interview-marque, motion-une-phrase | studio |
Le studio 3D (9 agents) reste à part.

## 7. Le processus : celui de Rafael (15 déc.)
Rafael a donné son process le 15 déc. à 0 h 14 `[R]`. Il est écrit dans `REGLES-STUDIO`, partie 2, avec l'expert à charger à chaque étape : c'est la v1.8.1, en place dès la prochaine conversation. Ordre : rushs + mixage de base de la voix + étalonnage → dérush → histoire → **musique, qui dicte les coupes** → SFX des passages de musique → compositions → **pause : Rafael valide les compos** → animations (transitions motion à motion comprises) → plans d'illustration (YouTube, Artlist, Higgsfield) → textes → zooms → transitions brutes → fin du mixage (reverb, écho) → tous les autres SFX → écoute et corrections → livraison.

**La v1.9 range les experts dans cet ordre**, un par étape. À créer ou fusionner :
- `preparation-rushs` : pose, mixage de base de la voix avec le rack d'effets d'Audition de Rafael, étalonnage du facecam, transcription ;
- `musique-coupes` : choix par émotion (Claude choisit parmi 2-3 propositions) et coupes calées sur la musique (fusion de `musique-format-long`, du choix de `mixeur-musique` et du rythme de `montage-rafael`) ;
- `sfx-passages-musique` : riser, swoosh, impact entre deux musiques, rien d'autre ;
- `zooms-visage` (fusion des zooms de Valentin et des nôtres) ; `transitions` (fait le 14 déc.) ;
- `mixeur-final` : reverb, écho, delay dans le détail ; `sfx-final` : ambiances, clics, risers, éléments.
**Contrôles** : un script à chaque étape ; un critique neuf à 3 moments (musique et coupes, compositions, animations) puis le final.

## 8. Décisions
**Prises par Rafael le 14 déc. à minuit** `[R]` : le flash blanc Louis Key compte dans les 1-2 transitions par minute ; pas besoin de demander avant un plan IA (sous 5 %) ; les instructions du projet lisent `REGLES-STUDIO` au lieu des 12 fiches (texte donné dans la conversation, à coller par Rafael) ; refonte en 30-40 agents d'une tâche chacun, chargés seulement à leur étape, pour économiser crédits et temps ; réflexe banques (compos, musiques, SFX, textures) à chaque élément.

**La v1.8 est en place quand** : (1) Rafael a collé les nouvelles instructions ; (2) il a enregistré les 3 experts proposés (`transitions`, `overlays-calques-effets`, `camera-3d-nuls`). Le plugin studio-rafael v1.5.1 n'est pas réécrit en v1.8 : `REGLES-STUDIO` passe avant ses skills.

**Encore à décider** :
1. Quels dépôts GitHub et outils de la partie 5 tu télécharges.
2. Ordre : Brava d'abord (clients qui attendent), puis la v1.9 sur 2 ou 3 séances.
3. Les 2-3 points à changer sur Brava, pour finir l'épisode.