#!/usr/bin/env python3
"""
Générateur d'images treemap style Tradle (OEC) pour le quiz.
Produit des fichiers HTML + PNG haute résolution (1600x1000) dans ./images/.
"""

import html
import os
import subprocess
import tempfile
from pathlib import Path

BASE_DIR = Path("/Users/matthieugd/Sources/tradle")
IMG_DIR = BASE_DIR / "images"
IMG_DIR.mkdir(parents=True, exist_ok=True)

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# Palette officielle inspirée de l'OEC (Observatory of Economic Complexity)
CATEGORY_COLORS = {
    "minerals":   ("#9E4B32", "Produits minéraux"),
    "machinery":  ("#2B7CB3", "Machines & Électronique"),
    "transport":  ("#7B4B9E", "Matériel de transport"),
    "chemicals":  ("#C74272", "Chimie & Pharmacie"),
    "precious":   ("#C9971A", "Métaux précieux & Pierres"),
    "vegetable":  ("#569636", "Produits végétaux"),
    "animal":     ("#D9822B", "Produits animaux"),
    "food":       ("#2F8A6E", "Agroalimentaire & Boissons"),
    "metals":     ("#677788", "Métaux communs"),
    "plastics":   ("#9E5384", "Plastiques & Caoutchouc"),
    "wood":       ("#8E6138", "Bois & Papier"),
    "precision":  ("#256B7A", "Instruments & Horlogerie"),
    "textiles":   ("#4B7A5A", "Textiles & Luxe"),
    "other":      ("#7A7F85", "Autres"),
}

