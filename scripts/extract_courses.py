#!/usr/bin/env python3
"""
scripts/extract_courses.py
--------------------------
Inspecte le dossier `./CFA-Cours HEC`, déduplique les fichiers (.pptx, .docx, .pdf),
extrait le contenu structuré des cours et génère le JSON unifié (App Duolingo CFA L1 + Studio Insta).

Usage :
  python3 scripts/extract_courses.py --module S2
  python3 scripts/extract_courses.py --list
"""

from __future__ import annotations

import argparse
import json
import os
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from modules_part1 import MODULES_PART_1
from modules_part2 import MODULES_PART_2
from s2_lessons import S2_DEEP_LESSONS

ALL_CURATED_EXTRAS = {**MODULES_PART_1, **MODULES_PART_2}

PROJECT_ROOT = Path(__file__).resolve().parent.parent
COURSES_DIR = PROJECT_ROOT / "CFA-Cours HEC"
DATA_DIR = PROJECT_ROOT / "data"
MODULES_DIR = DATA_DIR / "modules"
EXTRACTED_DIR = DATA_DIR / "extracted"

# Cartographie officielle des dossiers HEC Montréal -> domaines CFA Level 1
MODULE_META: dict[str, dict[str, Any]] = {
    "S1": {
        "module_id": "s1-ethics",
        "module": "Ethical & Professional Standards",
        "module_fr": "Éthique & Normes Professionnelles",
        "ordre": 1,
        "icone": "shield",
        "couleur": "#3B82F6",
        "poids_cfa": "15–20 %",
    },
    "S2": {
        "module_id": "s2-quantitative-methods",
        "module": "Quantitative Methods",
        "module_fr": "Méthodes Quantitatives",
        "ordre": 2,
        "icone": "calculator",
        "couleur": "#10B981",
        "poids_cfa": "6–9 %",
    },
    "S3": {
        "module_id": "s3-economics",
        "module": "Economics",
        "module_fr": "Économie",
        "ordre": 3,
        "icone": "globe",
        "couleur": "#8B5CF6",
        "poids_cfa": "6–9 %",
    },
    "S4": {
        "module_id": "s4-corporate-issuers",
        "module": "Corporate Issuers",
        "module_fr": "Émetteurs Corporatifs",
        "ordre": 4,
        "icone": "building",
        "couleur": "#F59E0B",
        "poids_cfa": "6–9 %",
    },
    "S5": {
        "module_id": "s5-equity-investments",
        "module": "Equity Investments",
        "module_fr": "Actions (Equity)",
        "ordre": 5,
        "icone": "trending-up",
        "couleur": "#EC4899",
        "poids_cfa": "11–14 %",
    },
    "S7": {
        "module_id": "s7-fixed-income",
        "module": "Fixed Income",
        "module_fr": "Revenu Fixe & Obligations",
        "ordre": 6,
        "icone": "landmark",
        "couleur": "#06B6D4",
        "poids_cfa": "11–14 %",
    },
    "S8": {
        "module_id": "s8-portfolio-derivatives-alts",
        "module": "Portfolio, Derivatives & Alternatives",
        "module_fr": "Portefeuille, Dérivés & Alternatifs",
        "ordre": 7,
        "icone": "pie-chart",
        "couleur": "#F97316",
        "poids_cfa": "20–28 %",
    },
    "S9": {
        "module_id": "s9-financial-statement-analysis",
        "module": "Financial Statement Analysis",
        "module_fr": "Analyse des États Financiers",
        "ordre": 8,
        "icone": "file-spreadsheet",
        "couleur": "#14B8A6",
        "poids_cfa": "11–14 %",
    },
}


def is_duplicate_or_junk(rel_path: str) -> bool:
    """Ignore fichiers cachés macOS et doublons repérés (zCFA S2, *Copie*, copy)."""
    name = os.path.basename(rel_path)
    lower = rel_path.lower()
    if name.startswith(".") or name.startswith("~$"):
        return True
    if "zcfa s2/" in lower:
        return True
    if "copie" in name.lower() or " copy." in name.lower():
        return True
    return False


def extract_pptx(path: Path) -> dict[str, Any]:
    """Extrait titre et contenu slide par slide d'un .pptx sans dépendance externe."""
    slides_out: list[dict[str, Any]] = []
    with zipfile.ZipFile(path) as zf:
        slide_names = sorted(
            [n for n in zf.namelist() if re.match(r"^ppt/slides/slide\d+\.xml$", n)],
            key=lambda s: int(re.search(r"slide(\d+)\.xml$", s).group(1)),
        )
        for idx, sname in enumerate(slide_names, start=1):
            root = ET.fromstring(zf.read(sname))
            paragraphs: list[str] = []
            for p_el in root.iter():
                if p_el.tag.endswith("}p"):
                    line = "".join(
                        t.text for t in p_el.iter() if t.tag.endswith("}t") and t.text
                    ).strip()
                    if line:
                        paragraphs.append(re.sub(r"\s+", " ", line))
            if paragraphs:
                slides_out.append(
                    {
                        "slide": idx,
                        "titre": paragraphs[0][:140],
                        "lignes": paragraphs[1:12],
                    }
                )
    title = slides_out[0]["titre"] if slides_out else path.stem
    if slides_out and len(slides_out[0]["lignes"]) > 0 and title.lower().startswith("quantitative methods"):
        title = f"{title} — {slides_out[0]['lignes'][0]}"
    return {
        "fichier": path.name,
        "type": "pptx",
        "nb_slides": len(slides_out),
        "titre_detecte": title,
        "slides": slides_out,
    }


def extract_docx(path: Path) -> dict[str, Any]:
    """Extrait les paragraphes et détecte les blocs 'Question N:' d'un .docx."""
    paragraphs: list[str] = []
    with zipfile.ZipFile(path) as zf:
        if "word/document.xml" not in zf.namelist():
            return {"fichier": path.name, "type": "docx", "nb_paragraphes": 0, "questions_detectees": []}
        root = ET.fromstring(zf.read("word/document.xml"))
        for p_el in root.iter():
            if p_el.tag.endswith("}p"):
                text = "".join(
                    t.text for t in p_el.iter() if t.tag.endswith("}t") and t.text
                ).strip()
                if text:
                    paragraphs.append(re.sub(r"\s+", " ", text))

    # Regroupe grossièrement les questions détectées ("Question 1:", "Question 2:", ...)
    questions: list[dict[str, Any]] = []
    current: list[str] = []
    for line in paragraphs:
        if re.match(r"^Question\s+\d+\s*[:.]?", line, re.IGNORECASE):
            if current:
                questions.append({"brut": current[:12]})
            current = [line]
        elif current:
            current.append(line)
    if current:
        questions.append({"brut": current[:12]})

    return {
        "fichier": path.name,
        "type": "docx",
        "nb_paragraphes": len(paragraphs),
        "nb_questions_detectees": len(questions),
        "apercu_questions": questions[:15],
    }


