# Plan d'ouverture : personne émue après la perte de son chien (à fournir)

Format : vertical 9:16, 1080×1920 (ou plus), 6 s minimum, sans audio nécessaire, visage dans le tiers central
(l'espace du bas est réservé aux sous-titres). Fichier : books/de-la-haut-chien/assets/scenes/hook-A.mp4

IMPORTANT — transparence : ce plan doit être présenté comme une mise en scène (acteur·rice ou image générée par IA),
jamais comme le témoignage d'une vraie lectrice. Mentionner « images générées par IA » dans la légende.

## Prompt (EN, pour Veo / Sora / Kling / Runway…)
Vertical 9:16 close-up, handheld smartphone style, a woman in her 40s sitting on a sofa in soft warm window light,
holding a worn dog leash in her hands, eyes glistening, a single tear rolling down her cheek, quiet grief, subtle
natural breathing, slight head movement, looks down at the leash then slowly toward camera. Cozy living room, shallow
depth of field, natural skin texture, no text, no logos, photorealistic, 8 seconds.

## Variantes
- Elle serre un collier de chien contre sa poitrine, regard vers la fenêtre.
- Mains seules sur un panier vide, une larme tombe sur la couverture (si pas de visage souhaité).
- Homme d'une cinquantaine d'années assis sur le seuil de la porte, la laisse à la main.

## Intégration
Copier le fichier puis : python3 scripts/build_props.py ... --hook-img books/de-la-haut-chien/assets/scenes/hook-A.mp4
(les .mp4/.mov/.webm sont lus en vidéo, les images en zoom lent)
