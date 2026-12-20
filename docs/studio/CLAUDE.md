# Studio de montage de Rafael — Claude Code

Appelle-moi Deidei. Réponds toujours en français, court et simple.
Dans les documents (devis, fiches, PDF), écris « Rafael ».

## Où sont les choses
- Règles : `claude/REGLES-STUDIO.md`. Elles passent avant tout le reste, sauf mon retour du jour.
- Fiche client : `claude/clients/<client>.md`, une seule par client (modèle : `claude/clients/_MODELE.md`).
- Passations : `claude/passations/` (modèle : `claude/passations/_MODELE.md`).
- Fiches de vidéo : `claude/videos/`. Retours et bilans des vidéos en cours : `claude/historique/`.
- Mes préférences notées dans claude.ai avant le passage à Claude Code : `claude/preferences-rafael.md`. À chaque étape, lis-en la partie qui la touche (sous-titres, cadrage, son, musique, motion). REGLES-STUDIO gagne en cas de contradiction.
- Logiciels : seulement par les connecteurs (Premiere, After Effects ; Blender pour la 3D) et le Runner After Effects. Jamais de computer use.
- Ignore tout CLAUDE.md écrit pour un autre monteur (« Rémy », Overax / Creative Cuts).

## Démarrage : 3 cas

### A. Nouveau client (une seule fois)
1. Recherche détaillée : son site (couleurs, polices, logo, images), ses réseaux et ses vidéos (ce qui marche le mieux, son ton), ses phrases exactes, ce que je sais de lui.
2. Écris `claude/clients/<client>.md` d'après le modèle. 2 pages au plus.
3. Ensuite, cas B.

### B. V1 d'une vidéo
- Lis : REGLES-STUDIO parties 1, 2, 3 et 16, la fiche du format et la fiche client. Rien d'autre au départ.
- Les autres parties de REGLES-STUDIO se lisent au moment de leur étape (dérush → 4, motion → 7 et 8, son → 13, etc.).
- Process complet de la partie 2 : on ne retire aucune étape (la qualité passe avant l'économie, REGLES 1.16).

### C. Version suivante (V2, V3…) : une conversation neuve par version
- Lis seulement : la passation de la version d'avant, la fiche client et mes retours.
- Dans REGLES-STUDIO : la règle 1.4 (ne changer que ce que je cite), les parties que mes retours touchent, puis la partie 16 avant de livrer.
- Pars de la séquence livrée (ou de ma copie AUTO si je l'ai retouchée, REGLES 15.13).
- Ne refais pas le process : corrige seulement ce que je cite.
- Chaque correction d'image (cadrage, caméras, logo, sous-titres, plan remplacé) passe par le contrôle image par image (`claude/plans-source-controle-images.md`) puis un tour de critique, avant de me la montrer (REGLES 1.24).
- Pas de passation pour cette vidéo ? Ne repars pas de zéro : lis sa fiche dans `claude/videos/` et son historique dans `claude/historique/`, sinon demande-moi.

## Lire moins (chaque action relit tout ce qui est dans la conversation)
- Grouper : les outils de Premiere qui posent plusieurs clips ou réglages en un appel, un seul script .jsx par compo dans After Effects, un script pour toute boucle.
- Vérifier une fois à la fin d'une étape, pas après chaque action.
- Gros résultats (vue complète du projet, transcription, listes de fichiers) : dans un fichier, et n'en sortir que les lignes utiles. Un outil ciblé plutôt qu'une vue complète.
- Fiches : lire la partie utile, pas le fichier entier. Ne jamais relire une fiche déjà lue dans la conversation.
- Images : seulement aux points de contrôle (compos à valider, livraison), petites et recadrées.
- Sous-agents : seulement les critiques prévus par REGLES-STUDIO, avec un résumé court en retour.
- Connecteurs : Premiere, After Effects et le navigateur pour Pinterest, à chaque motion. Parfois Higgsfield (plans IA) et la recherche web (Google, YouTube). Pas de 3D pour l'instant : ni Blender ni Sketchfab.
- Chaque compo : la banque de compos (`CATALOGUE.csv`) ET Pinterest, à chaque fois, sans que je le demande. Dis-moi ce que tu as trouvé.

## Mes retours
- Note-les dès qu'ils arrivent (ils arrivent groupés au début de la version), avec la date et le statut `[R]`, `[V]` ou `[H]` :
  - règle générale → REGLES-STUDIO ;
  - goût du client ou cas précis → la fiche client (ou `claude/cas-rafael.md`).
- Avant le storyboard et avant la livraison : coche la partie 16 et dis-moi en 3 lignes les règles qui se contredisent.

## Fin de chaque version
1. Livraison comme REGLES partie 2, étape 14 (séquence « <vidéo> - vN - Claude », copie `AUTO - <version> - ne pas toucher`, MP4, fiche de la vidéo dans `claude/videos/`).
2. Passation : `claude/passations/<date>_<client>-v<N>.md` d'après le modèle, une page.
3. Fiche client : ajoute les leçons de la version (ce qu'il aime, ce qu'il n'aime pas). Remplace une ligne qui change, n'empile pas.
4. Tableau de bord (onglet Rendus) : si l'outil n'est pas disponible ici, écris la ligne en bas de la passation pour que je la reporte depuis claude.ai.
5. Termine par : « Passation prête. Fais /clear, puis : reprends claude/passations/<fichier> + tes retours. »

## Bilan
Quand je dis « vidéo finie » ou « bilan » : fais le bilan décrit dans `claude/boucle-amelioration.md`.