# Production report — vidéo promo « De là-haut, je t'écris » (Shorts/TikTok/Reels)
- Format : 1080×1920, 30 fps, 44 s, H.264 (+ AAC quand la voix est ajoutée). Montage ffmpeg (render.py), pas Remotion : aucun projet Remotion n'existait, ffmpeg est déjà validé dans ce dépôt.
- Voix off : ElevenLabs, voix « Hélène – Graceful and Soothing » (LsFknTeO2wkC5C1tvgl5), modèle eleven_v4, script exact fourni, 38,3 s, 639 crédits. **Générée mais NON téléchargée** : le téléchargement (elevenlabsusercontent.com) a été refusé par le système de permissions de la session. Récupérer le MP3 depuis le flow ElevenLabs et le placer dans assets/voiceover.mp3, puis `python3 render.py`.
- Sous-titres : subtitles.srt, synchronisés sur les horodatages mot à mot ElevenLabs (inclus dans la vidéo).
- Visuels : images IA de la banque du projet (photo_07, 03, 12, 05, 22, 02). **Écarts avec le storyboard** : pas de chiot, pas de scène « porte d'entrée », pas de lit vide sous la pluie (non générés : aucun service image configuré). Les chiens ne sont pas tous exactement identiques.
- Couverture finale : fichier original fourni (assets/book-front.jpg, 971×1500, non modifié). NB : le prompt indiquait la face avant comme 2e image ; en réalité c'est la 1re (celle avec le titre).
- Musique : aucune fournie (à ajouter dans l'app TikTok/CapCut, musique libre de droits).
- Divulguer l'usage d'IA (images + voix) selon les règles de chaque plateforme.