COUNTRIES = [
    {
        "filename": "exemple_1_france.png",
        "title": "EXEMPLE 1 — FRANCE 🇫🇷",
        "subtitle": "Exportations de marchandises (2024)",
        "total": "636 Md$",
        "is_example": True,
        "categories": [
            ("chemicals", [
                ("Médicaments emballés", 4.8),
                ("Parfums & cosmétiques", 3.4),
                ("Chimie organique", 2.8),
                ("Vaccins & sérums", 2.5),
                ("Huiles essentielles", 1.5),
                ("Autres chimie", 5.5),
            ]),
            ("transport", [
                ("Avions & hélicoptères", 5.8),
                ("Voitures", 4.2),
                ("Pièces automobiles", 2.6),
                ("Navires & bateaux", 1.5),
                ("Véhicules utilitaires", 1.4),
                ("Autres transports", 4.0),
            ]),
            ("machinery", [
                ("Machines industrielles", 3.8),
                ("Turbines à gaz", 3.5),
                ("Appareils électriques", 2.5),
                ("Circuits intégrés", 2.1),
                ("Ordinateurs", 1.8),
                ("Autres machines", 4.8),
            ]),
            ("food", [
                ("Vins", 2.2),
                ("Spiritueux", 1.4),
                ("Boulangerie", 1.1),
                ("Autres agroalim.", 4.8),
            ]),
            ("metals", [
                ("Fer & acier", 3.4),
                ("Aluminium", 1.8),
                ("Autres métaux", 1.3),
            ]),
            ("plastics", [
                ("Plastiques", 3.8),
                ("Caoutchouc & pneus", 1.7),
            ]),
            ("vegetable", [
                ("Blé & céréales", 2.2),
                ("Autres végétaux", 2.3),
            ]),
            ("textiles", [
                ("Maroquinerie", 2.5),
                ("Vêtements", 2.0),
            ]),
            ("precision", [
                ("Instruments médicaux", 2.3),
                ("Optique & mesure", 1.7),
            ]),
            ("animal", [
                ("Fromages & lait", 2.1),
                ("Viandes", 1.4),
            ]),
            ("minerals", [
                ("Pétrole raffiné & élec.", 3.5),
            ]),
        ],
    },
    {
        "filename": "exemple_2_canada.png",
        "title": "EXEMPLE 2 — CANADA 🇨🇦",
        "subtitle": "Exportations de marchandises (2024)",
        "total": "570 Md$",
        "is_example": True,
        "categories": [
            ("minerals", [
                ("Pétrole brut", 20.5),
                ("Gaz de pétrole", 3.4),
                ("Pétrole raffiné", 2.8),
                ("Charbon & minerais", 2.8),
            ]),
            ("transport", [
                ("Voitures", 6.2),
                ("Pièces automobiles", 3.2),
                ("Avions & hélicoptères", 2.4),
                ("Camions", 1.8),
                ("Autres transports", 1.4),
            ]),
            ("machinery", [
                ("Machines industrielles", 4.2),
                ("Appareils électriques", 3.2),
                ("Turbines à gaz", 2.1),
                ("Ordinateurs", 1.5),
                ("Autres machines", 2.0),
            ]),
            ("precious", [
                ("Or", 6.5),
                ("Diamants & argent", 1.0),
            ]),
            ("chemicals", [
                ("Engrais potassiques", 2.4),
                ("Médicaments", 1.9),
                ("Autres chimie", 2.7),
            ]),
            ("metals", [
                ("Aluminium brut", 2.8),
                ("Fer & acier", 2.4),
                ("Cuivre & nickel", 1.8),
            ]),
            ("vegetable", [
                ("Blé", 2.1),
                ("Colza (Canola)", 1.7),
                ("Autres végétaux", 1.7),
            ]),
            ("wood", [
                ("Bois scié", 2.2),
                ("Pâte à papier", 1.5),
                ("Papier & carton", 1.3),
            ]),
            ("plastics", [
                ("Plastiques", 2.8),
                ("Caoutchouc", 1.2),
            ]),
            ("animal", [
                ("Porc & bœuf", 1.8),
                ("Poissons & crustacés", 1.3),
            ]),
            ("food", [
                ("Produits alimentaires", 1.4),
            ]),
            ("precision", [
                ("Instruments & divers", 2.0),
            ]),
        ],
    },
    # --- 5 PAYS MYSTÈRES ---
    # Pays 1 : Japon
    {
        "filename": "pays_1.png",
        "title": "PAYS MYSTÈRE #1",
        "subtitle": "Exportations de marchandises (2024)",
        "total": "739 Md$",
        "is_example": False,
        "categories": [
            ("machinery", [
                ("Machines industrielles", 7.5),
                ("Circuits intégrés", 5.6),
                ("Appareils électriques", 4.8),
                ("Machines semi-conducteurs", 4.4),
                ("Composants électroniques", 4.2),
                ("Turbines & moteurs", 2.8),
                ("Imprimantes & bureau", 2.2),
                ("Autres machines", 6.0),
            ]),
            ("transport", [
                ("Voitures", 15.4),
                ("Pièces automobiles", 4.1),
                ("Navires & cargos", 2.1),
                ("Camions & utilitaires", 1.8),
                ("Motos", 1.6),
            ]),
            ("chemicals", [
                ("Chimie organique", 3.5),
                ("Chimie de spécialité", 2.5),
                ("Médicaments", 1.8),
                ("Autres chimie", 2.7),
            ]),
            ("metals", [
                ("Acier laminé", 4.5),
                ("Fer & acier", 2.3),
                ("Cuivre & métaux", 2.2),
            ]),
            ("precision", [
                ("Optique & médical", 3.5),
                ("Appareils de mesure", 3.0),
            ]),
            ("plastics", [
                ("Polymères & plastiques", 3.6),
                ("Pneus & caoutchouc", 1.9),
            ]),
            ("minerals", [
                ("Pétrole raffiné", 2.5),
            ]),
            ("precious", [
                ("Or & métaux précieux", 2.0),
            ]),
            ("other", [
                ("Divers", 1.5),
            ]),
        ],
    },
    # Pays 2 : Brésil
    {
        "filename": "pays_2.png",
        "title": "PAYS MYSTÈRE #2",
        "subtitle": "Exportations de marchandises (2024)",
        "total": "354 Md$",
        "is_example": False,
        "categories": [
            ("minerals", [
                ("Pétrole brut", 12.8),
                ("Minerai de fer", 9.2),
                ("Pétrole raffiné", 2.3),
                ("Minerai de cuivre & autres", 2.2),
            ]),
            ("vegetable", [
                ("Fèves de soja", 13.8),
                ("Maïs", 3.4),
                ("Café", 2.8),
                ("Coton brut", 1.4),
                ("Fruits & noix", 1.1),
                ("Autres végétaux", 3.0),
            ]),
            ("food", [
                ("Sucre brut", 4.8),
                ("Tourteaux de soja", 3.3),
                ("Jus d'orange", 1.0),
                ("Tabac & agroalim.", 3.4),
            ]),
            ("animal", [
                ("Bœuf congelé", 3.6),
                ("Volaille", 2.9),
                ("Viande porcine", 1.5),
            ]),
            ("machinery", [
                ("Machines industrielles", 3.8),
                ("Appareils électriques", 3.2),
            ]),
            ("transport", [
                ("Avions & hélicoptères", 1.8),
                ("Voitures", 1.7),
                ("Pièces automobiles", 1.5),
                ("Utilitaires", 1.5),
            ]),
            ("metals", [
                ("Fer & fonte", 3.2),
                ("Aluminium & alliages", 2.8),
            ]),
            ("wood", [
                ("Pâte de bois (cellulose)", 3.1),
                ("Bois & papier", 1.4),
            ]),
            ("chemicals", [
                ("Chimie & plastiques", 3.5),
            ]),
        ],
    },
    # Pays 3 : Côte d'Ivoire
    {
        "filename": "pays_3.png",
        "title": "PAYS MYSTÈRE #3",
        "subtitle": "Exportations de marchandises (2024)",
        "total": "25,6 Md$",
        "is_example": False,
        "categories": [
            ("vegetable", [
                ("Fèves de cacao", 19.0),
                ("Noix de cajou & coco", 5.8),
                ("Bananes", 1.8),
                ("Café & autres fruits", 4.9),
            ]),
            ("precious", [
                ("Or", 22.8),
            ]),
            ("food", [
                ("Pâte de cacao", 8.1),
                ("Beurre de cacao", 4.5),
                ("Poudre de cacao", 1.8),
                ("Conserves de poisson", 1.1),
            ]),
            ("minerals", [
                ("Pétrole raffiné", 7.4),
                ("Pétrole brut", 4.3),
                ("Manganèse & ciment", 1.8),
            ]),
            ("plastics", [
                ("Caoutchouc naturel", 10.5),
                ("Plastiques", 1.0),
            ]),
            ("wood", [
                ("Huile de palme", 1.6),
                ("Bois scié", 1.4),
            ]),
            ("other", [
                ("Chimie & divers", 2.2),
            ]),
        ],
    },
    # Pays 4 : Nouvelle-Zélande
    {
        "filename": "pays_4.png",
        "title": "PAYS MYSTÈRE #4",
        "subtitle": "Exportations de marchandises (2024)",
        "total": "45,0 Md$",
        "is_example": False,
        "categories": [
            ("animal", [
                ("Lait en poudre / concentré", 13.7),
                ("Beurre", 6.4),
                ("Bœuf congelé", 5.1),
                ("Viande ovine (agneau)", 4.9),
                ("Fromage", 4.2),
                ("Caséine & dérivés laitiers", 5.8),
                ("Poissons & crustacés", 3.2),
                ("Abats & laine", 3.2),
            ]),
            ("vegetable", [
                ("Kiwis & fruits frais", 4.8),
                ("Pommes & poires", 1.9),
                ("Légumes & oignons", 1.8),
                ("Miel & graines", 2.0),
            ]),
            ("wood", [
                ("Bois brut (grumes)", 5.6),
                ("Pâte & panneaux", 2.3),
                ("Bois scié", 2.1),
            ]),
            ("food", [
                ("Vin", 3.6),
                ("Préparations infantiles", 3.4),
                ("Autres agroalim.", 2.0),
            ]),
            ("machinery", [
                ("Machines industrielles", 4.2),
                ("Appareils électriques", 3.3),
            ]),
            ("metals", [
                ("Aluminium brut", 2.8),
                ("Fer & acier", 1.7),
            ]),
            ("chemicals", [
                ("Méthanol & chimie", 2.2),
                ("Pharmacie & chimie", 1.8),
            ]),
            ("precision", [
                ("Appareils médicaux", 2.5),
                ("Optique", 1.0),
            ]),
            ("precious", [
                ("Or", 1.9),
            ]),
            ("other", [
                ("Plastiques & divers", 2.6),
            ]),
        ],
    },
    # Pays 5 : Suisse
    {
        "filename": "pays_5.png",
        "title": "PAYS MYSTÈRE #5",
        "subtitle": "Exportations de marchandises (2024)",
        "total": "405 Md$",
        "is_example": False,
        "categories": [
            ("chemicals", [
                ("Vaccins, sang & sérums", 12.2),
                ("Médicaments emballés", 11.5),
                ("Composés hétérocycliques", 4.2),
                ("Parfums & arômes", 2.0),
                ("Autres chimie", 4.6),
            ]),
            ("precious", [
                ("Or", 27.6),
                ("Bijouterie & diamants", 1.9),
            ]),
            ("precision", [
                ("Montres métaux précieux", 3.4),
                ("Montres-bracelets", 3.2),
                ("Instruments orthopédiques", 2.5),
                ("Médical & optique", 3.4),
            ]),
            ("machinery", [
                ("Machines industrielles", 4.8),
                ("Appareils électriques", 3.2),
                ("Turbines & pompes", 1.8),
                ("Électronique", 1.7),
            ]),
            ("food", [
                ("Café & capsules", 1.4),
                ("Chocolat", 0.8),
                ("Boissons & agroalim.", 1.3),
            ]),
            ("metals", [
                ("Aluminium, cuivre & acier", 3.5),
            ]),
            ("plastics", [
                ("Plastiques", 2.0),
            ]),
            ("transport", [
                ("Transports & pièces", 1.5),
            ]),
            ("other", [
                ("Œuvres d'art & divers", 1.5),
            ]),
        ],
    },
]


