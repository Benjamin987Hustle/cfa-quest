"""
Leçons interactives complètes en mode « Zéro prérequis » (slides pas à pas + lexique débutant)
pour les 7 Learning Modules du dossier S2 (Quantitative Methods — CFA Level 1 HEC Montréal).
"""

S2_DEEP_LESSONS = {
    "s2-lm1-tvm": {
        "lexique": [
            {
                "terme": "PV (Present Value / Valeur Présente)",
                "definition": "La somme d'argent que tu as AUJOURD'HUI dans ta poche ou que tu déposes au départ.",
            },
            {
                "terme": "FV (Future Value / Valeur Future)",
                "definition": "Ce que ton argent vaudra PLUS TARD une fois les intérêts ajoutés.",
            },
            {
                "terme": "Capitalisation (Compounding)",
                "definition": "L'effet boule de neige : tes intérêts gagnent à leur tour des intérêts.",
            },
            {
                "terme": "Actualisation (Discounting)",
                "definition": "Le chemin inverse : calculer combien vaut AUJOURD'HUI une somme que tu recevras dans 5 ans.",
            },
            {
                "terme": "EAR (Effective Annual Rate)",
                "definition": "Le VRAI taux annuel réel après avoir pris en compte la fréquence de versement des intérêts.",
            },
        ],
        "lecon_slides": [
            {
                "badge": "Slide 1 • L'intuition",
                "titre": "Pourquoi 100 $ aujourd'hui ≠ 100 $ dans 1 an ?",
                "type": "intuition",
                "explication": "Imagine que quelqu'un te propose un choix simple : recevoir 100 $ tout de suite, ou recevoir 100 $ dans exactement un an. Tout le monde choisit aujourd'hui — et ce n'est pas juste par impatience !",
                "analogie": "Avec 100 $ aujourd'hui, tu peux les placer (et gagner des intérêts) ou acheter des biens avant que l'inflation fasse monter les prix. Attendre 1 an te fait donc perdre une opportunité : c'est le « coût d'opportunité ».",
                "a_retenir": "Règle n°1 de toute la finance : un dollar aujourd'hui vaut TOUJOURS plus qu'un dollar demain.",
            },
            {
                "badge": "Slide 2 • De quoi est fait un taux ?",
                "titre": "Les 5 ingrédients cachés d'un taux d'intérêt",
                "type": "formule",
                "explication": "Quand une banque ou une entreprise t'emprunte de l'argent à 8 %, ce 8 % ne sort pas de nulle part. Il est composé de 5 briques empilées l'une sur l'autre :",
                "formule": {
                    "label": "Décomposition d'un taux nominal",
                    "latex": "r = r_{\\text{réel}} + \\text{IP} + \\text{DRP} + \\text{LP} + \\text{MP}",
                    "legende": [
                        {"symbole": "r_réel", "sens": "Taux réel sans risque : récompense minimale juste pour patienter"},
                        {"symbole": "IP", "sens": "Inflation Premium : compense la hausse des prix prévue"},
                        {"symbole": "DRP", "sens": "Default Risk Premium : risque que l'emprunteur ne rembourse pas"},
                        {"symbole": "LP", "sens": "Liquidity Premium : risque de ne pas pouvoir revendre vite au bon prix"},
                        {"symbole": "MP", "sens": "Maturity Premium : plus le prêt est long, plus l'incertitude grandit"},
                    ],
                },
                "a_retenir": "Plus un emprunteur est risqué ou plus le prêt est long, plus tu exiges un taux élevé pour compenser.",
            },
            {
                "badge": "Slide 3 • L'effet boule de neige",
                "titre": "Capitaliser vs Actualiser : les 2 sens du temps",
                "type": "analogie",
                "explication": "En finance, tu vas passer ta vie à voyager dans le temps sur une ligne chronologique :",
                "etapes": [
                    "Avancer vers le futur = CAPITALISER (Compounding) : tu multiplies par (1 + r)^N. Exemple : 100 $ à 10 % pendant 2 ans → 100 × 1,10 × 1,10 = 121 $.",
                    "Revenir vers aujourd'hui = ACTUALISER (Discounting) : tu divises par (1 + r)^N. Exemple : 121 $ dans 2 ans à 10 % valent 121 / (1,10)² = 100 $ aujourd'hui.",
                ],
                "mini_defi": {
                    "question": "Vérifie ton intuition : si le taux d'intérêt augmente (ex: passe de 5 % à 10 %), que devient la valeur AUJOURD'HUI (PV) d'un billet de 1 000 $ que tu recevras dans 5 ans ?",
                    "options": [
                        "Elle diminue (car on divise par un chiffre plus grand)",
                        "Elle augmente",
                    ],
                    "bonne_reponse": 0,
                    "feedback": "Exact ! Plus le taux est haut, moins tu as besoin de déposer aujourd'hui pour atteindre 1 000 $ dans 5 ans — donc la valeur présente (PV) baisse.",
                },
            },
            {
                "badge": "Slide 4 • La formule clé",
                "titre": "Quand les intérêts tombent plusieurs fois par an",
                "type": "formule",
                "explication": "Souvent, une banque affiche un taux annuel (ex: 8 %/an), mais verse les intérêts chaque trimestre (m = 4) ou chaque mois (m = 12). Chaque petit versement commence tout de suite à générer ses propres intérêts !",
                "formule": {
                    "label": "Valeur future & Taux Effectif Annuel (EAR)",
                    "latex": "\\text{EAR} = \\left(1 + \\frac{r_s}{m}\\right)^{m} - 1",
                    "legende": [
                        {"symbole": "r_s", "sens": "Taux annuel affiché (nominal / stated rate), ex: 0,08 pour 8 %"},
                        {"symbole": "m", "sens": "Nombre de capitalisations par an (1 = annuel, 2 = semestriel, 4 = trimestriel, 12 = mensuel)"},
                        {"symbole": "EAR", "sens": "Vrai rendement annuel réel une fois l'effet boule de neige compté"},
                    ],
                },
                "a_retenir": "Si m > 1, le vrai taux (EAR) est TOUJOURS supérieur au taux affiché. En capitalisation continue (m → ∞), EAR = e^(r_s) - 1.",
            },
            {
                "badge": "Slide 5 • Exemple guidé pas à pas",
                "titre": "Comparer 3 placements comme à l'examen CFA",
                "type": "exemple",
                "explication": "Imaginons le vrai problème HEC : tu dois choisir le meilleur taux entre A (12 % continu), B (12,50 % annuel) et C (12,25 % trimestriel). Comment ne pas te faire piéger ?",
                "etapes": [
                    "Étape 1 — Ne compare JAMAIS les taux bruts directement : convertis les 3 en EAR.",
                    "Étape 2 — Placement A (continu) : EAR = e^(0,12) - 1 = 1,1275 - 1 = 12,75 %.",
                    "Étape 3 — Placement B (annuel, m = 1) : EAR = 12,50 % (rien ne change).",
                    "Étape 4 — Placement C (trimestriel, m = 4) : (1 + 0,1225 / 4)^4 - 1 = (1,030625)^4 - 1 = 12,82 %.",
                    "Verdict : C (12,82 %) bat B (12,50 %) et A (12,75 %) alors que son taux affiché semblait plus petit que B !",
                ],
                "a_retenir": "Avant de répondre à un QCM sur les taux, mets TOUJOURS tout en EAR ou ajuste bien r/m et N×m.",
            },
        ],
    },
    "s2-lm2-data-visualization": {
        "lexique": [
            {
                "terme": "Moyenne arithmétique",
                "definition": "La moyenne classique (somme divisée par le nombre). Utile pour prévoir 1 seule période, mais trompeuse sur plusieurs années.",
            },
            {
                "terme": "Moyenne géométrique",
                "definition": "Le VRAI taux de croissance composé par an d'un placement sur plusieurs périodes.",
            },
            {
                "terme": "Volatilité (Écart-type σ)",
                "definition": "Mesure à quel point les rendements d'une action font les montagnes russes autour de la moyenne.",
            },
            {
                "terme": "Skewness (Asymétrie)",
                "definition": "Indique si les événements extrêmes sont plutôt des gros krachs (skew négatif) ou des gros jackpots (skew positif).",
            },
            {
                "terme": "Kurtosis",
                "definition": "Mesure l'épaisseur des queues extrêmes : un excès de kurtosis > 0 signifie plus de krachs/explosions que prévu.",
            },
        ],
        "lecon_slides": [
            {
                "badge": "Slide 1 • Les types de données",
                "titre": "Comment les analystes rangent les données en finance ?",
                "type": "intuition",
                "explication": "Avant de faire des maths, il faut savoir ce qu'on regarde. En finance, tu vas croiser 3 grandes familles de tableaux de données :",
                "etapes": [
                    "Coupe transversale (Cross-sectional) : une PHOTO à un instant T. Exemple : le prix de toutes les actions du S&P 500 aujourd'hui à 16h.",
                    "Série temporelle (Time series) : un FILM d'une seule entreprise. Exemple : le prix d'Apple chaque jour de 2015 à 2025.",
                    "Données de Panel : un FILM de PLUSIEURS entreprises à la fois (les 500 entreprises sur 10 ans).",
                ],
                "a_retenir": "Photo de plusieurs actifs = Cross-sectional. Film d'un actif = Time series. Les deux = Panel.",
            },
            {
                "badge": "Slide 2 • Le piège de la moyenne",
                "titre": "Pourquoi +50 % puis -50 % te fait PERDRE de l'argent",
                "type": "analogie",
                "explication": "Si ton pote te dit « mon action a fait +50 % l'an 1 et -50 % l'an 2, donc en moyenne je suis à 0 % », il se trompe complètement ! Regarde ce qui arrive vraiment à un billet de 100 $ :",
                "etapes": [
                    "Départ : tu poses 100 $ sur la table.",
                    "Année 1 (+50 %) : tes 100 $ montent à 150 $.",
                    "Année 2 (-50 %) : tu perds la moitié de 150 $, il te reste 75 $ !",
                    "Bilan réel : tu as perdu 25 $ (-25 % au total), pas 0 % !",
                ],
                "mini_defi": {
                    "question": "Si ton portefeuille perd 50 % (passe de 100 $ à 50 $), de combien doit-il remonter pour revenir à 100 $ ?",
                    "options": ["+50 %", "+100 % (il doit doubler ! )"],
                    "bonne_reponse": 1,
                    "feedback": "Bravo ! Passer de 50 $ à 100 $ demande de gagner 50 $ sur une base de 50 $, soit +100 %. C'est pour ça que la volatilité détruit le rendement composé.",
                },
            },
            {
                "badge": "Slide 3 • La vraie moyenne des pros",
                "titre": "La Moyenne Géométrique décodée",
                "type": "formule",
                "explication": "Pour mesurer la vraie performance historique d'un fonds sur plusieurs années sans mentir, le CFA utilise la moyenne géométrique :",
                "formule": {
                    "label": "Moyenne géométrique (taux annuel composé)",
                    "latex": "R_G = \\left[(1 + R_1)(1 + R_2)\\cdots(1 + R_T)\\right]^{1/T} - 1",
                    "legende": [
                        {"symbole": "1 + R_t", "sens": "Facteur de croissance de l'année t (ex: +10 % → 1,10 ; -20 % → 0,80)"},
                        {"symbole": "T", "sens": "Nombre total d'années ou de périodes"},
                        {"symbole": "R_G", "sens": "Rendement annuel constant équivalent (toujours ≤ moyenne arithmétique dès qu'il y a de la volatilité)"},
                    ],
                },
                "a_retenir": "Plus un actif est volatil, plus sa moyenne géométrique tombe en dessous de sa moyenne arithmétique.",
            },
            {
                "badge": "Slide 4 • Au-delà de la moyenne",
                "titre": "Skewness & Kurtosis : repérer les risques de krach",
                "type": "intuition",
                "explication": "Deux placements peuvent avoir le même rendement moyen (+8 %) et la même volatilité, mais l'un peut te ruiner du jour au lendemain. Pourquoi ? À cause de la FORME de leurs rendements :",
                "etapes": [
                    "Asymétrie négative (Negative Skew) : plein de petits gains réguliers, mais de temps en temps un ÉNORME krach à gauche. Les valeurs extrêmes négatives tirent la moyenne vers le bas → Moyenne < Médiane < Mode.",
                    "Asymétrie positive (Positive Skew) : plein de petites pertes, mais parfois un énorme jackpot à droite (ex: billets de loterie, startups) → Moyenne > Médiane > Mode.",
                    "Excès de Kurtosis > 0 (Leptokurtic) : « queues épaisses » (fat tails) = les événements extrêmes arrivent bien plus souvent que dans les manuels.",
                ],
                "a_retenir": "Les investisseurs détestent l'asymétrie négative et le kurtosis élevé (risque de krach surprise).",
            },
            {
                "badge": "Slide 5 • Mesurer le rendement par unité de risque",
                "titre": "Le Ratio de Sharpe & le Coefficient de Variation",
                "type": "formule",
                "explication": "Gagner 15 % en prenant un risque fou n'est pas forcément mieux que gagner 10 % tranquillement. Voici comment les pros comparent deux placements équitablement :",
                "formule": {
                    "label": "Ratio de Sharpe (le plus célèbre en finance)",
                    "latex": "\\text{Sharpe} = \\frac{R_p - R_f}{\\sigma_p}",
                    "legende": [
                        {"symbole": "R_p", "sens": "Rendement de ton portefeuille"},
                        {"symbole": "R_f", "sens": "Taux sans risque (ex: bon du Trésor à 3–4 %)"},
                        {"symbole": "σ_p", "sens": "Volatilité (écart-type) du portefeuille"},
                    ],
                },
                "a_retenir": "Plus le ratio de Sharpe est ÉLEVÉ, mieux tu es récompensé pour chaque unité de stress/risque prise !",
            },
        ],
    },
    "s2-lm3-probability": {
        "lexique": [
            {
                "terme": "Probabilité conditionnelle P(A|B)",
                "definition": "La chance que A arrive SACHANT QUE B s'est déjà produit (la barre « | » se lit « sachant que »).",
            },
            {
                "terme": "Événements mutuellement exclusifs",
                "definition": "Deux résultats qui ne peuvent JAMAIS arriver en même temps (ex: Pile et Face sur un seul lancer).",
            },
            {
                "terme": "Événements indépendants",
                "definition": "Savoir que l'un est arrivé ne change RIEN aux chances de l'autre (ex: 2 lancers de dé séparés).",
            },
            {
                "terme": "Corrélation (ρ)",
                "definition": "Un score entre -1 et +1 qui dit si deux actions montent ensemble (+1), bougent en sens inverse (-1) ou sans lien (0).",
            },
            {
                "terme": "Théorème de Bayes",
                "definition": "La recette mathématique pour mettre à jour une estimation dès qu'une nouvelle info tombe.",
            },
        ],
        "lecon_slides": [
            {
                "badge": "Slide 1 • L'intuition",
                "titre": "Probabilité vs Cotes (Odds) : la différence simple",
                "type": "intuition",
                "explication": "En bourse, personne ne connaît l'avenir avec certitude : on raisonne toujours en probabilités (entre 0 et 1, soit 0 % à 100 %).",
                "analogie": "Si une action a 40 % de chances de monter (P = 0,40), elle a 60 % de chances de ne pas monter (1 - P = 0,60). Les « cotes en faveur » (Odds for) comparent simplement les chances de gagner contre les chances de perdre : 0,40 / 0,60 = 2 contre 3 !",
                "a_retenir": "Odds for E = P(E) / [1 - P(E)]. Si P = 0,40, les odds sont 2 contre 3 (et non 2 contre 5 !).",
            },
            {
                "badge": "Slide 2 • Le piège classique",
                "titre": "« Mutuellement exclusifs » ≠ « Indépendants »",
                "type": "piege",
                "explication": "90 % des débutants mélangent ces deux notions. Retiens cette image ultra simple :",
                "etapes": [
                    "Mutuellement exclusifs : « Si A arrive, B est IMPOSSIBLE ». Exemple : il est impossible de faire à la fois 2 et 5 sur un seul lancer de dé → P(A et B) = 0.",
                    "Indépendants : « Savoir que A est arrivé ne donne AUCUN indice sur B ». Exemple : faire 6 au premier lancer ne change pas les chances de faire 6 au deuxième → P(A et B) = P(A) × P(B).",
                ],
                "mini_defi": {
                    "question": "Si deux événements possibles sont mutuellement exclusifs, peuvent-ils être indépendants ?",
                    "options": [
                        "Non ! Car si l'un arrive, la proba de l'autre tombe à 0 — ils dépendent donc totalement l'un de l'autre.",
                        "Oui, toujours.",
                    ],
                    "bonne_reponse": 0,
                    "feedback": "Pile dans le mille ! C'est un piège favori du CFA Level 1.",
                },
            },
            {
                "badge": "Slide 3 • Mettre à jour sa conviction",
                "titre": "Le Théorème de Bayes expliqué sans mal de tête",
                "type": "formule",
                "explication": "Imagine que tu penses au départ qu'une entreprise a 30 % de chances de battre ses résultats. Soudain, son PDG rachète plein d'actions de sa propre boîte ! Bayes te permet de recalculer ta probabilité à froid :",
                "formule": {
                    "label": "Formule de Bayes",
                    "latex": "P(E \\mid I) = \\frac{P(I \\mid E) \\cdot P(E)}{P(I)}",
                    "legende": [
                        {"symbole": "P(E)", "sens": "Ta probabilité de départ AVANT la nouvelle (le Prior)"},
                        {"symbole": "P(I | E)", "sens": "Chances de voir cette info si ton scénario E est vrai"},
                        {"symbole": "P(I)", "sens": "Chances globales de voir cette info (tous scénarios confondus)"},
                        {"symbole": "P(E | I)", "sens": "Ta NOUVELLE probabilité mise à jour (le Posterior)"},
                    ],
                },
                "a_retenir": "Bayes = Croyance de départ × Force du nouvel indice / Fréquence globale de l'indice.",
            },
            {
                "badge": "Slide 4 • La magie de la diversification",
                "titre": "Pourquoi mélanger 2 actions réduit le risque ?",
                "type": "formule",
                "explication": "Si tu mets 50 % dans des parapluies (qui vendent quand il pleut) et 50 % dans des glaces (qui vendent quand il fait soleil), qu'il pleuve ou fasse beau, ton portefeuille reste super stable ! Voici les maths derrière :",
                "formule": {
                    "label": "Variance d'un portefeuille à 2 actifs",
                    "latex": "\\sigma_p^2 = w_A^2 \\sigma_A^2 + w_B^2 \\sigma_B^2 + 2 w_A w_B \\sigma_A \\sigma_B \\rho_{A,B}",
                    "legende": [
                        {"symbole": "w_A, w_B", "sens": "Poids (% investi) dans l'actif A et dans l'actif B"},
                        {"symbole": "σ_A, σ_B", "sens": "Volatilité de chaque actif pris seul"},
                        {"symbole": "ρ_{A,B}", "sens": "Corrélation entre -1 et +1. Dès que ρ < +1, la diversification réduit le risque !"},
                    ],
                },
                "a_retenir": "Si ρ = -1 (mouvements parfaitement opposés), on peut théoriquement réduire le risque du portefeuille à ZÉRO !",
            },
        ],
    },
    "s2-lm4-distributions": {
        "lexique": [
            {
                "terme": "Loi Normale (Courbe en cloche)",
                "definition": "Distribution symétrique centrée sur la moyenne μ, décrite par seulement 2 chiffres : sa moyenne μ et son écart-type σ.",
            },
            {
                "terme": "Z-score",
                "definition": "Distance d'une valeur par rapport à la moyenne, mesurée en nombre d'écarts-types.",
            },
            {
                "terme": "Loi Log-Normale",
                "definition": "Distribution toujours positive (> 0) et étirée vers la droite : utilisée pour modéliser les PRIX d'actions.",
            },
            {
                "terme": "Seuil critique (RL)",
                "definition": "Le rendement minimum vital en dessous duquel tu ne veux surtout pas tomber (ex: ne pas perdre d'argent → RL = 0 %).",
            },
        ],
        "lecon_slides": [
            {
                "badge": "Slide 1 • L'intuition",
                "titre": "La Courbe en Cloche : les 3 chiffres magiques",
                "type": "intuition",
                "explication": "La loi normale ressemble à une cloche symétrique : la plupart des résultats tombent près de la moyenne, et les événements extrêmes deviennent vite très rares.",
                "etapes": [
                    "± 1 écart-type (1σ) autour de la moyenne → contient ~68 % des cas.",
                    "± 1,96 écart-type (≈ 2σ) → contient ~95 % des cas (le repère le plus testé !).",
                    "± 2,58 écarts-types → contient ~99 % des cas.",
                ],
                "analogie": "Si un ETF rapporte en moyenne 8 %/an avec une volatilité σ = 10 %, alors 68 % du temps son rendement annuel tombera entre -2 % (8 - 10) et +18 % (8 + 10).",
                "a_retenir": "Mémorise ces 3 repères par cœur pour l'examen : 1σ = 68 %, 1,96σ = 95 %, 2,58σ = 99 %.",
            },
            {
                "badge": "Slide 2 • Le traducteur universel",
                "titre": "Le Z-score : comparer des pommes et des oranges",
                "type": "formule",
                "explication": "Comment savoir si une journée à +3 % sur le S&P 500 est plus exceptionnelle qu'une journée à +10 % sur le Bitcoin ? On les convertit sur la même règle graduée : le Z-score !",
                "formule": {
                    "label": "Formule du Z-score",
                    "latex": "Z = \\frac{X - \\mu}{\\sigma}",
                    "legende": [
                        {"symbole": "X", "sens": "La valeur observée (ex: +3 % aujourd'hui)"},
                        {"symbole": "μ", "sens": "La moyenne habituelle"},
                        {"symbole": "σ", "sens": "L'écart-type (volatilité habituelle)"},
                    ],
                },
                "a_retenir": "Un Z-score de +2 veut dire : « ce résultat est 2 écarts-types au-dessus de la moyenne » (très rare !).",
            },
            {
                "badge": "Slide 3 • Protéger son plancher",
                "titre": "Le Safety-First Ratio de Roy (SFRatio)",
                "type": "formule",
                "explication": "Imagine que tu dois financer ton projet dans 1 an et que tu ne peux SURTOUT pas descendre sous un rendement minimum RL = 4 %. Quel portefeuille choisir ?",
                "formule": {
                    "label": "Roy's Safety-First Ratio",
                    "latex": "\\text{SFRatio} = \\frac{E(R_p) - R_L}{\\sigma_p}",
                    "legende": [
                        {"symbole": "E(R_p)", "sens": "Rendement espéré moyen du portefeuille"},
                        {"symbole": "R_L", "sens": "Ton seuil plancher minimum (Threshold level)"},
                        {"symbole": "σ_p", "sens": "Volatilité du portefeuille"},
                    ],
                },
                "etapes": [
                    "Portefeuille A : E(R)=10 %, σ=12 % → SFRatio = (10 - 4) / 12 = 0,50.",
                    "Portefeuille B : E(R)=13 %, σ=20 % → SFRatio = (13 - 4) / 20 = 0,45.",
                    "On choisit A (0,50 > 0,45) car il a la PLUS FAIBLE probabilité de passer sous 4 % !",
                ],
                "a_retenir": "Règle simple : plus le SFRatio est GRAND, mieux ton plancher est protégé.",
            },
            {
                "badge": "Slide 4 • Normale vs Log-Normale",
                "titre": "Pourquoi le PRIX d'une action n'est jamais négatif",
                "type": "analogie",
                "explication": "Si tu achètes une action 100 $, le pire qui puisse arriver c'est qu'elle tombe à 0 $ (tu perds 100 %). Elle ne peut pas tomber à -200 $. En revanche, elle peut monter à +500 $, +1 000 $, sans limite !",
                "mini_defi": {
                    "question": "Donc pour modéliser le PRIX futur d'une action (toujours ≥ 0 et potentiel illimité à droite), quelle loi utilise-t-on ?",
                    "options": ["La loi Normale", "La loi Log-Normale"],
                    "bonne_reponse": 1,
                    "feedback": "Exact ! Loi Normale pour les rendements (qui peuvent être négatifs), Loi Log-Normale pour les prix d'actifs (bornés à 0).",
                },
                "a_retenir": "Prix d'action = Log-Normale (≥ 0, asymétrique à droite). Rendements continus = Normale.",
            },
        ],
    },
    "s2-lm5-sampling": {
        "lexique": [
            {
                "terme": "Population vs Échantillon",
                "definition": "La population = TOUTES les entreprises existantes. L'échantillon = le petit groupe qu'on étudie (ex: 50 entreprises).",
            },
            {
                "terme": "Erreur d'échantillonnage",
                "definition": "L'écart normal et inévitable entre la moyenne de ton petit échantillon et la vraie moyenne de toute la population.",
            },
            {
                "terme": "Erreur standard (Standard Error)",
                "definition": "Mesure la précision de ta moyenne d'échantillon : plus ton échantillon n est grand, plus elle est petite.",
            },
            {
                "terme": "Biais de survie (Survivorship Bias)",
                "definition": "N'observer que les gagnants qui existent encore en oubliant tous les fonds/entreprises qui ont fait faillite.",
            },
        ],
        "lecon_slides": [
            {
                "badge": "Slide 1 • L'intuition",
                "titre": "Goûter la soupe sans boire toute la marmite",
                "type": "analogie",
                "explication": "Pour savoir si une soupe est assez salée, tu ne bois pas toute la marmite : tu goûtes une cuillère (un échantillon) après avoir bien mélangé (tirage aléatoire).",
                "etapes": [
                    "Si tu goûtes 1 seule cuillère, tu peux tomber par hasard sur un morceau plus salé : c'est l'erreur d'échantillonnage (sampling error).",
                    "Échantillonnage stratifié (Stratified) : tu découpes d'abord en sous-groupes (ex: Tech, Santé, Banques) puis tu pioches proportionnellement dans chacun pour être sûr que tout le monde est représenté !",
                ],
                "a_retenir": "Un bon échantillon aléatoire ou stratifié représente fidèlement la population sans coûter une fortune.",
            },
            {
                "badge": "Slide 2 • Le super-pouvoir des stats",
                "titre": "Le Théorème Central Limite (TCL) en 1 phrase",
                "type": "formule",
                "explication": "Même si les données de départ ont une forme bizarre, dès que la taille de ton échantillon est assez grande (n ≥ 30), la moyenne de ton échantillon suit une belle courbe en cloche (loi normale) !",
                "formule": {
                    "label": "Erreur standard de la moyenne",
                    "latex": "s_{\\bar{X}} = \\frac{s}{\\sqrt{n}}",
                    "legende": [
                        {"symbole": "s", "sens": "Écart-type (dispersion) observé dans ton échantillon"},
                        {"symbole": "n", "sens": "Taille de l'échantillon (nombre d'observations)"},
                        {"symbole": "√n", "sens": "Racine carrée de n : c'est elle qui réduit l'erreur quand n grandit"},
                    ],
                },
                "mini_defi": {
                    "question": "Si tu veux diviser ton erreur d'estimation par 2, par combien dois-tu multiplier la taille de ton échantillon n ?",
                    "options": ["Par 2", "Par 4 (car √4 = 2 ! )"],
                    "bonne_reponse": 1,
                    "feedback": "Bravo ! C'est un classique du CFA : comme n est sous la racine carrée, il faut 4× plus de données pour 2× plus de précision.",
                },
            },
            {
                "badge": "Slide 3 • Les 3 biais mortels en bourse",
                "titre": "Ne te fais jamais avoir par un faux backtest",
                "type": "piege",
                "explication": "En finance, presque toutes les stratégies « miracles » sur le papier sont victimes de l'un de ces 3 biais :",
                "etapes": [
                    "Biais de survie (Survivorship Bias) : tester une stratégie uniquement sur les entreprises encore en vie aujourd'hui en ignorant celles qui ont fait faillite → gonfle artificiellement les gains !",
                    "Biais Look-Ahead : utiliser dans une simulation une info qui n'était PAS encore publiée à cette date (ex: résultats annuels connus en mars mais utilisés dès le 1er janvier).",
                    "Data Snooping / Data Mining : tester 500 indicateurs sur le passé jusqu'à ce qu'un marche par pur coup de chance.",
                ],
                "a_retenir": "Si un backtest semble trop beau pour être vrai, cherche immédiatement le biais de survie ou le look-ahead bias.",
            },
        ],
    },
    "s2-lm6-hypothesis-testing": {
        "lexique": [
            {
                "terme": "H0 (Hypothèse Nulle)",
                "definition": "Le statu quo (« rien de spécial / pas de talent ») qu'on présume vrai tant qu'on n'a pas prouvé le contraire.",
            },
            {
                "terme": "Ha (Hypothèse Alternative)",
                "definition": "Ce que le chercheur ou l'analyste essaie de prouver (ex: « ce fonds bat vraiment le marché »).",
            },
            {
                "terme": "Seuil α (Alpha / Significance level)",
                "definition": "Le niveau de risque d'erreur qu'on accepte (en général 5 %, soit 0,05).",
            },
            {
                "terme": "P-value",
                "definition": "La probabilité d'observer un résultat aussi extrême par PUR HASARD si H0 était vraie.",
            },
        ],
        "lecon_slides": [
            {
                "badge": "Slide 1 • L'analogie du tribunal",
                "titre": "Un test d'hypothèse = un procès au tribunal ⚖️",
                "type": "analogie",
                "explication": "Oublie le jargon : un test statistique fonctionne EXACTEMENT comme un procès pénal :",
                "etapes": [
                    "H0 (Hypothèse nulle) = « L'accusé est innocent » (en finance : ce trader n'a aucun vrai talent, c'est du hasard). H0 contient TOUJOURS le signe « = », « ≤ » ou « ≥ ».",
                    "Ha (Hypothèse alternative) = « L'accusé est coupable » (ce trader génère un vrai alpha > 0).",
                    "On ne rejette H0 que si les preuves sont accablantes (au-delà du doute raisonnable : souvent seuil α = 5 %).",
                ],
                "a_retenir": "H0 porte toujours l'égalité (=, ≤, ≥). Ha est ce que tu cherches à démontrer.",
            },
            {
                "badge": "Slide 2 • Les 2 erreurs possibles",
                "titre": "Erreur Type I vs Erreur Type II (zéro confusion)",
                "type": "piege",
                "explication": "Au tribunal comme en finance, le juge peut se tromper de deux façons :",
                "etapes": [
                    "Erreur de Type I (probabilité = α) : condamner un INNOCENT = rejeter H0 alors qu'elle était vraie (« faux positif »).",
                    "Erreur de Type II (probabilité = β) : relâcher un COUPABLE = ne pas rejeter H0 alors qu'elle était fausse (« faux négatif »).",
                    "Puissance du test (Power = 1 - β) : la capacité du test à bien condamner un vrai coupable (rejeter une H0 fausse).",
                ],
                "a_retenir": "Type I = α = faux positif (rejeter une H0 vraie). Power = 1 - β.",
            },
            {
                "badge": "Slide 3 • La règle magique de la P-Value",
                "titre": "« If p is low, H0 must go ! »",
                "type": "exemple",
                "explication": "La p-value est le chiffre le plus simple à lire si tu retiens cette règle en 1 ligne : compare la p-value au seuil α demandé (10 %, 5 % ou 1 %).",
                "etapes": [
                    "Si p-value < α → les preuves sont assez fortes → ON REJETTE H0 !",
                    "Si p-value ≥ α → pas assez de preuves → on NE rejette PAS H0.",
                    "Exemple exact d'examen HEC : p-value = 0,034 (soit 3,4 %).",
                    "• Au seuil 10 % (0,10) : 0,034 < 0,10 → On rejette H0.",
                    "• Au seuil 5 % (0,05) : 0,034 < 0,05 → On rejette H0.",
                    "• Au seuil 1 % (0,01) : 0,034 > 0,01 → On NE rejette PAS H0 !",
                ],
                "mini_defi": {
                    "question": "Si un test donne p-value = 0,02, rejette-t-on H0 au seuil de 5 % ?",
                    "options": ["Oui (car 0,02 < 0,05)", "Non"],
                    "bonne_reponse": 0,
                    "feedback": "Parfait ! 2 % est inférieur à 5 %, donc le hasard est peu probable : on rejette H0 à 5 % (mais pas à 1 %).",
                },
            },
            {
                "badge": "Slide 4 • La formule",
                "titre": "Comment calcule-t-on la statistique de test (t-stat) ?",
                "type": "formule",
                "explication": "La statistique de test mesure simplement l'écart entre ce que tu observes et ce que dit H0, divisé par le bruit (l'erreur standard) :",
                "formule": {
                    "label": "Statistique t (Signal / Bruit)",
                    "latex": "t = \\frac{\\bar{X} - \\mu_0}{s / \\sqrt{n}}",
                    "legende": [
                        {"symbole": "X̄", "sens": "Moyenne observée dans ton échantillon"},
                        {"symbole": "μ_0", "sens": "Valeur supposée par H0 (ex: 0 % d'alpha)"},
                        {"symbole": "s / √n", "sens": "Erreur standard (le bruit statistique)"},
                    ],
                },
                "a_retenir": "Plus |t| est grand (souvent > 2 en règle rapide), plus le signal dépasse le bruit et plus la p-value est petite.",
            },
        ],
    },
    "s2-lm7-linear-regression": {
        "lexique": [
            {
                "terme": "Variable dépendante (Y)",
                "definition": "Ce qu'on essaie d'expliquer ou de prédire (ex: le rendement de l'action Tesla).",
            },
            {
                "terme": "Variable indépendante (X)",
                "definition": "Le facteur explicatif (ex: le rendement du marché S&P 500).",
            },
            {
                "terme": "OLS (Moindres Carrés Ordinaires)",
                "definition": "La méthode mathématique qui trace la droite la plus proche possible de tous les points en minimisant les erreurs au carré (SSE).",
            },
            {
                "terme": "R² (Coefficient de détermination)",
                "definition": "Pourcentage des mouvements de Y qui s'explique par X (entre 0 % et 100 %).",
            },
            {
                "terme": "Hétéroscédasticité",
                "definition": "Mot savant pour dire que les erreurs de ta droite ne sont pas régulières (elles s'élargissent en éventail).",
            },
        ],
        "lecon_slides": [
            {
                "badge": "Slide 1 • L'intuition",
                "titre": "Tracer une droite pour expliquer la bourse",
                "type": "analogie",
                "explication": "Tu as sûrement remarqué que quand le S&P 500 monte, Apple et Tesla montent souvent aussi. La régression linéaire consiste simplement à tracer la MEILLEURE droite à travers un nuage de points pour quantifier cette relation.",
                "etapes": [
                    "Axe horizontal (X) : la cause / variable explicative (ex: rendement du S&P 500).",
                    "Axe vertical (Y) : l'effet / variable expliquée (ex: rendement de Tesla).",
                    "L'écart vertical entre chaque vrai point et la droite s'appelle le résidu (l'erreur ε).",
                ],
                "a_retenir": "La méthode OLS choisit la droite qui minimise la somme des carrés des erreurs (SSE).",
            },
            {
                "badge": "Slide 2 • L'équation décodée",
                "titre": "Alpha et Bêta sortent directement de cette droite !",
                "type": "formule",
                "explication": "Tu as déjà vu « y = ax + b » au lycée ? En finance CFA, c'est exactement la même équation — sauf que la pente s'appelle le Bêta !",
                "formule": {
                    "label": "Modèle de régression linéaire simple",
                    "latex": "Y_i = b_0 + b_1 X_i + \\varepsilon_i",
                    "legende": [
                        {"symbole": "b_0", "sens": "Ordonnée à l'origine (Intercept) : valeur de Y quand X = 0 (l'Alpha)"},
                        {"symbole": "b_1", "sens": "La pente : de combien bouge Y quand X bouge de +1 % (le Bêta !)"},
                        {"symbole": "ε_i", "sens": "Résidu : tout ce que la droite n'explique pas (risque propre à l'entreprise)"},
                    ],
                },
                "a_retenir": "Si b1 = 1,5 : quand le marché fait +1 %, l'action fait en moyenne +1,5 % (et -1,5 % si le marché baisse de 1 %).",
            },
            {
                "badge": "Slide 3 • La qualité de la droite : R²",
                "titre": "R² : ta droite explique-t-elle vraiment quelque chose ?",
                "type": "formule",
                "explication": "On peut toujours tracer une droite sur n'importe quel nuage de points. Le R² te dit si cette droite est fiable ou inutile (de 0 % = aucun lien, à 100 % = tous les points pile sur la droite).",
                "formule": {
                    "label": "R² en régression simple",
                    "latex": "R^2 = \\frac{\\text{RSS}}{\\text{SST}} = r^2",
                    "legende": [
                        {"symbole": "RSS", "sens": "Variation EXPLIQUÉE par la droite (Regression Sum of Squares)"},
                        {"symbole": "SSE", "sens": "Variation NON expliquée / erreurs (Sum of Squared Errors)"},
                        {"symbole": "SST", "sens": "Variation TOTALE = RSS + SSE"},
                        {"symbole": "r²", "sens": "En régression simple, R² est juste la corrélation r au carré !"},
                    ],
                },
                "mini_defi": {
                    "question": "Piège classique : si la corrélation entre X et Y est r = -0,70, que vaut R² ?",
                    "options": ["-49 %", "+49 % (un carré est toujours positif ! )"],
                    "bonne_reponse": 1,
                    "feedback": "Exact ! (-0,70)² = +0,49, soit 49 %. Un R² n'est JAMAIS négatif !",
                },
            },
            {
                "badge": "Slide 4 • Les 4 règles du jeu",
                "titre": "Quand la régression devient-elle peu fiable ?",
                "type": "piege",
                "explication": "Pour avoir le droit de faire confiance aux tests statistiques d'une régression, 4 hypothèses doivent tenir :",
                "etapes": [
                    "1. Linéarité : la vraie relation ressemble bien à une droite (pas à un U).",
                    "2. Homoscédasticité : la taille des erreurs reste constante le long de la droite. Sinon → « Hétéroscédasticité » (erreurs en cône/éventail) !",
                    "3. Indépendance : les erreurs d'aujourd'hui ne dépendent pas des erreurs d'hier.",
                    "4. Normalité : les erreurs résiduelles suivent approximativement une loi normale.",
                ],
                "a_retenir": "Retiens le mot « Hétéroscédasticité » = variance des erreurs NON constante (piège ultra fréquent au CFA L1).",
            },
        ],
    },
}
