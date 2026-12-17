# Structure du projet

```
okudesk-laser-web-app/
├── backend/                   # Flask : API + moteur G-code, sert aussi frontend/
│   ├── app.py                 # routes, config (/api/config), version de l'app
│   ├── gcode_service.py       # moteur SVG → G-code (vecteur et raster), taille du plateau
│   ├── inkex_wrapper.py       # utilitaires hérités des extensions Inkscape
│   ├── config.py
│   ├── requirements.txt
│   └── tests/                 # suite pytest + fixtures (SVG et .gco de référence)
│       └── benchmark_toolpath.py   # trajet à vide / distance de coupe avant-après
├── frontend/                  # interface web, JS classique sans build
│   ├── index.html · style.css · app.js
│   ├── svg-parser.js          # SVG → jobs par couleur
│   ├── gcode-generator.js     # sert seulement à l'estimation de durée
│   ├── toolpath-preview.js    # rendu du G-code réellement émis
│   ├── raster.html            # mode raster (affiché dans un iframe)
│   └── fonts/                 # Inter et JetBrains Mono auto-hébergées
├── deploy/                    # instructions Docker + exemple de vhost nginx
├── Dockerfile · docker-compose.yml
├── start.sh                   # lancement en développement
├── pytest.ini
└── README.md · CREDITS.md · OPEN_SOURCE_RESEARCH.md · LICENSE
```

## À savoir

- Le G-code est toujours produit par le backend. `svg-parser.js` doit rester cohérent avec
  `gcode_service._element_color()` et `_extract_drawables()` : une couleur détectée côté
  navigateur mais pas côté serveur donne un job qui ne coupe rien.
- La taille du plateau (`BED_W_MM`, `BED_H_MM`) est définie dans `gcode_service.py` et servie à
  l'interface par `/api/config` ; `app.js` et `style.css` gardent 500 × 285 mm en repli.

## Navigation rapide

| Besoin | Chemin |
|---|---|
| Lancer l'application | `./start.sh`, ou `docker compose up -d --build` |
| Modifier le moteur G-code | `backend/gcode_service.py` |
| Modifier l'interface | `frontend/app.js`, `frontend/style.css` |
| Lancer les tests | `python -m pytest` depuis la racine |
| Mesurer l'optimisation | `backend/tests/benchmark_toolpath.py` |