def extract_pdf(path: Path) -> dict[str, Any]:
    """Extrait le texte d'un PDF si pypdf est installé, sinon renvoie les métadonnées."""
    text_pages: list[str] = []
    try:
        from pypdf import PdfReader  # type: ignore

        reader = PdfReader(str(path))
        for page in reader.pages[:15]:
            txt = (page.extract_text() or "").strip()
            if txt:
                text_pages.append(txt[:1500])
    except Exception:
        pass

    return {
        "fichier": path.name,
        "type": "pdf",
        "nb_pages_extraites": len(text_pages),
        "apercu": text_pages[:5],
    }


def scan_module_folder(folder_name: str) -> dict[str, Any]:
    """Scanne un dossier de cours (ex: S2) et retourne l'extraction brute structurée."""
    folder = COURSES_DIR / folder_name
    if not folder.exists():
        raise FileNotFoundError(f"Dossier introuvable : {folder}")

    pptx_docs: list[dict[str, Any]] = []
    docx_docs: list[dict[str, Any]] = []
    pdf_docs: list[dict[str, Any]] = []
    skipped: list[str] = []

    for dirpath, _, filenames in os.walk(folder):
        for fname in sorted(filenames):
            full = Path(dirpath) / fname
            rel = str(full.relative_to(folder))
            if is_duplicate_or_junk(rel):
                skipped.append(rel)
                continue
            ext = full.suffix.lower()
            if ext == ".pptx":
                pptx_docs.append(extract_pptx(full))
            elif ext == ".docx":
                docx_docs.append(extract_docx(full))
            elif ext == ".pdf":
                pdf_docs.append(extract_pdf(full))

    return {
        "dossier": folder_name,
        "meta": MODULE_META.get(folder_name, {"module_id": folder_name.lower(), "module": folder_name}),
        "stats": {
            "pptx": len(pptx_docs),
            "docx": len(docx_docs),
            "pdf": len(pdf_docs),
            "doublons_ignores": len(skipped),
        },
        "presentations": pptx_docs,
        "banques_qa": docx_docs,
        "pdfs": pdf_docs,
    }