# --- Algorithme Squarified Treemap (Bruls, Huizing, van Wijk) ---
def worst_ratio(row, side):
    if not row or side <= 0:
        return float("inf")
    s = sum(row)
    mx = max(row)
    mn = min(row)
    if mn <= 0:
        return float("inf")
    return max((side * side * mx) / (s * s), (s * s) / (side * side * mn))


def squarify(values, x, y, w, h):
    """Retourne une liste de (x, y, w, h) dans le même ordre que values (triées décroissantes)."""
    total = sum(values)
    if total <= 0 or not values:
        return []
    area = w * h
    norm = [v * area / total for v in values]

    rects = []
    cx, cy, cw, ch = x, y, w, h
    remaining = list(norm)

    while remaining:
        short_side = min(cw, ch)
        row = [remaining.pop(0)]
        while remaining:
            candidate = row + [remaining[0]]
            if worst_ratio(candidate, short_side) <= worst_ratio(row, short_side):
                row.append(remaining.pop(0))
            else:
                break

        row_sum = sum(row)
        if cw >= ch:
            # Colonne verticale à gauche
            rw = row_sum / ch if ch > 0 else 0
            ry = cy
            for val in row:
                rh = val / rw if rw > 0 else 0
                rects.append((cx, ry, rw, rh))
                ry += rh
            cx += rw
            cw -= rw
        else:
            # Bande horizontale en haut
            rh = row_sum / cw if cw > 0 else 0
            rx = cx
            for val in row:
                rw = val / rh if rh > 0 else 0
                rects.append((rx, cy, rw, rh))
                rx += rw
            cy += rh
            ch -= rh

    return rects


