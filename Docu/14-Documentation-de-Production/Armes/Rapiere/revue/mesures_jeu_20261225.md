# Mesures en jeu (Roblox Studio, Play, rapière en main) — 25/12/2026

Outil : à chaque image rendue (60 img/s), pointe réelle de la lame (Handle +3,28 studs en Y) dans le repère du HumanoidRootPart.
« Saut » = déplacement de la pointe > 0,5 stud en une image ET > 2,5 fois l'image d'avant (vrai à-coup, pas un geste rapide qui accélère).
30 img/s = même mesure en ne gardant qu'une image sur deux (seuil 1,0 stud).
Distance lame-corps = distance mini entre le segment de lame (0,9 → 3,28 studs) et les boîtes des jambes, buste, tête, bras gauche.

| Situation | Sauts 60 img/s | Sauts 30 img/s | Lame-corps mini | Pointe-sol mini | Remarques |
| --- | --- | --- | --- | --- | --- |
| Marche → course (Maj) → freinage, avant correctif | 1 (départ de marche, 0,51) | — | 1,42 | > 0 | à-coup venu du bassin : sortie de la posture de profil à vitesse exponentielle (5,6° en 1 image) |
| Marche → course → freinage, après correctif `holdLegsDoux` | 0 | 0 | 1,45 | 3,38 | bassin : rampe lissée 2 à 3°/img au départ ; oscillation de course ±13° (cycle de course normal) |
| Accroupi (C) avant / arrière / gauche / droite | 2 | — | 0,96 | 1,51 | les 2 sauts : à l'inversion de direction, le buste tourne de 20° en 1 image ; même mesure SANS arme : identique → vient du système de marche, pas de la rapière |
| Accroupi un seul sens depuis l'arrêt | 0 | 0 | 1,06 | 1,67 | |
| Freinage / arrêt | 0 | 0 | — | — | les pieds glissent ~1,1 stud (max 0,22 stud/img) pendant que les jambes reprennent la posture de profil (fondu, pas de pas de replacement) |
| Fente profonde (deux clics) depuis la garde | 1 (départ de la fente 0,84 : accélération voulue) | 1 | 1,45 | 3,48 | portée de la pointe 7,2 studs devant le centre du perso (élan compris) |
| Fente profonde depuis le repos, avant correctif | 1 vrai saut de 1,67 stud (pose de garde imposée à la 1re image) | | | | |
| Fente profonde depuis le repos, après correctif (départ de la pose affichée) | 0 vrai saut (reste : départ de la fente 0,84) | | 1,45 | 3,66 | |
| 3 coups légers enchaînés en garde | 3 (départ de chaque estoc : 0,59–0,62, après un ralenti de fin d'armement) | 2 | 1,44 | 3,75 | vitesse de pointe max ≈ 37 studs/s |
| Coup + feinte T + brise-garde F + pas de côté Ctrl | 1 (départ d'estoc) | 0 | 1,39 | 3,88 | console sans erreur |

Console : aucune erreur pendant tous les tests.
Captures Studio : studio_garde_cam1.jpg (caméra du jeu, de dos), studio_garde_cam2.jpg (caméra 2, trois-quarts avant), studio_accroupi_cam2.jpg.
Planches Blender face / profil / dos de toutes les animations : /mnt/user-data/uploads/Anim_Rapiere/_cap/revue_*.png (ligne du haut = dos, milieu = profil, bas = face ; 6 images réparties sur le clip).