def build_s2_curated_module(raw_extraction: dict[str, Any]) -> dict[str, Any]:
    """
    Construit le module pilote S2 (Quantitative Methods) conforme au schéma JSON unique
    à partir des 7 Learning Modules extraits de S2/1.pptx..7.pptx et des banques Q&A HEC.
    """
    meta = MODULE_META["S2"]
    curated = {
        **meta,
        "dossier_source": "S2",
        "stats_extraction": raw_extraction["stats"],
        "concepts": [
            {
                "id": "s2-lm1-tvm",
                "titre": "Time Value of Money (Valeur temporelle de l'argent)",
                "sous_titre": "LM 1 • Capitalisation, actualisation & EAR",
                "niveau": 1,
                "xp_reward": 50,
                "duree_estimee_min": 4,
                "source_files": ["S2/1.pptx", "S2/CFA1 Hard 33 Q and A 230330.docx"],
                "fiche_technique": {
                    "resume": "1 $ reçu aujourd'hui vaut toujours plus que 1 $ reçu demain. Le taux d'intérêt rémunère le temps, l'inflation et le risque (défaut, liquidité, maturité).",
                    "points_cles": [
                        "Un taux nominal se décompose en : taux réel sans risque + prime d'inflation + risque de défaut + liquidité + maturité.",
                        "Capitalisation (Compounding) : projeter un capital présent (PV) vers le futur (FV).",
                        "Actualisation (Discounting) : ramener un flux futur à sa valeur d'aujourd'hui (PV).",
                        "Plus la fréquence de capitalisation m est élevée, plus le taux effectif annuel (EAR) dépasse le taux affiché.",
                    ],
                    "formules_latex": [
                        {
                            "label": "Composition d'un taux d'intérêt",
                            "latex": "r = r_{\\text{réel}} + \\text{IP} + \\text{DRP} + \\text{LP} + \\text{MP}",
                        },
                        {
                            "label": "Valeur future (capitalisation m fois/an)",
                            "latex": "FV_N = PV \\left(1 + \\frac{r_s}{m}\\right)^{m \\cdot N}",
                        },
                        {
                            "label": "Taux effectif annuel (EAR)",
                            "latex": "\\text{EAR} = \\left(1 + \\frac{r_s}{m}\\right)^{m} - 1",
                        },
                        {
                            "label": "Capitalisation continue",
                            "latex": "\\text{EAR}_{\\text{continu}} = e^{r_s} - 1",
                        },
                    ],
                    "piege_cfa": "Pour comparer deux placements à fréquences de capitalisation différentes (ex: 12 % continu vs 12,25 % trimestriel vs 12,5 % annuel), convertis TOUJOURS tout en EAR avant de choisir !",
                },
                "questions_qcm": [
                    {
                        "id": "s2-lm1-q1",
                        "difficulte": "hard",
                        "enonce": "Tu as 20 000 $ à placer pendant 5 ans entre : A = 12,00 % en capitalisation continue, B = 12,50 % annuel, C = 12,25 % trimestriel. Quel placement offre la valeur future la plus élevée ?",
                        "choix": [
                            "Placement A (12,00 % continu)",
                            "Placement B (12,50 % annuel)",
                            "Placement C (12,25 % trimestriel)",
                        ],
                        "reponse_index": 2,
                        "explication": "On compare les EAR : A = e^(0,12) - 1 = 12,75 %, B = 12,50 %, C = (1 + 0,1225/4)^4 - 1 = 12,82 %. C gagne grâce à la capitalisation trimestrielle !",
                    },
                    {
                        "id": "s2-lm1-q2",
                        "difficulte": "medium",
                        "enonce": "Quelle prime compense l'investisseur contre le risque de ne pas pouvoir revendre rapidement un titre à sa juste valeur ?",
                        "choix": [
                            "La prime de liquidité (Liquidity Premium)",
                            "La prime de défaut (Default Risk Premium)",
                            "La prime d'inflation (Inflation Premium)",
                        ],
                        "reponse_index": 0,
                        "explication": "La prime de liquidité rémunère la difficulté à convertir rapidement un actif en cash sans perte significative de valeur.",
                    },
                    {
                        "id": "s2-lm1-q3",
                        "difficulte": "easy",
                        "enonce": "Tu investis 1 000 $ à 8 % nominal capitalisé semestriellement pendant 3 ans. Quel est le nombre de périodes (N) et le taux périodique à entrer dans la formule ?",
                        "choix": [
                            "N = 3 et r = 8 %",
                            "N = 6 et r = 4 %",
                            "N = 6 et r = 8 %",
                        ],
                        "reponse_index": 1,
                        "explication": "En capitalisation semestrielle (m = 2), on divise le taux par 2 (8 % / 2 = 4 %) et on multiplie les années par 2 (3 × 2 = 6 semestres).",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Pourquoi un taux à 12,25 % peut te rapporter PLUS qu'un taux à 12,50 % 🤯",
                    "script_reel_30s": "0-4s (Hook) : Un placement à 12,25 % peut battre un placement à 12,50 %. Je te prouve ça avec un vrai piège du CFA Level 1.\n4-14s (Explication) : Tout dépend de la fréquence de capitalisation. À 12,50 % versé une fois par an, ton taux réel est 12,50 %. Mais à 12,25 % capitalisé chaque trimestre, tes intérêts génèrent des intérêts 4 fois par an !\n14-24s (Chiffres) : Résultat : le taux effectif annuel (EAR) grimpe à 12,82 %. Sur 20 000 $ pendant 5 ans, c'est plus de 500 $ de différence gratuite.\n24-30s (CTA) : Ne compare jamais deux taux bruts sans regarder la capitalisation. Enregistre ce Reel pour le retenir !",
                    "slides_carrousel": [
                        {
                            "slide": 1,
                            "titre": "12,25 % > 12,50 % ? 🤯",
                            "texte": "Le piège n°1 des taux d'intérêt au CFA Level 1 (et dans ta banque).",
                        },
                        {
                            "slide": 2,
                            "titre": "Taux affiché ≠ Taux réel",
                            "texte": "Les banques affichent un taux nominal annuel. Mais si tes intérêts sont versés tous les mois ou trimestres, ils s'ajoutent plus vite au capital.",
                        },
                        {
                            "slide": 3,
                            "titre": "La formule secrète : l'EAR",
                            "texte": "EAR = (1 + r/m)^m - 1. C'est le SEUL chiffre à comparer entre deux comptes épargne ou crédits.",
                        },
                        {
                            "slide": 4,
                            "titre": "L'exemple chiffré (20 000 $)",
                            "texte": "12,50 % annuel → EAR = 12,50 %. 12,25 % trimestriel → EAR = 12,82 %. Le taux « plus bas » gagne !",
                        },
                        {
                            "slide": 5,
                            "titre": "À retenir ✅",
                            "texte": "Demande toujours le taux effectif annuel avant de signer. Enregistre ce post pour tes révisions !",
                        },
                    ],
                    "caption_hashtags": "#cfa #finance #interetscomposes #bourse #hecmontreal #educationfinanciere",
                },
            },
            {
                "id": "s2-lm2-data-visualization",
                "titre": "Organiser & Décrire les Données Financières",
                "sous_titre": "LM 2 • Moyenne géométrique, asymétrie & kurtosis",
                "niveau": 2,
                "xp_reward": 50,
                "duree_estimee_min": 4,
                "source_files": ["S2/2.pptx", "S2/Q and A MQ 240118.docx"],
                "fiche_technique": {
                    "resume": "Pour mesurer la performance d'un portefeuille dans le temps, la moyenne arithmétique ment : il faut la moyenne géométrique. Et le risque ne s'arrête pas à la volatilité : regarde l'asymétrie (skewness) et les queues épaisses (kurtosis).",
                    "points_cles": [
                        "Données cross-sectionnelles (plusieurs actions à une date T) vs séries temporelles (une action dans le temps) vs Panel (les deux).",
                        "Moyenne géométrique : mesure le taux de croissance composé réel sur plusieurs périodes (toujours ≤ moyenne arithmétique).",
                        "Asymétrie négative (Negative Skew) : queue longue à gauche → risque de krachs rares mais violents (moyenne < médiane < mode).",
                        "Excès de kurtosis > 0 (Leptokurtic) : queues plus épaisses qu'une loi normale → événements extrêmes plus fréquents.",
                    ],
                    "formules_latex": [
                        {
                            "label": "Moyenne géométrique des rendements",
                            "latex": "R_G = \\left[\\prod_{t=1}^{T}(1 + R_t)\\right]^{1/T} - 1",
                        },
                        {
                            "label": "Coefficient de variation (CV)",
                            "latex": "CV = \\frac{s}{\\bar{X}}",
                        },
                        {
                            "label": "Ratio de Sharpe",
                            "latex": "\\text{Sharpe} = \\frac{R_p - R_f}{\\sigma_p}",
                        },
                    ],
                    "piege_cfa": "Une action qui fait +50 % puis -50 % a une moyenne arithmétique de 0 %, mais en réalité tu as PERDU 25 % (moyenne géométrique = -13,4 %/an) !",
                },
                "questions_qcm": [
                    {
                        "id": "s2-lm2-q1",
                        "difficulte": "medium",
                        "enonce": "Un fonds réalise +100 % l'année 1 puis -50 % l'année 2. Quelle est sa moyenne géométrique annuelle ?",
                        "choix": ["+25 %", "0 %", "-10 %"],
                        "reponse_index": 1,
                        "explication": "100 $ → 200 $ (+100 %) → 100 $ (-50 %). Rendement composé = [(1+1)(1-0,5)]^(1/2) - 1 = (1)^(1/2) - 1 = 0 %, alors que la moyenne arithmétique trompeuse donne +25 % !",
                    },
                    {
                        "id": "s2-lm2-q2",
                        "difficulte": "easy",
                        "enonce": "Comparer le P/E ratio des 500 entreprises du S&P 500 aujourd'hui correspond à quel type de données ?",
                        "choix": [
                            "Des données en coupe transversale (Cross-sectional)",
                            "Une série temporelle (Time series)",
                            "Des données de panel (Panel data)",
                        ],
                        "reponse_index": 0,
                        "explication": "Observer plusieurs entités différentes au même instant T est la définition exacte des données cross-sectionnelles.",
                    },
                    {
                        "id": "s2-lm2-q3",
                        "difficulte": "medium",
                        "enonce": "Dans une distribution de rendements présentant une asymétrie négative (negatively skewed), quel ordre est typiquement observé ?",
                        "choix": [
                            "Moyenne > Médiane > Mode",
                            "Moyenne < Médiane < Mode",
                            "Moyenne = Médiane = Mode",
                        ],
                        "reponse_index": 1,
                        "explication": "Les valeurs extrêmes négatives tirent la moyenne vers la gauche (vers le bas), donc Moyenne < Médiane < Mode.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Si ton action fait +50 % puis -50 %, tu n'es PAS à 0 %… tu as perdu 25 % ! 📉",
                    "script_reel_30s": "0-4s (Hook) : +50 % cette année, -50 % l'an prochain : tu penses être revenu à zéro ? Faux, tu as perdu 25 % !\n4-14s (Preuve) : Mets 100 $ en bourse. +50 %, tu montes à 150 $. Ensuite -50 % de 150 $, tu tombes à 75 $. Tu as perdu 25 $.\n14-24s (Concept CFA) : C'est pour ça qu'en finance on ne regarde jamais la moyenne arithmétique, mais la moyenne géométrique. Et retiens ceci : après une baisse de 50 %, il faut +100 % juste pour revenir à zéro !\n24-30s (CTA) : Gérer les pertes compte plus que chasser les coups de chance. Enregistre ce Reel !",
                    "slides_carrousel": [
                        {
                            "slide": 1,
                            "titre": "+50 % puis -50 % ≠ 0 %",
                            "texte": "L'illusion mathématique qui piège 90 % des investisseurs débutants.",
                        },
                        {
                            "slide": 2,
                            "titre": "Fais le calcul sur 100 $",
                            "texte": "Année 1 (+50 %) : 100 $ → 150 $. Année 2 (-50 %) : 150 $ → 75 $. Résultat réel : -25 % !",
                        },
                        {
                            "slide": 3,
                            "titre": "Le tableau de la douleur",
                            "texte": "-20 % demande +25 % pour récupérer. -50 % demande +100 %. -80 % demande +400 % !",
                        },
                        {
                            "slide": 4,
                            "titre": "L'outil du CFA : Moyenne Géométrique",
                            "texte": "Elle intègre l'effet composé réel. Un fonds qui vante sa moyenne arithmétique embellit souvent sa performance.",
                        },
                        {
                            "slide": 5,
                            "titre": "Règle d'or",
                            "texte": "Protéger ton capital contre les grosses chutes vaut plus que chercher le jackpot. Enregistre !",
                        },
                    ],
                    "caption_hashtags": "#bourse #finance #investissement #cfa #volatilite #gestiondurisque",
                },
            },
            {
                "id": "s2-lm3-probability",
                "titre": "Concepts de Probabilité & Bayes",
                "sous_titre": "LM 3 • Probabilité conditionnelle, espérance & covariance",
                "niveau": 3,
                "xp_reward": 60,
                "duree_estimee_min": 5,
                "source_files": ["S2/3.pptx", "S2/Q and A MQ 240118.docx"],
                "fiche_technique": {
                    "resume": "Investir, c'est prendre des décisions sous incertitude. Le théorème de Bayes permet de mettre à jour une probabilité dès qu'une nouvelle info tombe (ex: publication de résultats).",
                    "points_cles": [
                        "Probabilité conditionnelle P(A|B) : probabilité de A sachant que B s'est réalisé.",
                        "Règle d'addition : P(A ou B) = P(A) + P(B) - P(A et B).",
                        "Indépendance : A et B sont indépendants ssi P(A et B) = P(A) × P(B).",
                        "Formule de Bayes : actualise une croyance initiale (prior) avec une nouvelle information.",
                    ],
                    "formules_latex": [
                        {
                            "label": "Probabilité conditionnelle",
                            "latex": "P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}",
                        },
                        {
                            "label": "Théorème de Bayes",
                            "latex": "P(E \\mid I) = \\frac{P(I \\mid E) \\cdot P(E)}{P(I)}",
                        },
                        {
                            "label": "Variance d'un portefeuille (2 actifs)",
                            "latex": "\\sigma_p^2 = w_A^2 \\sigma_A^2 + w_B^2 \\sigma_B^2 + 2 w_A w_B \\text{Cov}(R_A, R_B)",
                        },
                    ],
                    "piege_cfa": "Ne confonds pas événements « mutuellement exclusifs » (P(A et B) = 0) et « indépendants » (P(A et B) = P(A)P(B)). Deux événements possibles ne peuvent pas être les deux à la fois !",
                },
                "questions_qcm": [
                    {
                        "id": "s2-lm3-q1",
                        "difficulte": "medium",
                        "enonce": "Si la probabilité qu'une entreprise batte les attentes est 0,40, quelles sont les cotes en faveur (odds for) de cet événement ?",
                        "choix": ["2 contre 3 (0,67)", "2 contre 5 (0,40)", "3 contre 2 (1,50)"],
                        "reponse_index": 0,
                        "explication": "Odds for E = P(E) / [1 - P(E)] = 0,40 / 0,60 = 2/3 (soit 2 contre 3).",
                    },
                    {
                        "id": "s2-lm3-q2",
                        "difficulte": "medium",
                        "enonce": "Deux actifs ont une corrélation ρ = -1. Que permet une pondération bien choisie dans un portefeuille ?",
                        "choix": [
                            "Doubler le rendement espéré",
                            "Réduire théoriquement la variance du portefeuille à zéro",
                            "Supprimer le taux sans risque",
                        ],
                        "reponse_index": 1,
                        "explication": "Lorsque ρ = -1, les mouvements des deux actifs se compensent parfaitement : le terme 2 wA wB σA σB (-1) permet d'annuler totalement la variance.",
                    },
                    {
                        "id": "s2-lm3-q3",
                        "difficulte": "easy",
                        "enonce": "À quoi sert concrètement le théorème de Bayes pour un analyste financier ?",
                        "choix": [
                            "Calculer les intérêts composés d'une obligation",
                            "Mettre à jour une probabilité estimée après une nouvelle information",
                            "Mesurer l'inflation annuelle d'un pays",
                        ],
                        "reponse_index": 1,
                        "explication": "Bayes transforme une probabilité a priori P(E) en probabilité révisée P(E|Info) lorsqu'un signal (ex: révision d'un analyste) arrive.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "La formule mathématique utilisée par les meilleurs traders pour changer d'avis au bon moment 🧠",
                    "script_reel_30s": "0-4s (Hook) : La différence entre un débutant et un pro en bourse ? Un théorème vieux de 260 ans : Bayes.\n4-14s (Concept) : Un débutant tombe amoureux de son action et ignore les mauvaises nouvelles. Un gérant CFA part d'une probabilité initiale et la met à jour à chaque nouvelle info.\n14-24s (Exemple) : Une entreprise annonce une baisse de marges ? Bayes t'oblige à recalculer tes chances de hausse froidement, sans ego ni panique.\n24-30s (CTA) : En bourse, avoir raison compte moins que s'adapter vite. Enregistre pour ne pas l'oublier !",
                    "slides_carrousel": [
                        {
                            "slide": 1,
                            "titre": "Penser comme un gérant CFA 🧠",
                            "texte": "Comment le théorème de Bayes protège ton portefeuille contre ton propre ego.",
                        },
                        {
                            "slide": 2,
                            "titre": "Étape 1 : Ta probabilité initiale",
                            "texte": "Avant d'acheter, estime un scénario : ex. 60 % de chances de battre le marché.",
                        },
                        {
                            "slide": 3,
                            "titre": "Étape 2 : Une nouvelle tombe",
                            "texte": "Résultats trimestriels, hausse des taux, perte d'un gros client…",
                        },
                        {
                            "slide": 4,
                            "titre": "Étape 3 : Mettre à jour sans émotion",
                            "texte": "Bayes combine ton estimation de départ + la fiabilité de la nouvelle info pour actualiser ta conviction.",
                        },
                        {
                            "slide": 5,
                            "titre": "Conclusion",
                            "texte": "Changer d'avis quand les faits changent n'est pas une faiblesse : c'est ta meilleure arme.",
                        },
                    ],
                    "caption_hashtags": "#trading #finance #probabilites #cfa #biais #investissement",
                },
            },
            {
                "id": "s2-lm4-distributions",
                "titre": "Lois de Probabilité & Loi Normale",
                "sous_titre": "LM 4 • Z-score, Safety-First Ratio & Log-normale",
                "niveau": 4,
                "xp_reward": 60,
                "duree_estimee_min": 5,
                "source_files": ["S2/4.pptx", "S2/CFA1 Hard 33 Q and A 230330.docx"],
                "fiche_technique": {
                    "resume": "La loi normale modélise les rendements symétriques autour de la moyenne, tandis que la loi log-normale modélise les prix d'actions (qui ne peuvent jamais tomber sous 0 $).",
                    "points_cles": [
                        "Règle empirique de la loi normale : ~68 % dans ±1σ, ~95 % dans ±1,96σ, ~99 % dans ±2,58σ.",
                        "Z-score : indique à combien d'écarts-types une observation se situe de la moyenne.",
                        "Ratio Safety-First de Roy (SFRatio) : choisit le portefeuille qui minimise la probabilité de passer sous un seuil minimal RL.",
                        "Loi log-normale : bornée à 0 à gauche et asymétrique à droite → idéale pour les prix d'actions.",
                    ],
                    "formules_latex": [
                        {
                            "label": "Standardisation (Z-score)",
                            "latex": "Z = \\frac{X - \\mu}{\\sigma}",
                        },
                        {
                            "label": "Roy's Safety-First Ratio",
                            "latex": "\\text{SFRatio} = \\frac{E(R_p) - R_L}{\\sigma_p}",
                        },
                    ],
                    "piege_cfa": "Pour comparer des portefeuilles selon Roy's Safety-First, on choisit celui qui a le SFRatio le PLUS ÉLEVÉ (car cela minimise la probabilité de tomber sous le seuil critique RL).",
                },
                "questions_qcm": [
                    {
                        "id": "s2-lm4-q1",
                        "difficulte": "medium",
                        "enonce": "Un investisseur exige un rendement minimal RL = 4 %. Portefeuille A : E(R)=10 %, σ=12 %. Portefeuille B : E(R)=13 %, σ=20 %. Lequel choisir selon le critère Safety-First de Roy ?",
                        "choix": [
                            "Portefeuille A (SFRatio = 0,50)",
                            "Portefeuille B (SFRatio = 0,45)",
                            "Ils sont strictement équivalents",
                        ],
                        "reponse_index": 0,
                        "explication": "SFRatio(A) = (10 - 4)/12 = 0,50 vs SFRatio(B) = (13 - 4)/20 = 0,45. Le plus grand SFRatio (A) offre la plus faible probabilité de passer sous 4 %.",
                    },
                    {
                        "id": "s2-lm4-q2",
                        "difficulte": "easy",
                        "enonce": "Pourquoi utilise-t-on la loi log-normale (et non la loi normale) pour modéliser le prix d'une action ?",
                        "choix": [
                            "Parce qu'une action peut avoir un prix négatif",
                            "Parce que le prix d'une action est borné à 0 et peut monter théoriquement à l'infini",
                            "Parce qu'elle est parfaitement symétrique",
                        ],
                        "reponse_index": 1,
                        "explication": "La loi log-normale ne prend que des valeurs positives (responsabilité limitée de l'actionnaire : perte max = -100 %) avec une queue droite illimitée.",
                    },
                    {
                        "id": "s2-lm4-q3",
                        "difficulte": "easy",
                        "enonce": "Dans une loi normale, environ quelle proportion des observations se trouve dans l'intervalle μ ± 1,96σ ?",
                        "choix": ["68 %", "90 %", "95 %"],
                        "reponse_index": 2,
                        "explication": "Repères essentiels CFA : ±1σ ≈ 68 %, ±1,65σ ≈ 90 %, ±1,96σ ≈ 95 %, ±2,58σ ≈ 99 %.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Comment les pros choisissent un portefeuille pour ne JAMAIS passer sous leur seuil de sécurité 🛡️",
                    "script_reel_30s": "0-4s (Hook) : Tu veux éviter de perdre plus que ton seuil limite en bourse ? Utilise le Safety-First Ratio.\n4-14s (Méthode) : Tu prends le rendement espéré du portefeuille, tu soustrais ton rendement minimum vital, et tu divises par la volatilité.\n14-24s (Exemple) : Un portefeuille à 10 % peu volatil bat souvent un portefeuille à 13 % ultra risqué si ton but est de protéger un objectif précis.\n24-30s (CTA) : Plus le ratio est haut, plus ton plancher est solide. Enregistre ce Reel !",
                    "slides_carrousel": [
                        {
                            "slide": 1,
                            "titre": "Le Safety-First Ratio 🛡️",
                            "texte": "L'outil CFA pour choisir un portefeuille sans risquer de rater ton objectif financier.",
                        },
                        {
                            "slide": 2,
                            "titre": "La formule simple",
                            "texte": "SFRatio = (Rendement espéré - Seuil minimum) / Volatilité.",
                        },
                        {
                            "slide": 3,
                            "titre": "Duel de portefeuilles (seuil = 4 %)",
                            "texte": "Portefeuille A (10 %, vol 12 %) → 0,50. Portefeuille B (13 %, vol 20 %) → 0,45.",
                        },
                        {
                            "slide": 4,
                            "titre": "Le gagnant : Portefeuille A",
                            "texte": "Même avec moins de rendement moyen, il a moins de chances de casser ton plancher de 4 %.",
                        },
                    ],
                    "caption_hashtags": "#gestiondeportefeuille #cfa #finance #investissement #risque",
                },
            },
            {
                "id": "s2-lm5-sampling",
                "titre": "Échantillonnage, TCL & Biais d'Estimation",
                "sous_titre": "LM 5 • Théorème Central Limite & pièges de données",
                "niveau": 5,
                "xp_reward": 65,
                "duree_estimee_min": 5,
                "source_files": ["S2/5.pptx", "S2/Q and A MQ 240118.docx"],
                "fiche_technique": {
                    "resume": "En finance, on n'observe jamais toute la population : on travaille sur un échantillon. Connaître l'erreur standard et traquer les biais (survie, look-ahead, data snooping) évite les stratégies illusoires.",
                    "points_cles": [
                        "Erreur d'échantillonnage (Sampling Error) : différence normale entre la moyenne de l'échantillon et celle de la population.",
                        "Théorème Central Limite (TCL) : pour n ≥ 30, la moyenne d'échantillon suit approximativement une loi normale, peu importe la distribution d'origine.",
                        "Biais de survie (Survivorship Bias) : exclure les fonds/entreprises disparus gonfle artificiellement les rendements historiques.",
                        "Data Snooping / Data Mining : tester 1 000 signaux jusqu'à trouver un motif dû au pur hasard.",
                    ],
                    "formules_latex": [
                        {
                            "label": "Erreur standard de la moyenne",
                            "latex": "s_{\\bar{X}} = \\frac{s}{\\sqrt{n}}",
                        },
                        {
                            "label": "Intervalle de confiance (grand échantillon)",
                            "latex": "\\bar{X} \\pm z_{\\alpha/2} \\cdot \\frac{s}{\\sqrt{n}}",
                        },
                    ],
                    "piege_cfa": "Pour diviser l'erreur standard par 2, il faut multiplier la taille de l'échantillon n par 4 (car n est sous la racine carrée √n) !",
                },
                "questions_qcm": [
                    {
                        "id": "s2-lm5-q1",
                        "difficulte": "medium",
                        "enonce": "Un gérant tire au hasard 10 estimations d'analystes parmi 100. La moyenne de l'échantillon est 3,35 $ alors que la vraie moyenne des 100 est 3,42 $. Cet écart s'appelle :",
                        "choix": [
                            "Data mining",
                            "Erreur d'échantillonnage (Sampling error)",
                            "Biais de survie (Survivorship bias)",
                        ],
                        "reponse_index": 1,
                        "explication": "Tirage aléatoire sans biais méthodologique : l'écart entre la statistique d'échantillon (3,35 $) et le paramètre réel (3,42 $) est par définition la sampling error.",
                    },
                    {
                        "id": "s2-lm5-q2",
                        "difficulte": "medium",
                        "enonce": "Une base de données de fonds communs supprime automatiquement les fonds ayant fait faillite. Quel biais fausse ton backtest ?",
                        "choix": [
                            "Biais de survie (Survivorship bias)",
                            "Biais look-ahead",
                            "Biais de période temporelle",
                        ],
                        "reponse_index": 0,
                        "explication": "Ne garder que les « survivants » fait disparaître les pires perdants et surestime artificiellement la performance moyenne.",
                    },
                    {
                        "id": "s2-lm5-q3",
                        "difficulte": "easy",
                        "enonce": "Selon le Théorème Central Limite, si l'on quadruple la taille de l'échantillon (n × 4), que devient l'erreur standard de la moyenne ?",
                        "choix": [
                            "Elle est divisée par 4",
                            "Elle est divisée par 2",
                            "Elle reste inchangée",
                        ],
                        "reponse_index": 1,
                        "explication": "Comme s_X̄ = s / √n, multiplier n par 4 divise l'erreur standard par √4 = 2.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Le biais caché qui fait croire que presque tous les fonds battent le marché 👀",
                    "script_reel_30s": "0-4s (Hook) : Tu vois une pub d'un fonds qui affiche +14 % par an sur 10 ans ? Méfie-toi du biais de survie.\n4-14s (Explication) : Les sociétés de gestion lancent souvent 10 fonds différents. 7 échouent et sont discrètement fermés ou fusionnés.\n14-24s (Impact) : Il ne reste que les 3 survivants sur les brochures. En finance CFA, exclure les perdants de l'historique gonfle artificiellement les stats.\n24-30s (CTA) : Demande toujours combien de fonds ont été fermés. Enregistre ce post pour rester lucide !",
                    "slides_carrousel": [
                        {
                            "slide": 1,
                            "titre": "Le Biais de Survie en Bourse 👻",
                            "texte": "Pourquoi les performances passées semblent toujours trop belles pour être vraies.",
                        },
                        {
                            "slide": 2,
                            "titre": "Ce que tu vois",
                            "texte": "Les 3 fonds stars qui affichent +15 %/an depuis 10 ans.",
                        },
                        {
                            "slide": 3,
                            "titre": "Ce qu'on te cache",
                            "texte": "Les 7 autres fonds lancés en même temps qui ont sous-performé et ont été fermés.",
                        },
                        {
                            "slide": 4,
                            "titre": "Le réflexe CFA ✅",
                            "texte": "Toujours vérifier si un backtest ou un classement inclut les fonds disparus.",
                        },
                    ],
                    "caption_hashtags": "#bourse #etf #finance #biaisdesurvie #cfa #investissement",
                },
            },
            {
                "id": "s2-lm6-hypothesis-testing",
                "titre": "Tests d'Hypothèses & P-Value",
                "sous_titre": "LM 6 • H0, Erreur de Type I/II & Seuil de significativité",
                "niveau": 6,
                "xp_reward": 70,
                "duree_estimee_min": 5,
                "source_files": ["S2/6.pptx", "S2/Q and A MQ 240118.docx"],
                "fiche_technique": {
                    "resume": "Un test d'hypothèse vérifie si une surperformance (alpha) est réelle ou due au hasard. Règle d'or : si p-value < α, on rejette l'hypothèse nulle H0 !",
                    "points_cles": [
                        "H0 (hypothèse nulle) : ce qu'on cherche à rejeter (contient toujours le signe =, ≤ ou ≥).",
                        "Erreur de Type I (α) : rejeter H0 alors qu'elle est vraie (« faux positif »).",
                        "Erreur de Type II (β) : ne pas rejeter H0 alors qu'elle est fausse (« faux négatif »).",
                        "Puissance du test (Power) = 1 - β : probabilité de rejeter correctement une H0 fausse.",
                        "P-value : plus petit seuil α auquel on peut rejeter H0.",
                    ],
                    "formules_latex": [
                        {
                            "label": "Statistique de test (t-stat)",
                            "latex": "t = \\frac{\\bar{X} - \\mu_0}{s / \\sqrt{n}}",
                        },
                        {
                            "label": "Puissance d'un test",
                            "latex": "\\text{Power} = 1 - P(\\text{Erreur Type II}) = 1 - \\beta",
                        },
                    ],
                    "piege_cfa": "Règle réflexe d'examen : « If p is low, H0 must go ! » Exemple : p-value = 0,034 → on rejette à 5 % (0,034 < 0,05), mais PAS à 1 % (0,034 > 0,01).",
                },
                "questions_qcm": [
                    {
                        "id": "s2-lm6-q1",
                        "difficulte": "medium",
                        "enonce": "Un test d'hypothèse donne une p-value de 0,034. Quelle conclusion est exacte ?",
                        "choix": [
                            "On ne peut pas rejeter H0 au seuil de 5 %",
                            "On rejette H0 à 10 %, mais pas à 5 %",
                            "On rejette H0 au seuil de 5 %, mais pas au seuil de 1 %",
                        ],
                        "reponse_index": 2,
                        "explication": "Comme 0,01 < 0,034 < 0,05, la p-value est inférieure à 5 % (on rejette H0 à 5 %), mais supérieure à 1 % (on ne rejette pas à 1 %).",
                    },
                    {
                        "id": "s2-lm6-q2",
                        "difficulte": "easy",
                        "enonce": "Rejeter l'hypothèse nulle H0 alors qu'elle est en réalité vraie correspond à :",
                        "choix": [
                            "Une erreur de Type I (probabilité α)",
                            "Une erreur de Type II (probabilité β)",
                            "La puissance du test (1 - β)",
                        ],
                        "reponse_index": 0,
                        "explication": "Erreur de Type I = faux positif = rejeter une H0 vraie. Sa probabilité est le seuil de significativité α.",
                    },
                    {
                        "id": "s2-lm6-q3",
                        "difficulte": "medium",
                        "enonce": "Pour tester si le rendement moyen d'un fonds est strictement supérieur à 8 %, quelle est l'hypothèse nulle H0 ?",
                        "choix": ["H0 : μ > 8 %", "H0 : μ ≤ 8 %", "H0 : μ ≠ 8 %"],
                        "reponse_index": 1,
                        "explication": "L'égalité appartient TOUJOURS à H0. Ce qu'on veut prouver (μ > 8 %) va dans l'hypothèse alternative Ha.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Ton gérant de fonds a-t-il du talent ou juste de la chance ? La règle des 5 % 🎯",
                    "script_reel_30s": "0-4s (Hook) : Un trader bat le marché pendant 2 ans : génie ou coup de chance ? Les pros utilisent la p-value.\n4-14s (Explication) : On part du principe qu'il n'a aucun talent : c'est l'hypothèse nulle H0. Puis on calcule la probabilité d'obtenir ses résultats par pur hasard.\n14-24s (Règle) : Si cette probabilité — la p-value — est sous 5 %, le hasard devient peu crédible : on valide le signal. Au-dessus, c'est peut-être juste de la chance !\n24-30s (CTA) : Retiens la phrase du CFA : « If p is low, H0 must go ». Enregistre !",
                    "slides_carrousel": [
                        {
                            "slide": 1,
                            "titre": "Talent ou Coup de Chance ? 🎯",
                            "texte": "Comment les stats du CFA démasquent les faux génies de la bourse.",
                        },
                        {
                            "slide": 2,
                            "titre": "L'hypothèse de départ (H0)",
                            "texte": "On suppose toujours que la stratégie n'apporte aucun vrai alpha (rendement dû au hasard).",
                        },
                        {
                            "slide": 3,
                            "titre": "La P-Value expliquée simple",
                            "texte": "C'est la probabilité de voir une telle performance par pur hasard.",
                        },
                        {
                            "slide": 4,
                            "titre": "La barre des 5 %",
                            "texte": "p < 0,05 → résultat statistiquement significatif. p > 0,05 → reste sceptique !",
                        },
                    ],
                    "caption_hashtags": "#statistiques #cfa #finance #trading #alpha #bourse",
                },
            },
            {
                "id": "s2-lm7-linear-regression",
                "titre": "Régression Linéaire Simple & R²",
                "sous_titre": "LM 7 • Modèle de marché, Bêta & Coefficient de détermination",
                "niveau": 7,
                "xp_reward": 75,
                "duree_estimee_min": 5,
                "source_files": ["S2/7.pptx", "S2/Q and A MQ 240118.docx"],
                "fiche_technique": {
                    "resume": "La régression linéaire explique une variable dépendante Y (ex: rendement d'Apple) à partir d'une variable explicative X (ex: rendement du S&P 500). La pente b1 n'est autre que le Bêta !",
                    "points_cles": [
                        "Équation : Yi = b0 (ordonnée / alpha) + b1·Xi (pente / bêta) + εi (résidu).",
                        "Méthode OLS (Moindres Carrés Ordinaires) : minimise la somme des carrés des erreurs (SSE).",
                        "R² (Coefficient de détermination) : % de la variance de Y expliquée par X (= r² en régression simple).",
                        "Hypothèses clés : linéarité, homoscédasticité (variance constante des résidus), indépendance et normalité des résidus.",
                    ],
                    "formules_latex": [
                        {
                            "label": "Modèle de régression simple",
                            "latex": "Y_i = b_0 + b_1 X_i + \\varepsilon_i",
                        },
                        {
                            "label": "Estimation de la pente (Bêta)",
                            "latex": "\\hat{b}_1 = \\frac{\\text{Cov}(X, Y)}{\\text{Var}(X)}",
                        },
                        {
                            "label": "Coefficient de détermination R²",
                            "latex": "R^2 = \\frac{\\text{RSS}}{\\text{SST}} = 1 - \\frac{\\text{SSE}}{\\text{SST}}",
                        },
                    ],
                    "piege_cfa": "En régression simple (1 seule variable X), R² = r² (corrélation au carré) ET F-stat = t². Si r = -0,80, alors R² = (-0,80)² = 64 % (jamais négatif !).",
                },
                "questions_qcm": [
                    {
                        "id": "s2-lm7-q1",
                        "difficulte": "medium",
                        "enonce": "Dans une régression simple entre deux séries financières, la corrélation est r = -0,70. Quel est le coefficient de détermination R² ?",
                        "choix": ["-49 %", "49 %", "70 %"],
                        "reponse_index": 1,
                        "explication": "En régression linéaire simple, R² = r² = (-0,70)² = 0,49, soit 49 % de la variation de Y expliquée par X.",
                    },
                    {
                        "id": "s2-lm7-q2",
                        "difficulte": "easy",
                        "enonce": "Que minimise la méthode des Moindres Carrés Ordinaires (OLS) pour tracer la droite de régression ?",
                        "choix": [
                            "La somme des carrés des erreurs résiduelles (SSE)",
                            "La somme totale des carrés (SST)",
                            "La pente b1",
                        ],
                        "reponse_index": 0,
                        "explication": "OLS choisit b0 et b1 de façon à minimiser SSE = Σ(Yi - Ŷi)².",
                    },
                    {
                        "id": "s2-lm7-q3",
                        "difficulte": "medium",
                        "enonce": "Lorsque la variance des résidus εi n'est PAS constante selon les valeurs de X, quelle violation d'hypothèse observe-t-on ?",
                        "choix": [
                            "Homoscédasticité",
                            "Hétéroscédasticité",
                            "Multicolinéarité",
                        ],
                        "reponse_index": 1,
                        "explication": "L'hypothèse requise est l'homoscédasticité (variance constante). Sa violation est l'hétéroscédasticité, qui fausse les erreurs standards et tests t.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "D'où vient VRAIMENT le Bêta d'une action comme Tesla ou Apple ? 📈",
                    "script_reel_30s": "0-4s (Hook) : Tu vois « Bêta = 1,8 » sur Tesla mais tu sais d'où sort ce chiffre ? C'est une simple droite de régression.\n4-14s (Explication) : On trace les rendements du S&P 500 sur l'axe horizontal et ceux de Tesla sur l'axe vertical. Puis on trace la droite qui passe au plus près de tous les points.\n14-24s (Déclic) : La pente de cette droite, c'est le Bêta ! Si elle vaut 1,8, quand le marché bouge de 1 %, Tesla bouge en moyenne de 1,8 %.\n24-30s (CTA) : Maintenant tu sais lire le risque de marché comme un analyste CFA. Enregistre ce post !",
                    "slides_carrousel": [
                        {
                            "slide": 1,
                            "titre": "Le secret du Bêta (β) 📈",
                            "texte": "Comment une droite de niveau lycée mesure le risque d'une action à Wall Street.",
                        },
                        {
                            "slide": 2,
                            "titre": "Le nuage de points",
                            "texte": "Axe X : le marché (S&P 500). Axe Y : ton action (ex. Tesla).",
                        },
                        {
                            "slide": 3,
                            "titre": "La pente = Bêta",
                            "texte": "β = 1 : suit le marché. β > 1 : amplifie hausses ET baisses. β < 1 : action défensive.",
                        },
                        {
                            "slide": 4,
                            "titre": "Et le R² ?",
                            "texte": "Il dit quel % des mouvements de l'action s'explique par le marché (le reste = risque propre à l'entreprise).",
                        },
                    ],
                    "caption_hashtags": "#bourse #beta #cfa #finance #actions #regression",
                },
            },
        ],
    }

    for concept in curated["concepts"]:
        extra = S2_DEEP_LESSONS.get(concept["id"])
        if extra:
            concept["lexique"] = extra["lexique"]
            concept["lecon_slides"] = extra["lecon_slides"]

    return curated


def build_catalog() -> dict[str, Any]:
    """Construit l'index global des 8 dossiers CFA-Cours HEC."""
    modules_summary: list[dict[str, Any]] = []
    for folder_name, meta in sorted(MODULE_META.items(), key=lambda kv: kv[1]["ordre"]):
        folder = COURSES_DIR / folder_name
        file_count = 0
        if folder.exists():
            for dp, _, fns in os.walk(folder):
                for fn in fns:
                    rel = str((Path(dp) / fn).relative_to(folder))
                    if not is_duplicate_or_junk(rel):
                        file_count += 1
        module_json_path = MODULES_DIR / f"{meta['module_id']}.json"
        is_ready = module_json_path.exists()
        nb_concepts = 0
        if is_ready:
            loaded = json.loads(module_json_path.read_text(encoding="utf-8"))
            nb_concepts = len(loaded.get("concepts", []))

        modules_summary.append(
            {
                **meta,
                "dossier_source": folder_name,
                "nb_fichiers_uniques": file_count,
                "statut": "ready" if is_ready else "coming_soon",
                "nb_concepts": nb_concepts,
            }
        )
    return {
        "titre": "CFA Level 1 — Parcours HEC Montréal",
        "source_dir": "./CFA-Cours HEC",
        "modules": modules_summary,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extrait et structure les cours CFA HEC en JSON (App + Studio Insta)."
    )
    parser.add_argument(
        "--module",
        default="S2",
        help="Dossier à extraire (ex: S1, S2, S3... Défaut : S2).",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Extrait et génère tous les 8 modules CFA Level 1.",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="Liste uniquement les modules détectés dans ./CFA-Cours HEC.",
    )
    args = parser.parse_args()

    MODULES_DIR.mkdir(parents=True, exist_ok=True)
    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)

    if args.list:
        for folder_name, meta in sorted(MODULE_META.items(), key=lambda kv: kv[1]["ordre"]):
            print(f"{folder_name} -> {meta['module']} ({meta['module_fr']})")
        return

    targets = (
        [k for k, _ in sorted(MODULE_META.items(), key=lambda kv: kv[1]["ordre"])]
        if args.all
        else [args.module.upper()]
    )

    for folder_name in targets:
        print(f"📂 Extraction du module {folder_name}...")
        raw = scan_module_folder(folder_name)
        module_id = raw["meta"]["module_id"]

        raw_path = EXTRACTED_DIR / f"{module_id}_raw.json"
        raw_path.write_text(
            json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

        if folder_name == "S2":
            curated = build_s2_curated_module(raw)
        elif folder_name in ALL_CURATED_EXTRAS:
            curated = {
                **MODULE_META[folder_name],
                **ALL_CURATED_EXTRAS[folder_name],
                "stats_extraction": raw["stats"],
            }
        else:
            curated = None

        if curated is not None:
            out_path = MODULES_DIR / f"{module_id}.json"
            out_path.write_text(
                json.dumps(curated, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            nb_slides = sum(len(c.get("lecon_slides", [])) for c in curated["concepts"])
            nb_qcm = sum(len(c["questions_qcm"]) for c in curated["concepts"])
            print(
                f"   🚀 {out_path.relative_to(PROJECT_ROOT)} "
                f"({len(curated['concepts'])} chapitres, {nb_slides} slides, {nb_qcm} QCM)"
            )

    catalog = build_catalog()
    catalog_path = DATA_DIR / "catalog.json"
    catalog_path.write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"\n📚 Catalogue global mis à jour : {catalog_path.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