def adjust_brightness(hex_color, factor):
    hex_color = hex_color.lstrip("#")
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    r = max(0, min(255, int(r * factor)))
    g = max(0, min(255, int(g * factor)))
    b = max(0, min(255, int(b * factor)))
    return f"#{r:02x}{g:02x}{b:02x}"


def build_html(country):
    W, H = 1520, 790  # Zone treemap SVG
    # Trier les catégories par somme décroissante
    cats_sorted = sorted(
        country["categories"],
        key=lambda c: sum(p[1] for p in c[1]),
        reverse=True,
    )
    cat_totals = [sum(p[1] for p in c[1]) for c in cats_sorted]
    cat_rects = squarify(cat_totals, 0, 0, W, H)

    svg_blocks = []
    legend_items = []

    for (cat_key, products), (cx, cy, cw, ch) in zip(cats_sorted, cat_rects):
        base_color, cat_label = CATEGORY_COLORS[cat_key]
        cat_pct = sum(p[1] for p in products)
        legend_items.append((base_color, cat_label, cat_pct))

        prods_sorted = sorted(products, key=lambda p: p[1], reverse=True)
        # Marge interne de 2px autour de chaque groupe de catégorie
        pad = 2.0
        ix, iy = cx + pad, cy + pad
        iw, ih = max(1, cw - 2 * pad), max(1, ch - 2 * pad)
        prod_rects = squarify([p[1] for p in prods_sorted], ix, iy, iw, ih)

        for idx, ((pname, ppct), (px, py, pw, ph)) in enumerate(zip(prods_sorted, prod_rects)):
            # Légère variation de luminosité pour distinguer les sous-produits
            shade = 1.0 + (0.04 if idx % 2 == 0 else -0.05) - min(idx, 5) * 0.015
            fill = adjust_brightness(base_color, shade)

            svg_blocks.append(
                f'<rect x="{px:.2f}" y="{py:.2f}" width="{pw:.2f}" height="{ph:.2f}" '
                f'fill="{fill}" stroke="#FFFFFF" stroke-width="1.5" rx="2" ry="2" />'
            )

            # Affichage du texte adapté à la taille de la boîte
            area = pw * ph
            if pw >= 68 and ph >= 42:
                # Calcul de la taille de police
                if area > 45000:
                    fs_name, fs_pct = 23, 19
                elif area > 20000:
                    fs_name, fs_pct = 18, 15
                elif area > 9000:
                    fs_name, fs_pct = 14.5, 12.5
                elif area > 4500:
                    fs_name, fs_pct = 12, 11
                else:
                    fs_name, fs_pct = 10.5, 10

                # Limiter aussi selon la largeur/hauteur et la longueur du mot le plus long
                max_word_len = max(len(w) for w in pname.split())
                fs_name = min(fs_name, ph * 0.34, pw * 0.16, (pw - 14) / max(1, max_word_len * 0.62))
                fs_pct = min(fs_pct, fs_name * 0.90)

                if fs_name >= 8.2:
                    # Découpage sur 2 lignes si nécessaire
                    safe_name = html.escape(pname)
                    pct_str = f"{ppct:.1f}%".replace(".", ",")
                    svg_blocks.append(
                        f'<foreignObject x="{px + 5:.2f}" y="{py + 4:.2f}" '
                        f'width="{max(1, pw - 10):.2f}" height="{max(1, ph - 8):.2f}">'
                        f'<div xmlns="http://www.w3.org/1999/xhtml" class="cell-label">'
                        f'<div class="cell-name" style="font-size:{fs_name:.1f}px;">{safe_name}</div>'
                        f'<div class="cell-pct" style="font-size:{fs_pct:.1f}px;">{pct_str}</div>'
                        f'</div></foreignObject>'
                    )
            elif pw >= 42 and ph >= 24:
                pct_str = f"{ppct:.1f}%".replace(".", ",")
                svg_blocks.append(
                    f'<foreignObject x="{px + 2:.2f}" y="{py + 2:.2f}" '
                    f'width="{max(1, pw - 4):.2f}" height="{max(1, ph - 4):.2f}">'
                    f'<div xmlns="http://www.w3.org/1999/xhtml" class="cell-label">'
                    f'<div class="cell-pct" style="font-size:10px;">{pct_str}</div>'
                    f'</div></foreignObject>'
                )

    badge_cls = "badge-example" if country["is_example"] else "badge-mystery"
    badge_txt = "EXEMPLE" if country["is_example"] else "QUIZ TRADLE"

    legend_html = "\n".join(
        f'<div class="legend-item">'
        f'<span class="legend-dot" style="background:{col};"></span>'
        f'<span class="legend-text">{html.escape(lbl)} <strong>{pct:.0f}%</strong></span>'
        f'</div>'
        for col, lbl, pct in legend_items[:10]
    )

    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1600px;
    height: 1000px;
    background: #F4F6F9;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    display: flex;
    flex-direction: column;
    padding: 28px 40px 24px 40px;
    color: #1A202C;
    overflow: hidden;
  }}
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 18px;
  }}
  .header-left {{
    display: flex;
    align-items: center;
    gap: 16px;
  }}
  .badge {{
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 1.2px;
    padding: 6px 12px;
    border-radius: 6px;
    color: #FFFFFF;
  }}
  .badge-example {{ background: #2B7CB3; }}
  .badge-mystery {{ background: #1E293B; }}
  h1 {{
    font-size: 32px;
    font-weight: 800;
    letter-spacing: -0.5px;
    color: #0F172A;
  }}
  .subtitle {{
    font-size: 15px;
    color: #64748B;
    margin-top: 2px;
  }}
  .total-box {{
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 10px 20px;
    text-align: right;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
  }}
  .total-label {{
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: #64748B;
    font-weight: 600;
  }}
  .total-value {{
    font-size: 26px;
    font-weight: 800;
    color: #0F172A;
  }}
  .treemap-wrap {{
    background: #FFFFFF;
    border-radius: 10px;
    padding: 6px;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.08);
    border: 1px solid #E2E8F0;
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  svg {{
    display: block;
    width: 1520px;
    height: 790px;
  }}
  .cell-label {{
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    align-items: flex-start;
    color: #FFFFFF;
    text-shadow: 0 1px 2px rgba(0,0,0,0.35);
    overflow: hidden;
    line-height: 1.18;
    padding: 2px;
  }}
  .cell-name {{
    font-weight: 700;
    word-break: normal;
    overflow-wrap: normal;
  }}
  .cell-pct {{
    font-weight: 500;
    opacity: 0.92;
    margin-top: 2px;
  }}
  .legend {{
    display: flex;
    flex-wrap: wrap;
    gap: 10px 22px;
    margin-top: 16px;
    align-items: center;
    justify-content: center;
  }}
  .legend-item {{
    display: flex;
    align-items: center;
    gap: 7px;
    font-size: 13.5px;
    color: #334155;
  }}
  .legend-dot {{
    width: 12px;
    height: 12px;
    border-radius: 3px;
    display: inline-block;
  }}
</style>
</head>
<body>
  <div class="header">
    <div class="header-left">
      <span class="badge {badge_cls}">{badge_txt}</span>
      <div>
        <h1>{html.escape(country["title"])}</h1>
        <div class="subtitle">{html.escape(country["subtitle"])} — Source : données OEC</div>
      </div>
    </div>
    <div class="total-box">
      <div class="total-label">Total des exportations</div>
      <div class="total-value">{html.escape(country["total"])}</div>
    </div>
  </div>
  <div class="treemap-wrap">
    <svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
      {"".join(svg_blocks)}
    </svg>
  </div>
  <div class="legend">
    {legend_html}
  </div>
</body>
</html>"""


def main():
    with tempfile.TemporaryDirectory() as tmpdir:
        for country in COUNTRIES:
            html_content = build_html(country)
            html_path = Path(tmpdir) / (country["filename"].replace(".png", ".html"))
            html_path.write_text(html_content, encoding="utf-8")
            out_png = IMG_DIR / country["filename"]

            cmd = [
                CHROME_BIN,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--window-size=1600,1000",
                "--force-device-scale-factor=1",
                f"--screenshot={out_png}",
                f"file://{html_path}",
            ]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"Généré : {out_png}")


if __name__ == "__main__":
    main()
