"""
Modules curatés CFA Level 1 (HEC Montréal) — Partie 2 : S7 (Fixed Income), S8 (Portfolio/Dérivés/Alts), S9 (FSA).
Chaque chapitre inclut : lecon_slides (zéro prérequis), lexique, fiche_technique, 3 QCM, angle_instagram.
"""

MODULES_PART_2 = {
    "S7": {
        "dossier_source": "S7",
        "concepts": [
            {
                "id": "s7-lm1-bond-basics",
                "titre": "Anatomie d'une Obligation & Prix vs Taux",
                "sous_titre": "LM 1 à 6 • Coupon, Nominal, Par/Premium/Discount & YTM",
                "niveau": 1,
                "xp_reward": 55,
                "duree_estimee_min": 4,
                "source_files": ["S7/1.pptx", "S7/2.pptx", "S7/6.pptx"],
                "lexique": [
                    {"terme": "Obligation (Bond)", "definition": "Un prêt que TU fais à un État ou une entreprise : ils te versent des intérêts réguliers (coupons) et te remboursent ton capital (nominal) à l'échéance."},
                    {"terme": "Coupon", "definition": "L'intérêt fixe versé chaque année ou semestre (ex: 5 % sur 1 000 $ = 50 $/an)."},
                    {"terme": "YTM (Yield to Maturity)", "definition": "Le rendement annuel réel que tu obtiens si tu achètes l'obligation aujourd'hui et la gardes jusqu'au bout."},
                ],
                "lecon_slides": [
                    {
                        "badge": "Slide 1 • L'intuition",
                        "titre": "La balançoire magique : quand les taux montent, les prix BAISSENT !",
                        "type": "analogie",
                        "explication": "C'est LA règle n°1 du marché obligataire qui surprend tous les débutants : le prix d'une obligation et les taux d'intérêt bougent TOUJOURS en sens inverse !",
                        "analogie": "Tu détiens une vieille obligation qui paie 3 % de coupon. Demain, les taux grimpent et les nouvelles obligations paient 6 %. Plus personne ne veut acheter ta vieille obligation à 100 $ : tu es obligé de baisser son prix (ex: à 85 $) pour la revendre !",
                        "a_retenir": "Taux ↑ ⇒ Prix obligation ↓. Taux ↓ ⇒ Prix obligation ↑.",
                    },
                    {
                        "badge": "Slide 2 • Pair, Prime ou Décote ?",
                        "titre": "Lire le prix d'une obligation en 3 secondes",
                        "type": "exemple",
                        "explication": "Compare simplement le taux de coupon de ton obligation au rendement actuel du marché (YTM) :",
                        "etapes": [
                            "Coupon = YTM → Prix = 100 % du nominal (au PAIR / Par).",
                            "Coupon > YTM → ton obligation paie mieux que le marché → elle se vend PLUS cher que 100 % (à PRIME / Premium).",
                            "Coupon < YTM → ton obligation paie moins bien → elle se vend MOINS cher que 100 % (à DÉCOTE / Discount).",
                        ],
                        "mini_defi": {
                            "question": "Une obligation paie un coupon de 4 %, alors que les taux du marché (YTM) pour le même risque sont à 6 %. Se négocie-t-elle au-dessus ou en dessous de sa valeur nominale ?",
                            "options": [
                                "En dessous (à décote / Discount), car son coupon de 4 % est moins attractif que 6 %.",
                                "Au-dessus (à prime / Premium).",
                            ],
                            "bonne_reponse": 0,
                            "feedback": "Exact ! Coupon (4 %) < YTM (6 %) ⇒ prix < nominal (Discount).",
                        },
                    },
                    {
                        "badge": "Slide 3 • La formule de valorisation",
                        "titre": "Comment calcule-t-on le prix exact d'une obligation ?",
                        "type": "formule",
                        "explication": "C'est simplement la somme actualisée de tous ses futurs coupons + le remboursement final (Nominal FV) :",
                        "formule": {
                            "label": "Prix d'une obligation à taux fixe",
                            "latex": "P = \\sum_{t=1}^{N} \\frac{\\text{Coupon}}{(1 + r)^t} + \\frac{\\text{FV}}{(1 + r)^N}",
                            "legende": [
                                {"symbole": "Coupon", "sens": "Intérêt versé à chaque période"},
                                {"symbole": "FV", "sens": "Valeur nominale remboursée à la fin (souvent 100 ou 1 000 $)"},
                                {"symbole": "r", "sens": "Taux de rendement du marché (YTM par période)"},
                            ],
                        },
                        "a_retenir": "À l'approche de l'échéance, le prix de toute obligation (sans défaut) revient progressivement vers 100 % du nominal (« Pull to Par »).",
                    },
                ],
                "fiche_technique": {
                    "resume": "Une obligation est un titre de dette dont le prix varie en sens inverse des taux d'intérêt. Son prix égale la valeur actualisée de ses coupons et de son principal.",
                    "points_cles": [
                        "Relation inverse : Taux ↑ ⇒ Prix ↓ (et inversement).",
                        "Coupon > YTM → Premium ; Coupon = YTM → Par ; Coupon < YTM → Discount.",
                        "Full Price (Dirty) = Flat Price (Clean) + Intérêts courus (Accrued Interest).",
                        "Obligation Callable (rachetable par l'émetteur) vaut MOINS cher qu'une obligation normale ; Putable vaut PLUS cher.",
                    ],
                    "formules_latex": [
                        {"label": "Prix d'une obligation", "latex": "P = \\sum_{t=1}^{N} \\frac{C}{(1+r)^t} + \\frac{\\text{FV}}{(1+r)^N}"}
                    ],
                    "piege_cfa": "Sur les marchés, le prix affiché est le Flat Price (Clean), mais ce que tu PAIE réellement à l'acheteur est le Full Price (Clean + intérêts courus depuis le dernier coupon).",
                },
                "questions_qcm": [
                    {
                        "id": "s7-lm1-q1",
                        "difficulte": "easy",
                        "enonce": "Une obligation a un coupon de 7 % et un rendement à l'échéance (YTM) de 5 %. Comment se négocie-t-elle ?",
                        "choix": ["À prime (au-dessus du pair)", "Au pair", "À décote (en dessous du pair)"],
                        "reponse_index": 0,
                        "explication": "Comme Coupon (7 %) > YTM (5 %), l'obligation est plus généreuse que le marché et se vend donc au-dessus du pair (Premium).",
                    },
                    {
                        "id": "s7-lm1-q2",
                        "difficulte": "medium",
                        "enonce": "Si la Banque Centrale remonte brutalement les taux d'intérêt, que se passe-t-il pour le prix des obligations existantes à taux fixe ?",
                        "choix": ["Leur prix augmente", "Leur prix baisse", "Leur prix ne bouge pas"],
                        "reponse_index": 1,
                        "explication": "Relation inverse fondamentale : hausse des taux = actualisation plus forte = baisse du prix des obligations existantes.",
                    },
                    {
                        "id": "s7-lm1-q3",
                        "difficulte": "medium",
                        "enonce": "Par rapport à une obligation classique identique, une obligation « Callable » (rachetable par l'émetteur avant l'échéance) offre généralement :",
                        "choix": [
                            "Un rendement (YTM) plus élevé et un prix plus bas",
                            "Un prix plus élevé et un rendement plus bas",
                            "Exactement le même prix",
                        ],
                        "reponse_index": 0,
                        "explication": "L'option de rachat avantage l'émetteur (qui rappellera la dette si les taux baissent) : l'investisseur exige donc un prix plus bas (rendement plus élevé).",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Pourquoi les obligations « sans risque » ont chuté de 20 % quand les taux ont monté 📉",
                    "script_reel_30s": "0-4s (Hook) : Beaucoup ont cru que les obligations étaient sans risque… jusqu'à voir leur ETF obligataire chuter quand les taux ont grimpé.\n4-14s (Explication) : Imagine une obligation qui paie 2 %. Si demain les taux passent à 5 %, personne ne veut racheter ton vieux 2 % au prix fort.\n14-24s (Règle) : Tu dois brader son prix pour que son rendement rejoigne 5 %. C'est la balançoire : Taux ↑ = Prix ↓ !\n24-30s (CTA) : L'inverse est aussi vrai quand les taux baissent. Enregistre ce Reel pour comprendre les obligations !",
                    "slides_carrousel": [
                        {"slide": 1, "titre": "La balançoire des obligations ⚖️", "texte": "Pourquoi le prix d'une obligation baisse quand les taux montent."},
                        {"slide": 2, "titre": "L'exemple simple", "texte": "Ton obligation paie 2 %, le marché paie 5 % → ton prix doit baisser."},
                        {"slide": 3, "titre": "Pair, Prime, Décote", "texte": "Coupon > Taux → Prime. Coupon < Taux → Décote."},
                        {"slide": 4, "titre": "À retenir", "texte": "Si tu gardes jusqu'à l'échéance sans défaut, tu récupères toujours 100 % du nominal."},
                    ],
                    "caption_hashtags": "#obligations #fixedincome #taux #cfa #finance #bourse",
                },
            },
            {
                "id": "s7-lm2-duration-convexity",
                "titre": "Risque de Taux : Duration & Convexité",
                "sous_titre": "LM 10, 11 & 12 • Mesurer la sensibilité d'une obligation aux taux",
                "niveau": 2,
                "xp_reward": 65,
                "duree_estimee_min": 5,
                "source_files": ["S7/10.pptx", "S7/11.pptx", "S7/12.pptx"],
                "lexique": [
                    {"terme": "Duration Modifiée (ModDur)", "definition": "Le % approximatif dont le prix d'une obligation bouge lorsque les taux varient de 1 %."},
                    {"terme": "Convexité (Convexity)", "definition": "La courbure « bonus » qui fait que ton obligation monte un peu PLUS que prévu quand les taux baissent, et baisse un peu MOINS que prévu quand les taux montent !"},
                ],
                "lecon_slides": [
                    {
                        "badge": "Slide 1 • L'intuition",
                        "titre": "La Duration : le thermomètre de sensibilité aux taux",
                        "type": "intuition",
                        "explication": "Si une obligation a une Duration Modifiée de 8, cela veut dire tout simplement : « si les taux montent de +1 %, son prix va chuter d'environ -8 % » (et si les taux baissent de -1 %, son prix grimpe de +8 % !).",
                        "etapes": [
                            "Plus l'échéance est LONGUE (ex: 30 ans vs 2 ans) → plus la Duration est grande (très sensible !).",
                            "Plus le coupon est FAIBLE (ex: zéro-coupon) → plus la Duration est grande (tu attends tout ton argent à la toute fin).",
                            "Plus le YTM de départ est BAS → plus la Duration est grande.",
                        ],
                        "a_retenir": "Règle simple : échéance longue + petit coupon = grosse Duration = gros mouvements de prix !",
                    },
                    {
                        "badge": "Slide 2 • La formule star du CFA",
                        "titre": "Estimer la variation de prix avec Duration + Convexité",
                        "type": "formule",
                        "explication": "Pour les petits mouvements de taux, la Duration suffit. Pour les gros mouvements, on ajoute la Convexité (toujours positive pour une obligation classique) :",
                        "formule": {
                            "label": "Variation approximative du prix obligataire",
                            "latex": "\\%\\Delta P \\approx -\\text{ModDur} \\cdot \\Delta y + \\frac{1}{2} \\cdot \\text{Convexity} \\cdot (\\Delta y)^2",
                            "legende": [
                                {"symbole": "ModDur", "sens": "Duration Modifiée (sensibilité linéaire, avec signe MOINS devant !)"},
                                {"symbole": "Δy", "sens": "Variation du taux en décimal (ex: +1 % → +0,01 ; -0,5 % → -0,005)"},
                                {"symbole": "Convexity", "sens": "Effet de courbure : toujours un BONUS positif pour une obligation sans option"},
                            ],
                        },
                        "mini_defi": {
                            "question": "Une obligation a ModDur = 6 et Convexity = 50. Si les taux montent de +1 % (Δy = +0,01), quel est son %ΔP approximatif ?",
                            "options": [
                                "-5,75 % (-6 % + 0,5 × 50 × 0,0001 = -6 % + 0,25 %)",
                                "+6,25 %",
                            ],
                            "bonne_reponse": 0,
                            "feedback": "Magnifique ! La duration donne -6 %, et la convexité amortit la chute de +0,25 % → -5,75 % !",
                        },
                    },
                ],
                "fiche_technique": {
                    "resume": "La Duration Modifiée mesure la sensibilité linéaire d'une obligation aux variations de taux ; la Convexité corrige la courbure et joue en faveur de l'investisseur sur les obligations classiques.",
                    "points_cles": [
                        "Duration plus élevée si : maturité ↑, coupon ↓, YTM ↓.",
                        "Macaulay Duration d'une obligation zéro-coupon = exactement sa maturité !",
                        "Convexité positive : le prix monte PLUS quand les taux baissent qu'il ne baisse quand les taux montent.",
                        "Une obligation Callable peut avoir une convexité NÉGATIVE quand les taux baissent (prix plafonné au call price).",
                    ],
                    "formules_latex": [
                        {"label": "Effet Duration + Convexité", "latex": "\\%\\Delta P \\approx -\\text{ModDur} \\cdot \\Delta y + \\frac{1}{2}\\text{Conv}(\\Delta y)^2"},
                        {"label": "Lien ModDur & MacDur", "latex": "\\text{ModDur} = \\frac{\\text{MacDur}}{1 + y/m}"},
                    ],
                    "piege_cfa": "Ne jamais oublier le facteur 1/2 devant Convexity × (Δy)² et bien convertir Δy en décimal (1 % = 0,01) !",
                },
                "questions_qcm": [
                    {
                        "id": "s7-lm2-q1",
                        "difficulte": "medium",
                        "enonce": "Parmi ces 3 obligations de même maturité (10 ans), laquelle a la Duration la plus ÉLEVÉE ?",
                        "choix": [
                            "Obligation zéro-coupon (0 %)",
                            "Obligation à coupon 4 %",
                            "Obligation à coupon 8 %",
                        ],
                        "reponse_index": 0,
                        "explication": "Plus le coupon est faible, plus la totalité des cash-flows est reçue tard : la zéro-coupon a donc toujours la plus haute duration.",
                    },
                    {
                        "id": "s7-lm2-q2",
                        "difficulte": "medium",
                        "enonce": "Une obligation a ModDur = 7 et Convexity = 60. Les taux baissent de 1 % (Δy = -0,01). Quelle est la variation de prix estimée ?",
                        "choix": ["+7,30 %", "+6,70 %", "-7,30 %"],
                        "reponse_index": 0,
                        "explication": "%ΔP = -7 × (-0,01) + 0,5 × 60 × (-0,01)² = +7 % + 0,30 % = +7,30 %.",
                    },
                    {
                        "id": "s7-lm2-q3",
                        "difficulte": "hard",
                        "enonce": "Quelle obligation peut présenter une convexité NÉGATIVE lorsque les taux d'intérêt baissent fortement ?",
                        "choix": [
                            "Une obligation d'État zéro-coupon",
                            "Une obligation Callable (rachetable par l'émetteur)",
                            "Une obligation Putable",
                        ],
                        "reponse_index": 1,
                        "explication": "Quand les taux baissent, l'émetteur risque de racheter l'obligation au prix de rappel : son potentiel de hausse est plafonné (convexité négative).",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Comment les gérants obligataires savent EXACTEMENT combien ils vont gagner si la Fed baisse les taux 🎯",
                    "script_reel_30s": "0-4s (Hook) : La Fed baisse les taux de 1 % : comment savoir si ton ETF obligataire va faire +2 % ou +15 % ? Regarde la Duration.\n4-14s (Règle) : C'est ultra simple : une Duration de 10 veut dire qu'une baisse de taux de 1 % fait monter ton obligation d'environ +10 % !\n14-24s (Nuance) : Les obligations courtes (2 ans) bougent peu. Les obligations longues (20–30 ans) sont des fusées sensibles aux taux.\n24-30s (CTA) : Avant d'acheter un ETF obligataire, vérifie toujours sa Duration. Enregistre !",
                    "slides_carrousel": [
                        {"slide": 1, "titre": "La Duration expliquée en 30 sec 🎯", "texte": "Le chiffre clé pour choisir un ETF obligataire."},
                        {"slide": 2, "titre": "La règle magique", "texte": "Variation du prix ≈ -Duration × Variation des taux."},
                        {"slide": 3, "titre": "Courte vs Longue Duration", "texte": "Duration 2 = défensif. Duration 15 = fort pari sur la baisse des taux."},
                        {"slide": 4, "titre": "Bonus : la Convexité", "texte": "Sur une obligation classique, elle joue toujours en ta faveur !"},
                    ],
                    "caption_hashtags": "#obligations #duration #taux #cfa #etf #finance",
                },
            },
            {
                "id": "s7-lm3-credit-securitization",
                "titre": "Risque de Crédit, Spreads & Titrisation (ABS / MBS)",
                "sous_titre": "LM 14 à 19 • Investment Grade vs High Yield, ABS & Risque de prépaiement",
                "niveau": 3,
                "xp_reward": 60,
                "duree_estimee_min": 5,
                "source_files": ["S7/14.pptx", "S7/16.pptx", "S7/17.pptx", "S7/18.pptx", "S7/19.pptx", "S7/Produits structurés.pptx"],
                "lexique": [
                    {"terme": "Spread de crédit", "definition": "Le supplément de rendement exigé au-dessus d'une obligation d'État sans risque pour compenser le risque que l'entreprise fasse défaut."},
                    {"terme": "Investment Grade vs High Yield", "definition": "Investment Grade = notes solides (AAA à BBB-). High Yield (« Junk Bonds ») = notes BB+ et moins (plus risquées, coupons plus gros)."},
                    {"terme": "Titrisation (ABS / MBS)", "definition": "Regrouper des milliers de prêts (auto = ABS, hypothèques = MBS) dans une entité séparée (SPE) pour les découper en tranches de risque."},
                ],
                "lecon_slides": [
                    {
                        "badge": "Slide 1 • Le risque de défaut",
                        "titre": "Comment calcule-t-on la perte attendue sur une dette ?",
                        "type": "formule",
                        "explication": "Si une entreprise fait faillite, tu ne perds pas forcément 100 % : tu récupères souvent une partie (Taux de recouvrement). Le risque de crédit se résume en 1 multiplication :",
                        "formule": {
                            "label": "Perte attendue (Expected Loss)",
                            "latex": "\\text{Expected Loss} = \\text{POD} \\times \\text{LGD} = \\text{POD} \\times (1 - \\text{Recovery Rate})",
                            "legende": [
                                {"symbole": "POD", "sens": "Probabilité de défaut (ex: 2 % de chances de faillite)"},
                                {"symbole": "LGD", "sens": "Loss Given Default = % perdu SI défaut (= 1 - taux de recouvrement)"},
                            ],
                        },
                        "a_retenir": "Les obligations garanties (Senior Secured) ont le taux de recouvrement le plus élevé, et les dettes subordonnées le plus faible.",
                    },
                    {
                        "badge": "Slide 2 • Titrisation & Risque de prépaiement",
                        "titre": "MBS (Hypothèques) : Contraction vs Extension Risk",
                        "type": "piege",
                        "explication": "Dans un MBS (panier de prêts immobiliers), les propriétaires ont le droit de rembourser leur prêt plus tôt s'ils refinancent. Ça crée deux risques symétriques pour l'investisseur :",
                        "etapes": [
                            "Si les taux BAISSENT → tout le monde refinance vite → tu récupères ton cash trop tôt et dois le replacer à taux bas = Risque de CONTRACTION.",
                            "Si les taux MONTENT → personne ne refinance → ton argent reste coincé longtemps à un vieux taux faible = Risque d'EXTENSION.",
                        ],
                        "mini_defi": {
                            "question": "Quand les taux hypothécaires chutent fortement, quel risque frappe les détenteurs de MBS ?",
                            "options": [
                                "Risque de contraction (remboursements anticipés plus rapides que prévu)",
                                "Risque d'extension",
                            ],
                            "bonne_reponse": 0,
                            "feedback": "Exact ! Taux ↓ ⇒ refinancements ↑ ⇒ durée de vie qui se contracte (Contraction Risk).",
                        },
                    },
                ],
                "fiche_technique": {
                    "resume": "Le risque de crédit combine probabilité de défaut (POD) et perte en cas de défaut (LGD). La titrisation (ABS/MBS) isole un pool de créances via une SPE pour créer des tranches senior/subordonnées.",
                    "points_cles": [
                        "Investment Grade : ≥ BBB- (S&P) / Baa3 (Moody's). High Yield : ≤ BB+ / Ba1.",
                        "Spread ≈ POD × LGD (en première approximation annuelle).",
                        "SPE (Special Purpose Entity) : « bankruptcy-remote » (protégée si la banque d'origine fait faillite).",
                        "MBS : taux ↓ ⇒ Contraction risk ; taux ↑ ⇒ Extension risk.",
                    ],
                    "formules_latex": [
                        {"label": "Perte attendue (Crédit)", "latex": "\\text{EL} = \\text{POD} \\times (1 - \\text{RR})"}
                    ],
                    "piege_cfa": "En cas de faillite de la banque qui a créé le MBS/ABS, les créanciers de la banque ne peuvent PAS saisir les actifs de la SPE (« bankruptcy-remote »).",
                },
                "questions_qcm": [
                    {
                        "id": "s7-lm3-q1",
                        "difficulte": "easy",
                        "enonce": "Une obligation a une probabilité de défaut (POD) de 3 % et un taux de recouvrement estimé de 40 %. Quelle est la perte attendue (Expected Loss) ?",
                        "choix": ["1,20 %", "1,80 %", "3,00 %"],
                        "reponse_index": 1,
                        "explication": "LGD = 1 - 0,40 = 60 %. Expected Loss = 3 % × 60 % = 1,80 %.",
                    },
                    {
                        "id": "s7-lm3-q2",
                        "difficulte": "easy",
                        "enonce": "À partir de quelle note S&P une obligation passe-t-elle dans la catégorie High Yield (« Junk Bond ») ?",
                        "choix": ["AAA", "BBB-", "BB+ et en dessous"],
                        "reponse_index": 2,
                        "explication": "BBB- est la dernière marche Investment Grade ; BB+ et moins sont classés High Yield.",
                    },
                    {
                        "id": "s7-lm3-q3",
                        "difficulte": "medium",
                        "enonce": "Quel est le rôle principal d'une SPE (Special Purpose Entity) dans une titrisation ABS/MBS ?",
                        "choix": [
                            "Isoler légalement les créances pour les protéger d'une faillite de la banque d'origine",
                            "Garantir un rendement sans risque par l'État",
                            "Éviter de payer des coupons",
                        ],
                        "reponse_index": 0,
                        "explication": "La SPE est juridiquement indépendante (bankruptcy-remote), ce qui permet aux tranches seniors d'obtenir une meilleure note de crédit que la banque elle-même.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Les « Junk Bonds » expliqués en 30 secondes (et pourquoi certains les adorent) 💣",
                    "script_reel_30s": "0-4s (Hook) : On les appelle les « obligations pourries » (Junk Bonds), mais elles paient souvent 7 à 9 % par an. C'est quoi le piège ?\n4-14s (Explication) : Les agences notent les entreprises de AAA (ultra solide) à D (faillite). Sous BBB-, on passe en High Yield.\n14-24s (Compromis) : L'entreprise est plus endettée, donc elle t'offre un « spread de crédit » bien plus gros pour compenser le risque de défaut.\n24-30s (CTA) : Plus le taux promis est élevé, plus tu dois vérifier la solidité de l'emprunteur. Enregistre !",
                    "slides_carrousel": [
                        {"slide": 1, "titre": "Investment Grade vs Junk Bonds 💣", "texte": "Décoder les notes de crédit (AAA à D) comme au CFA."},
                        {"slide": 2, "titre": "La frontière magique : BBB-", "texte": "Au-dessus = solide (Investment Grade). En dessous = High Yield."},
                        {"slide": 3, "titre": "Le Spread de Crédit", "texte": "Le bonus de rendement qui rémunère le risque de faillite."},
                        {"slide": 4, "titre": "Attention aux récessions", "texte": "En crise, les spreads High Yield s'écartent fortement et les prix chutent."},
                    ],
                    "caption_hashtags": "#credit #junkbonds #obligations #cfa #finance",
                },
            },
        ],
    },
    "S8": {
        "dossier_source": "S8",
        "concepts": [
            {
                "id": "s8-lm1-capm-portfolio",
                "titre": "Gestion de Portefeuille : Diversification, CAPM & SML",
                "sous_titre": "LM 1 & 2 • Risque systématique vs spécifique & formule CAPM",
                "niveau": 1,
                "xp_reward": 60,
                "duree_estimee_min": 5,
                "source_files": ["S8/1.pptx", "S8/2.pptx", "S8/PF Management 2/1.pptx", "S8/PF Management 2/2.pptx"],
                "lexique": [
                    {"terme": "Risque spécifique (Non-systématique)", "definition": "Risque propre à UNE entreprise (grève, scandale, produit raté) → on peut l'ÉLIMINER gratuitement en diversifiant !"},
                    {"terme": "Risque systématique (de marché)", "definition": "Risque qui touche TOUT le marché (guerre, récession, taux) → impossible à éliminer, mesuré par le Bêta (β)."},
                    {"terme": "CAPM (MEDAF)", "definition": "Le modèle star qui calcule le rendement espéré d'une action uniquement à partir de son Bêta."},
                ],
                "lecon_slides": [
                    {
                        "badge": "Slide 1 • Le seul repas gratuit en finance",
                        "titre": "Diversifier élimine la moitié du risque gratuitement !",
                        "type": "intuition",
                        "explication": "Si tu mets 100 % sur une seule action, un simple scandale peut te ruiner. Si tu détiens 30+ actions variées (ou un ETF), les mauvaises surprises des unes sont compensées par les bonnes des autres.",
                        "etapes": [
                            "Risque spécifique → éliminé par la diversification ⇒ le marché ne te RÉCOMPENSE PAS pour le porter !",
                            "Risque systématique (Bêta) → non diversifiable ⇒ c'est le SEUL risque qui est rémunéré par un rendement espéré plus élevé.",
                        ],
                        "a_retenir": "Seul le risque systématique (Bêta) mérite une prime de rendement en bourse !",
                    },
                    {
                        "badge": "Slide 2 • La formule la plus célèbre de Wall Street",
                        "titre": "Le CAPM (Capital Asset Pricing Model) décodé",
                        "type": "formule",
                        "explication": "Combien devrais-tu exiger de rendement sur une action compte tenu de son risque de marché ? Voici le CAPM :",
                        "formule": {
                            "label": "Modèle CAPM (Security Market Line — SML)",
                            "latex": "E(R_i) = R_f + \\beta_i \\, \\left[E(R_m) - R_f\\right]",
                            "legende": [
                                {"symbole": "R_f", "sens": "Taux sans risque (ex: obligation d'État à 3 %)"},
                                {"symbole": "β_i", "sens": "Sensibilité de l'action au marché (marché = 1,0)"},
                                {"symbole": "E(R_m) - R_f", "sens": "Prime de risque du marché (surplus des actions par rapport au sans risque, souvent ~5–6 %)"},
                            ],
                        },
                        "mini_defi": {
                            "question": "Taux sans risque Rf = 3 %, rendement du marché E(Rm) = 9 %, Bêta de l'action = 1,5. Quel rendement exige le CAPM ?",
                            "options": [
                                "12 % (3 % + 1,5 × (9 % - 3 %))",
                                "16,5 % (3 % + 1,5 × 9 %)",
                            ],
                            "bonne_reponse": 0,
                            "feedback": "Bravo ! Piège évité : on multiplie β par la PRIME (9 % - 3 % = 6 %), jamais par 9 % ! 3 % + 1,5 × 6 % = 12 %.",
                        },
                    },
                ],
                "fiche_technique": {
                    "resume": "La diversification supprime le risque spécifique. Le CAPM fixe le rendement exigé d'un actif en fonction de son seul risque systématique (β). Les titres au-dessus de la SML sont sous-évalués (alpha > 0).",
                    "points_cles": [
                        "Risque total = Risque systématique (β) + Risque spécifique (diversifiable).",
                        "CML (Capital Market Line) utilise σ (risque total) pour les portefeuilles efficients ; SML (CAPM) utilise β pour tout titre individuel.",
                        "Action AU-DESSUS de la SML ⇒ rendement prévu > CAPM ⇒ SOUS-ÉVALUÉE (Acheter !).",
                    ],
                    "formules_latex": [
                        {"label": "CAPM", "latex": "E(R_i) = R_f + \\beta_i (E(R_m) - R_f)"},
                        {"label": "Alpha de Jensen", "latex": "\\alpha = R_p - \\left[R_f + \\beta_p (R_m - R_f)\\right]"},
                    ],
                    "piege_cfa": "Dans un énoncé CAPM, lis bien si on te donne le « rendement du marché » E(Rm) (il faut soustraire Rf !) ou directement la « prime de risque du marché » (déjà égale à E(Rm) - Rf !).",
                },
                "questions_qcm": [
                    {
                        "id": "s8-lm1-q1",
                        "difficulte": "easy",
                        "enonce": "Rf = 4 %, prime de risque du marché = 6 %, β = 1,2. Quel est le rendement exigé par le CAPM ?",
                        "choix": ["11,2 %", "6,4 %", "10,0 %"],
                        "reponse_index": 0,
                        "explication": "La prime de risque (6 %) est déjà E(Rm) - Rf : 4 % + 1,2 × 6 % = 11,2 %.",
                    },
                    {
                        "id": "s8-lm1-q2",
                        "difficulte": "medium",
                        "enonce": "Une action a un rendement prévu par ton analyse de 13 %, alors que le CAPM exige 10 %. Elle se situe :",
                        "choix": [
                            "Au-dessus de la SML → sous-évaluée (achat)",
                            "En dessous de la SML → surévaluée (vente)",
                            "Exactement sur la SML",
                        ],
                        "reponse_index": 0,
                        "explication": "Elle offre +3 % d'alpha au-dessus de la SML : elle est sous-évaluée par le marché.",
                    },
                    {
                        "id": "s8-lm1-q3",
                        "difficulte": "easy",
                        "enonce": "Quel type de risque peut être quasi totalement éliminé par la diversification ?",
                        "choix": [
                            "Le risque systématique",
                            "Le risque spécifique (non-systématique)",
                            "Le risque d'inflation mondial",
                        ],
                        "reponse_index": 1,
                        "explication": "Le risque propre à chaque entreprise s'annule lorsqu'on combine suffisamment d'actifs peu corrélés.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Le « seul repas gratuit » de toute la finance (prix Nobel d'économie) 🏆",
                    "script_reel_30s": "0-4s (Hook) : En finance, rien n'est gratuit… sauf une chose : la diversification. Voici pourquoi ça a valu un prix Nobel.\n4-14s (Explication) : Chaque action a 2 risques : le risque du marché global, et son risque propre (scandale, concurrent).\n14-24s (Magie) : Quand tu diversifies sur 30+ actions ou un ETF, tu supprimes le risque propre SANS réduire ton rendement moyen espéré.\n24-30s (CTA) : Ne mets jamais tout sur 1 ou 2 actions : diversifie d'abord. Enregistre ce Reel !",
                    "slides_carrousel": [
                        {"slide": 1, "titre": "Le seul repas gratuit en bourse 🏆", "texte": "La théorie moderne du portefeuille (CFA Level 1)."},
                        {"slide": 2, "titre": "2 types de risques", "texte": "Risque spécifique (éliminable) vs Risque de marché (Bêta)."},
                        {"slide": 3, "titre": "La formule CAPM", "texte": "Rendement exigé = Sans risque + Bêta × Prime de marché."},
                        {"slide": 4, "titre": "Action sous-évaluée ?", "texte": "Si son rendement attendu dépasse le CAPM → Alpha positif !"},
                    ],
                    "caption_hashtags": "#capm #portefeuille #diversification #cfa #bourse",
                },
            },
            {
                "id": "s8-lm2-behavioral-biases",
                "titre": "Finance Comportementale : Tes Biais Cognitifs & Émotionnels",
                "sous_titre": "PF Management II LM 3 • Pourquoi ton cerveau sabote ton portefeuille",
                "niveau": 2,
                "xp_reward": 50,
                "duree_estimee_min": 4,
                "source_files": ["S8/PF Management 2/3.pptx", "S8/PF Management 2/4.pptx"],
                "lexique": [
                    {"terme": "Biais cognitif", "definition": "Erreur de raisonnement / mémoire (ex: ancrage, confirmation) → on peut la CORRIGER par l'éducation et les données."},
                    {"terme": "Biais émotionnel", "definition": "Réflexe de peur ou d'ego (ex: aversion aux pertes, excès de confiance) → plus dur à corriger, il faut s'y ADAPTER."},
                ],
                "lecon_slides": [
                    {
                        "badge": "Slide 1 • L'intuition",
                        "titre": "Ton pire ennemi en bourse, c'est ton propre cerveau 🧠",
                        "type": "intuition",
                        "explication": "Même avec de super calculs, la plupart des investisseurs sous-performent à cause de 4 biais classiques du CFA :",
                        "etapes": [
                            "Aversion aux pertes (Loss Aversion — émotionnel) : perdre 1 000 $ fait 2× plus mal que gagner 1 000 $ ne fait plaisir → on vend trop vite les gagnants et on garde trop longtemps les perdants !",
                            "Excès de confiance (Overconfidence — émotionnel) : croire qu'on bat le marché → trop de trades, trop de frais, pas assez de diversification.",
                            "Biais de confirmation (cognitif) : ne lire que les vidéos/articles qui confirment qu'on a eu raison d'acheter son action.",
                            "Ancrage (Anchoring — cognitif) : rester bloqué sur son prix d'achat (« j'attends qu'elle remonte à 100 $ pour vendre »).",
                        ],
                        "a_retenir": "Règle CFA : Biais COGNITIF ⇒ on éduque/corrige. Biais ÉMOTIONNEL ⇒ on s'adapte (ex: règles automatiques).",
                    },
                    {
                        "badge": "Slide 2 • Mini-test d'examen",
                        "titre": "Reconnaître le bon biais du premier coup",
                        "type": "piege",
                        "explication": "Le CFA adore donner une petite histoire d'investisseur et demander le nom exact du biais :",
                        "mini_defi": {
                            "question": "Un investisseur garde depuis 3 ans une action en perte de -40 % uniquement parce qu'il refuse de « concrétiser sa perte », tout en vendant vite une action en gain de +15 %. Quel biais subit-il ?",
                            "options": [
                                "Aversion aux pertes (Loss Aversion / Disposition Effect)",
                                "Biais de disponibilité",
                            ],
                            "bonne_reponse": 0,
                            "feedback": "Pile dessus ! Vendre les gagnants trop tôt et garder les perdants trop longtemps est l'effet de disposition lié à l'aversion aux pertes.",
                        },
                    },
                ],
                "fiche_technique": {
                    "resume": "Les biais comportementaux se divisent en biais cognitifs (erreurs de calcul/traitement, corrigibles par l'information) et biais émotionnels (impulsions, auxquels on s'adapte).",
                    "points_cles": [
                        "Biais cognitifs : Conservatisme, Confirmation, Représentativité, Ancrage, Comptabilité mentale, Disponibilité.",
                        "Biais émotionnels : Aversion aux pertes, Excès de confiance, Statu quo, Effet de dotation (Endowment).",
                        "Biais cognitif → Modérer/Corriger. Biais émotionnel → S'adapter.",
                    ],
                    "formules_latex": [
                        {"label": "Asymétrie psychologique (Kahneman)", "latex": "|\\text{Douleur d'une perte}| \\approx 2 \\times |\\text{Plaisir d'un gain}|"}
                    ],
                    "piege_cfa": "La comptabilité mentale (Mental Accounting : traiter l'argent d'un bonus différemment de son salaire alors que 1 $ = 1 $) est un biais COGNITIF, pas émotionnel.",
                },
                "questions_qcm": [
                    {
                        "id": "s8-lm2-q1",
                        "difficulte": "easy",
                        "enonce": "Un investisseur refuse de vendre l'action héritée de son grand-père alors qu'elle ne correspond plus à son profil, uniquement par attachement. De quel biais s'agit-il ?",
                        "choix": ["Effet de dotation (Endowment bias)", "Biais de confirmation", "Biais d'ancrage"],
                        "reponse_index": 0,
                        "explication": "L'effet de dotation (émotionnel) consiste à accorder plus de valeur à un actif simplement parce qu'on le possède déjà.",
                    },
                    {
                        "id": "s8-lm2-q2",
                        "difficulte": "medium",
                        "enonce": "Quelle est la recommandation CFA face à un biais ÉMOTIONNEL chez un client fortuné ?",
                        "choix": [
                            "Adapter le portefeuille pour qu'il puisse tenir son plan dans la durée",
                            "Ignorer totalement ses inquiétudes",
                            "Doubler son levier",
                        ],
                        "reponse_index": 0,
                        "explication": "Les biais émotionnels sont difficiles à supprimer : il vaut mieux adapter l'allocation pour éviter qu'il panique.",
                    },
                    {
                        "id": "s8-lm2-q3",
                        "difficulte": "easy",
                        "enonce": "Ne chercher que des articles positifs sur une action qu'on vient d'acheter illustre :",
                        "choix": ["Le biais de confirmation", "L'aversion aux pertes", "Le biais du statu quo"],
                        "reponse_index": 0,
                        "explication": "Le biais de confirmation pousse à privilégier les preuves qui valident notre opinion initiale.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Pourquoi ton cerveau te fait vendre tes meilleures actions et garder tes pires 😵‍💫",
                    "script_reel_30s": "0-4s (Hook) : Tu vends vite quand c'est vert et tu bloques quand c'est rouge ? Ton cerveau te joue un tour documenté par un prix Nobel.\n4-14s (Explication) : C'est l'aversion aux pertes : perdre 100 $ fait 2 fois plus mal que gagner 100 $ ne fait plaisir.\n14-24s (Conséquence) : Du coup tu coupes tes fleurs et tu arroses tes mauvaises herbes.\n24-30s (CTA) : La solution ? Automatiser ton DCA et définir tes règles à froid. Enregistre ce Reel !",
                    "slides_carrousel": [
                        {"slide": 1, "titre": "4 biais qui ruinent tes gains 🧠", "texte": "La finance comportementale du CFA Level 1."},
                        {"slide": 2, "titre": "1. Aversion aux pertes", "texte": "Une perte fait 2× plus mal qu'un gain de même taille."},
                        {"slide": 3, "titre": "2. Biais de confirmation", "texte": "Tu ne lis que ce qui va dans ton sens."},
                        {"slide": 4, "titre": "3. Ancrage & Excès de confiance", "texte": "Oublie ton prix d'achat et automatise tes investissements."},
                    ],
                    "caption_hashtags": "#psychologie #bourse #biais #cfa #financecomportementale",
                },
            },
            {
                "id": "s8-lm3-derivatives-options",
                "titre": "Produits Dérivés : Forwards, Options & Parité Put-Call",
                "sous_titre": "Derivatives LM 1 à 10 • Call, Put, Arbitrage & Put-Call Parity",
                "niveau": 3,
                "xp_reward": 70,
                "duree_estimee_min": 5,
                "source_files": ["S8/Deriatives/1.pptx", "S8/Deriatives/2.pptx", "S8/Deriatives/8.pptx", "S8/Deriatives/9.pptx"],
                "lexique": [
                    {"terme": "Forward / Future", "definition": "Engagement FERME (obligation des deux côtés) d'acheter/vendre un actif à un prix fixé aujourd'hui pour une date future."},
                    {"terme": "Option CALL", "definition": "Le DROIT (pas l'obligation !) d'ACHETER un actif à un prix fixé d'avance (Strike X). Tu gagnes si le prix MONTE."},
                    {"terme": "Option PUT", "definition": "Le DROIT (pas l'obligation !) de VENDRE un actif à un prix fixé (Strike X). Fonctionne comme une assurance contre la BAISSE."},
                ],
                "lecon_slides": [
                    {
                        "badge": "Slide 1 • L'intuition",
                        "titre": "Forward vs Option : Obligation vs Assurance",
                        "type": "analogie",
                        "explication": "Un produit dérivé tire sa valeur d'un actif sous-jacent (action, pétrole, taux). Il existe 2 grandes familles :",
                        "etapes": [
                            "Engagement ferme (Forward, Future, Swap) : les DEUX parties sont obligées d'exécuter le contrat à l'échéance (gain/perte symétrique, gratuit à signer au départ).",
                            "Droit conditionnel (Option Call / Put) : l'acheteur paie une PRIME (comme une assurance) pour avoir le CHOIX d'exercer uniquement si ça l'arrange !",
                        ],
                        "a_retenir": "Acheteur d'option = risque limité à la prime payée. Vendeur d'option = encaisse la prime mais subit l'obligation !",
                    },
                    {
                        "badge": "Slide 2 • La formule la plus testée en Dérivés",
                        "titre": "La Parité Put-Call (Put-Call Parity) décodée",
                        "type": "formule",
                        "explication": "Sur des options européennes de même sous-jacent, même Strike X et même échéance T, deux portefeuilles donnent EXACTEMENT le même résultat final — ils doivent donc avoir exactement le même prix aujourd'hui :",
                        "formule": {
                            "label": "Parité Put-Call (Fiduciary Call = Protective Put)",
                            "latex": "c_0 + \\frac{X}{(1 + r)^T} = p_0 + S_0",
                            "legende": [
                                {"symbole": "c_0", "sens": "Prix du Call aujourd'hui"},
                                {"symbole": "X / (1+r)^T", "sens": "Valeur présente du prix d'exercice X (une obligation sans risque)"},
                                {"symbole": "p_0", "sens": "Prix du Put aujourd'hui"},
                                {"symbole": "S_0", "sens": "Prix actuel de l'action sous-jacente"},
                            ],
                        },
                        "mini_defi": {
                            "question": "Si une action vaut S0 = 100 $, le Put vaut p0 = 4 $, et la valeur présente du Strike vaut 98 $, combien doit valoir le Call c0 (sans arbitrage) ?",
                            "options": [
                                "6 $ (car 6 + 98 = 4 + 100 = 104 $)",
                                "2 $",
                            ],
                            "bonne_reponse": 0,
                            "feedback": "Impeccable ! c0 = p0 + S0 - PV(X) = 4 + 100 - 98 = 6 $. Un classique incontournable du CFA L1 !",
                        },
                    },
                ],
                "fiche_technique": {
                    "resume": "Les dérivés servent à couvrir un risque (hedging) ou spéculer. La Parité Put-Call relie le prix d'un Call, d'un Put, de l'action et d'une obligation sans risque via le principe de non-arbitrage.",
                    "points_cles": [
                        "Forward = de gré à gré (OTC, risque de contrepartie) ; Future = standardisé en bourse (chambre de compensation, appels de marge quotidiens).",
                        "Payoff à l'échéance : Call = max(0, ST - X) ; Put = max(0, X - ST).",
                        "Put-Call Parity (options européennes) : c + PV(X) = p + S.",
                        "La valeur d'un Forward à l'initiation (t=0) est toujours ZÉRO (c'est le prix F0 qui est fixé).",
                    ],
                    "formules_latex": [
                        {"label": "Parité Put-Call", "latex": "c_0 + \\frac{X}{(1+r)^T} = p_0 + S_0"},
                        {"label": "Payoff Call / Put à l'échéance", "latex": "c_T = \\max(0, S_T - X), \\quad p_T = \\max(0, X - S_T)"},
                    ],
                    "piege_cfa": "Ne confonds jamais le PRIX d'un Forward (fixé à t=0 pour toute la durée) et sa VALEUR (égale à 0 à l'initiation, puis évolue avec le marché).",
                },
                "questions_qcm": [
                    {
                        "id": "s8-lm3-q1",
                        "difficulte": "medium",
                        "enonce": "S0 = 50 $, PV(X) = 48 $, Call c0 = 5 $. Selon la Parité Put-Call (options européennes), quel doit être le prix du Put p0 ?",
                        "choix": ["3 $", "7 $", "2 $"],
                        "reponse_index": 0,
                        "explication": "p0 = c0 + PV(X) - S0 = 5 + 48 - 50 = 3 $.",
                    },
                    {
                        "id": "s8-lm3-q2",
                        "difficulte": "easy",
                        "enonce": "Quelle est la valeur d'un contrat Forward au moment exact de sa signature (t = 0) ?",
                        "choix": ["Égale au prix Spot S0", "Zéro (0 $)", "Égale au Strike X"],
                        "reponse_index": 1,
                        "explication": "Aucun argent ne change de main à la signature d'un Forward : sa valeur initiale est nulle.",
                    },
                    {
                        "id": "s8-lm3-q3",
                        "difficulte": "easy",
                        "enonce": "Tu achètes une option PUT avec Strike X = 100 $ en payant une prime de 5 $. À l'échéance, l'action vaut 85 $. Quel est ton profit net ?",
                        "choix": ["+15 $", "+10 $", "-5 $"],
                        "reponse_index": 1,
                        "explication": "Payoff = max(0, 100 - 85) = 15 $. Moins la prime de 5 $ payée au départ → profit net = +10 $.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Les Options (Call & Put) expliquées en 30 secondes comme une assurance auto 🚗",
                    "script_reel_30s": "0-4s (Hook) : Les options en bourse font peur, mais tu connais déjà le principe : c'est une assurance !\n4-14s (Put) : Un PUT, c'est une assurance anti-krach : tu paies une petite prime pour avoir le droit de vendre ton action à un prix garanti si elle s'effondre.\n14-24s (Call) : Un CALL, c'est un ticket de réservation : tu paies une prime pour avoir le droit d'acheter moins cher si l'action explose.\n24-30s (CTA) : L'acheteur limite sa perte à la prime, mais le vendeur prend le gros risque. Enregistre ce Reel !",
                    "slides_carrousel": [
                        {"slide": 1, "titre": "Call & Put expliqués simple 🚗", "texte": "Les options démystifiées en 4 slides (CFA Level 1)."},
                        {"slide": 2, "titre": "Option CALL = Pari haussier", "texte": "Droit d'ACHETER à un prix fixé (Strike)."},
                        {"slide": 3, "titre": "Option PUT = Assurance baisse", "texte": "Droit de VENDRE à un prix fixé (Strike)."},
                        {"slide": 4, "titre": "La formule secrète", "texte": "Put-Call Parity : Call + Cash(X) = Put + Action."},
                    ],
                    "caption_hashtags": "#options #call #put #derives #cfa #bourse",
                },
            },
            {
                "id": "s8-lm4-alternatives",
                "titre": "Investissements Alternatifs : Private Equity, Hedge Funds & Crypto",
                "sous_titre": "Alternative Investments LM 1 à 7 • Frais 2 & 20, High-Water Mark & Immobilier",
                "niveau": 4,
                "xp_reward": 55,
                "duree_estimee_min": 4,
                "source_files": ["S8/PF Management/1.pptx", "S8/PF Management/2.pptx", "S8/PF Management/3.pptx", "S8/PF Management/6.pptx", "S8/PF Management/7.pptx"],
                "lexique": [
                    {"terme": "GP / LP", "definition": "General Partner (le gérant qui pilote le fonds) vs Limited Partners (les investisseurs qui apportent le capital, responsabilité limitée)."},
                    {"terme": "Frais « 2 and 20 »", "definition": "Structure classique des Hedge Funds / Private Equity : 2 % de frais de gestion fixes + 20 % des profits réalisés."},
                    {"terme": "High-Water Mark", "definition": "Protection pour l'investisseur : le gérant ne touche ses 20 % de bonus que s'il dépasse son PLUS HAUT niveau historique précédent !"},
                ],
                "lecon_slides": [
                    {
                        "badge": "Slide 1 • Au-delà des actions/obligations",
                        "titre": "C'est quoi les Investissements Alternatifs ?",
                        "type": "intuition",
                        "explication": "Tout ce qui sort des actions et obligations cotées classiques : Private Equity (entreprises non cotées / Venture Capital), Immobilier (REITs), Matières premières, Hedge Funds et Actifs numériques (Crypto).",
                        "etapes": [
                            "Avantages : forte diversification (faible corrélation avec la bourse), protection potentielle contre l'inflation (immobilier, matières premières).",
                            "Inconvénients : faible liquidité (capital bloqué plusieurs années), frais élevés (« 2 & 20 »), valorisations moins transparentes.",
                        ],
                        "a_retenir": "La « Courbe en J » (J-Curve) en Private Equity : les rendements sont souvent négatifs au début (frais + investissements) avant de décoller lors des reventes !",
                    },
                    {
                        "badge": "Slide 2 • Le piège de calcul favori",
                        "titre": "Hurdle Rate & High-Water Mark (Hedge Funds)",
                        "type": "exemple",
                        "explication": "Pour éviter de payer 20 % de bonus sur de la performance médiocre ou sur un simple rattrapage après une perte, les investisseurs exigent deux garde-fous :",
                        "etapes": [
                            "Hurdle Rate (seuil de déclenchement, ex: 8 %) : le gérant ne prend ses 20 % que s'il dépasse 8 % de rendement.",
                            "High-Water Mark (HWM) : si ton fonds passe de 100 M$ à 80 M$ l'an 1, puis remonte à 95 M$ l'an 2, le gérant touche ZÉRO bonus l'an 2 car il n'a pas encore dépassé son record de 100 M$ !",
                        ],
                        "mini_defi": {
                            "question": "Un Hedge Fund démarre à 100 M$, chute à 85 M$ l'année 1, puis remonte à 98 M$ l'année 2. Avec un High-Water Mark, le gérant touche-t-il des frais de performance (20 %) l'année 2 ?",
                            "options": [
                                "Non (0 $), car 98 M$ reste sous le record précédent de 100 M$.",
                                "Oui, sur les +13 M$ de rebond.",
                            ],
                            "bonne_reponse": 0,
                            "feedback": "Exact ! Le High-Water Mark t'évite de payer deux fois des frais de performance pour la même hausse.",
                        },
                    },
                ],
                "fiche_technique": {
                    "resume": "Les actifs alternatifs (Private Equity, Immobilier, Hedge Funds, Matières premières, Digital Assets) offrent diversification mais moins de liquidité et des frais complexes (2 & 20, Hurdle Rate, High-Water Mark).",
                    "points_cles": [
                        "GP gère le fonds ; LP apporte le capital (responsabilité limitée à sa mise).",
                        "Frais 2 & 20 : 2 % gestion annuelle + 20 % surperformance (protégée par Hurdle Rate & High-Water Mark).",
                        "Private Equity : effet « Courbe en J » (pertes initiales dues aux frais avant les sorties profitables).",
                        "Clause Clawback : oblige le GP à rendre un trop-perçu de bonus si les derniers deals du fonds perdent de l'argent.",
                    ],
                    "formules_latex": [
                        {"label": "Frais totaux Hedge Fund (sans hurdle)", "latex": "\\text{Frais} = 2\\% \\cdot \\text{AUM} + 20\\% \\cdot \\max(0, \\text{Gain net})"}
                    ],
                    "piege_cfa": "En Private Equity, les frais de gestion (2 %) se calculent sur le capital ENGAGÉ (Committed Capital), pas seulement sur le capital déjà investi !",
                },
                "questions_qcm": [
                    {
                        "id": "s8-lm4-q1",
                        "difficulte": "easy",
                        "enonce": "À quoi sert un « High-Water Mark » dans un Hedge Fund ?",
                        "choix": [
                            "Empêcher le gérant de toucher un bonus tant qu'il n'a pas effacé les pertes précédentes",
                            "Garantir un rendement minimum de 10 %",
                            "Supprimer les frais de gestion fixes de 2 %",
                        ],
                        "reponse_index": 0,
                        "explication": "Le High-Water Mark garantit que l'investisseur ne paie pas de commission de performance sur un simple rebond après perte.",
                    },
                    {
                        "id": "s8-lm4-q2",
                        "difficulte": "medium",
                        "enonce": "En Private Equity, sur quelle base sont généralement calculés les frais de gestion annuels de 2 % ?",
                        "choix": [
                            "Sur le capital engagé (Committed Capital)",
                            "Uniquement sur les profits distribués",
                            "Sur la valeur liquidative quotidienne",
                        ],
                        "reponse_index": 0,
                        "explication": "Contrairement aux Hedge Funds (AUM), les fonds de Private Equity facturent leurs frais de gestion sur le capital engagé total.",
                    },
                    {
                        "id": "s8-lm4-q3",
                        "difficulte": "easy",
                        "enonce": "Que décrit la « Courbe en J » (J-Curve) typique d'un fonds de Private Equity ?",
                        "choix": [
                            "Des rendements négatifs les premières années suivis de forts gains lors des reventes",
                            "Une baisse continue jusqu'à zéro",
                            "Un rendement constant chaque trimestre",
                        ],
                        "reponse_index": 0,
                        "explication": "Au début, les frais et les investissements pèsent sur le TRI avant que les sorties (IPO/reventes) fassent décoller la courbe.",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Comment les gérants de Hedge Funds gagnent des millions grâce à la règle du « 2 et 20 » 💰",
                    "script_reel_30s": "0-4s (Hook) : Tu te demandes comment les patrons de Hedge Funds deviennent milliardaires ? C'est la formule du « 2 et 20 ».\n4-14s (Explication) : Ils prennent 2 % de frais fixes chaque année sur l'argent géré — quoi qu'il arrive — PLUS 20 % des profits générés.\n14-24s (Protection) : Heureusement, les pros ajoutent un High-Water Mark : si le fonds perd de l'argent, zéro bonus tant que le record précédent n'est pas battu.\n24-30s (CTA) : En finance, les frais composés mangent vite ton rendement. Regarde toujours la structure de frais ! Enregistre !",
                    "slides_carrousel": [
                        {"slide": 1, "titre": "La règle du « 2 et 20 » 💰", "texte": "Comment fonctionnent les frais des Hedge Funds et du Private Equity."},
                        {"slide": 2, "titre": "2 % fixes + 20 % des gains", "texte": "Frais élevés censés rémunérer un talent rare (Alpha)."},
                        {"slide": 3, "titre": "Le garde-fou : High-Water Mark", "texte": "Pas de bonus sur un simple rattrapage après une chute."},
                        {"slide": 4, "titre": "Pour ton portefeuille", "texte": "Compare toujours les frais : 0,05 % sur un ETF vs 2 % en gestion active !"},
                    ],
                    "caption_hashtags": "#hedgefund #privateequity #alternatifs #cfa #finance",
                },
            },
        ],
    },
    "S9": {
        "dossier_source": "S9",
        "concepts": [
            {
                "id": "s9-lm1-three-statements",
                "titre": "Les 3 États Financiers (Résultat, Bilan, Cash Flows)",
                "sous_titre": "FRA 1 • Lire une entreprise comme un livre ouvert",
                "niveau": 1,
                "xp_reward": 55,
                "duree_estimee_min": 4,
                "source_files": ["S9/CFA L1 1.1 v2.pptx", "S9/CFA L1 1.2 v2.pptx"],
                "lexique": [
                    {"terme": "Compte de résultat (Income Statement)", "definition": "Le FILM de l'année : Ventes - Coûts = Bénéfice net (comptabilité d'engagement)."},
                    {"terme": "Bilan (Balance Sheet)", "definition": "La PHOTO à un instant précis : ce que l'entreprise POSSÈDE (Actifs) = ce qu'elle DOIT (Passifs) + ce qui reste aux propriétaires (Capitaux propres)."},
                    {"terme": "Tableau des flux de trésorerie (Cash Flows)", "definition": "Le VRAI cash entré et sorti du compte bancaire (Opérationnel CFO, Investissement CFI, Financement CFF)."},
                ],
                "lecon_slides": [
                    {
                        "badge": "Slide 1 • L'intuition",
                        "titre": "Les 3 documents que tout investisseur doit savoir lire",
                        "type": "analogie",
                        "explication": "Pour évaluer la santé d'une entreprise cotée (Apple, LVMH, Shopify…), la comptabilité te donne exactement 3 radiographies complémentaires :",
                        "etapes": [
                            "1. Compte de résultat (Income Statement) = le FILM de la rentabilité sur l'année (Revenus → EBITDA → EBIT → Résultat Net).",
                            "2. Bilan (Balance Sheet) = la PHOTO du patrimoine au 31 décembre : Actifs = Passifs + Capitaux Propres.",
                            "3. Tableau de Cash Flows = le COMPTE BANCAIRE réel : distingue le cash qui vient du métier (CFO), des achats d'usines (CFI) et des emprunts/dividendes (CFF).",
                        ],
                        "a_retenir": "Le bénéfice net est une opinion comptable ; le Cash Flow Opérationnel (CFO) est la réalité !",
                    },
                    {
                        "badge": "Slide 2 • L'équation sacrée du Bilan",
                        "titre": "Actifs = Passifs + Capitaux Propres",
                        "type": "formule",
                        "explication": "Cette équation est TOUJOURS en équilibre au centime près :",
                        "formule": {
                            "label": "Équation fondamentale du Bilan",
                            "latex": "\\text{Actifs} = \\text{Passifs} + \\text{Capitaux Propres}",
                            "legende": [
                                {"symbole": "Actifs", "sens": "Ce que l'entreprise possède (cash, stocks, usines, brevets)"},
                                {"symbole": "Passifs", "sens": "Ce qu'elle doit aux tiers (dettes bancaires, factures fournisseurs)"},
                                {"symbole": "Capitaux Propres", "sens": "La part nette qui appartient aux actionnaires (Actifs - Passifs)"},
                            ],
                        },
                        "mini_defi": {
                            "question": "Si une entreprise achète une machine de 100 000 $ en empruntant 100 000 $ à la banque, que deviennent ses Capitaux Propres ?",
                            "options": [
                                "Ils ne changent pas (Actifs +100k et Passifs +100k s'équilibrent).",
                                "Ils augmentent de 100 000 $.",
                            ],
                            "bonne_reponse": 0,
                            "feedback": "Exact ! Actifs (+100k) = Passifs (+100k) + Capitaux Propres (0).",
                        },
                    },
                ],
                "fiche_technique": {
                    "resume": "Les 3 états financiers (Compte de résultat, Bilan, Cash Flows) sont liés entre eux. Le Free Cash Flow (FCF = CFO - CapEx) mesure le vrai cash disponible pour les investisseurs.",
                    "points_cles": [
                        "Actifs = Passifs + Capitaux Propres (le résultat net non distribué alimente les réserves au Bilan).",
                        "3 flux de trésorerie : CFO (exploitation), CFI (investissements/CapEx), CFF (dettes, actions, dividendes).",
                        "IFRS vs US GAAP : sous US GAAP, les intérêts payés sont TOUJOURS en CFO ; sous IFRS, ils peuvent être en CFO ou CFF !",
                    ],
                    "formules_latex": [
                        {"label": "Équation du Bilan", "latex": "\\text{Actifs} = \\text{Passifs} + \\text{Capitaux Propres}"},
                        {"label": "Free Cash Flow (FCF)", "latex": "\\text{FCF} = \\text{CFO} - \\text{CapEx}"},
                    ],
                    "piege_cfa": "Différence IFRS vs US GAAP ultra testée : sous US GAAP, dividendes reçus et intérêts payés/reçus vont en CFO, et dividendes payés en CFF. Sous IFRS, plus de flexibilité (CFO ou CFF/CFI) !",
                },
                "questions_qcm": [
                    {
                        "id": "s9-lm1-q1",
                        "difficulte": "easy",
                        "enonce": "Dans quel état financier trouve-t-on l'état du patrimoine (Actifs, Dettes, Capitaux propres) à une date précise ?",
                        "choix": ["Le Compte de résultat", "Le Bilan (Balance Sheet)", "Le Tableau des flux de trésorerie"],
                        "reponse_index": 1,
                        "explication": "Le Bilan est une photographie instantanée des actifs, passifs et capitaux propres à une date donnée.",
                    },
                    {
                        "id": "s9-lm1-q2",
                        "difficulte": "medium",
                        "enonce": "Sous les normes américaines (US GAAP), dans quelle catégorie du tableau de cash flows classe-t-on les INTÉRÊTS PAYÉS sur une dette ?",
                        "choix": ["CFO (Flux opérationnels)", "CFI (Flux d'investissement)", "CFF (Flux de financement)"],
                        "reponse_index": 0,
                        "explication": "Sous US GAAP, les intérêts payés sont obligatoirement classés en CFO (alors qu'en IFRS on peut choisir CFO ou CFF).",
                    },
                    {
                        "id": "s9-lm1-q3",
                        "difficulte": "easy",
                        "enonce": "Comment calcule-t-on simplement le Free Cash Flow (FCF) d'une entreprise ?",
                        "choix": [
                            "Résultat Net + Dettes",
                            "Cash Flow Opérationnel (CFO) - Dépenses d'investissement (CapEx)",
                            "Chiffre d'affaires - Impôts",
                        ],
                        "reponse_index": 1,
                        "explication": "Le FCF représente le cash généré par l'activité après avoir financé les investissements nécessaires (CapEx).",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "« Le bénéfice est une opinion, le cash est un fait » : lire une entreprise en 30 sec 📄",
                    "script_reel_30s": "0-4s (Hook) : Une boîte peut afficher un beau bénéfice sur le papier… et être au bord de la faillite. Voici comment ne jamais te faire avoir.\n4-14s (Les 3 états) : Le compte de résultat montre les ventes facturées, le bilan montre les dettes, mais le tableau de Cash Flows montre le VRAI argent encaissé.\n14-24s (Le test pro) : Regarde toujours le Free Cash Flow = Cash Opérationnel moins les investissements (CapEx). S'il est positif et croissant, la machine est saine !\n24-30s (CTA) : Ne regarde jamais que le bénéfice net. Enregistre ce Reel !",
                    "slides_carrousel": [
                        {"slide": 1, "titre": "Lire une entreprise en 3 étapes 📄", "texte": "Les 3 états financiers expliqués sans jargon comptable."},
                        {"slide": 2, "titre": "1. Compte de résultat", "texte": "Ventes - Coûts = Bénéfice net (le film de l'année)."},
                        {"slide": 3, "titre": "2. Bilan", "texte": "Actifs = Dettes + Capitaux Propres (la photo du patrimoine)."},
                        {"slide": 4, "titre": "3. Cash Flows (le juge de paix)", "texte": "Free Cash Flow = CFO - CapEx : le vrai argent qui rentre."},
                    ],
                    "caption_hashtags": "#comptabilite #bilan #cashflow #cfa #analysefinanciere #bourse",
                },
            },
            {
                "id": "s9-lm2-dupont-ratios",
                "titre": "Décomposition DuPont (ROE) & Ratios Clés",
                "sous_titre": "FRA 2 • Comprendre d'où vient VRAIMENT la rentabilité d'une boîte",
                "niveau": 2,
                "xp_reward": 65,
                "duree_estimee_min": 5,
                "source_files": ["S9/CFA L1 1.1 v2.pptx", "S9/CFA L1 1.2 v2.pptx"],
                "lexique": [
                    {"terme": "ROE (Return on Equity)", "definition": "Rendement des capitaux propres (Résultat Net / Capitaux Propres) : combien l'entreprise gagne pour chaque 100 $ investi par les actionnaires."},
                    {"terme": "Décomposition DuPont", "definition": "Éclate le ROE en 3 moteurs : Marge nette × Rotation des actifs × Effet de levier financier."},
                ],
                "lecon_slides": [
                    {
                        "badge": "Slide 1 • Le scanner à rentabilité",
                        "titre": "Pourquoi deux entreprises à 20 % de ROE ne se valent PAS",
                        "type": "formule",
                        "explication": "Une boîte peut afficher un ROE superbe de 20 % parce qu'elle a des marges de luxe (Hermès), OU simplement parce qu'elle est surendettée ! L'équation DuPont révèle la vérité instantanément :",
                        "formule": {
                            "label": "Décomposition DuPont en 3 facteurs",
                            "latex": "\\text{ROE} = \\underbrace{\\frac{\\text{Résultat Net}}{\\text{Ventes}}}_{\\text{Marge Nette}} \\times \\underbrace{\\frac{\\text{Ventes}}{\\text{Actifs}}}_{\\text{Rotation Actifs}} \\times \\underbrace{\\frac{\\text{Actifs}}{\\text{Capitaux Propres}}}_{\\text{Levier Financier}}",
                            "legende": [
                                {"symbole": "Marge Nette", "sens": "Rentabilité par dollar vendu (modèle Luxe / Logiciel)"},
                                {"symbole": "Rotation Actifs", "sens": "Efficacité à générer du volume de ventes (modèle Costco / Supermarché)"},
                                {"symbole": "Levier", "sens": "Amplification par la dette (attention si le ROE ne vient QUE de là !)"},
                            ],
                        },
                        "mini_defi": {
                            "question": "Marge nette = 10 %, Rotation des actifs = 1,2, Levier financier (Actifs/Equity) = 2,0. Quel est le ROE ?",
                            "options": ["24 % (10 % × 1,2 × 2,0)", "12 %"],
                            "bonne_reponse": 0,
                            "feedback": "Exact ! 0,10 × 1,2 × 2,0 = 0,24 = 24 %.",
                        },
                    },
                    {
                        "badge": "Slide 2 • Version avancée (5 facteurs)",
                        "titre": "Isoler les impôts et les intérêts (DuPont 5 facteurs)",
                        "type": "exemple",
                        "explication": "Au CFA Level 1, on va encore plus loin en découpant la marge nette en 3 morceaux pour voir si une hausse du ROE vient juste d'une baisse ponctuelle d'impôts :",
                        "etapes": [
                            "Charge fiscale (Tax Burden) = Résultat Net / EBT (plus c'est proche de 1, moins on paie d'impôts).",
                            "Charge d'intérêts (Interest Burden) = EBT / EBIT.",
                            "Marge opérationnelle (EBIT Margin) = EBIT / Ventes (la vraie performance du métier !).",
                            "× Rotation des actifs × Levier = ROE exact !",
                        ],
                        "a_retenir": "Un bon ROE porté par la marge EBIT et la rotation est de bien meilleure qualité qu'un ROE gonflé par la dette ou un crédit d'impôt unique.",
                    },
                ],
                "fiche_technique": {
                    "resume": "La décomposition DuPont explique les moteurs exacts du ROE : rentabilité (marge), efficacité opérationnelle (rotation des actifs) et levier financier (dette).",
                    "points_cles": [
                        "DuPont 3 facteurs : ROE = Marge Nette × Rotation Actifs × Levier.",
                        "DuPont 5 facteurs : ajoute Tax Burden (NI/EBT) et Interest Burden (EBT/EBIT).",
                        "ROA = Marge Nette × Rotation des actifs (indépendant du levier).",
                    ],
                    "formules_latex": [
                        {"label": "DuPont 3 facteurs", "latex": "\\text{ROE} = \\frac{\\text{NI}}{\\text{Ventes}} \\times \\frac{\\text{Ventes}}{\\text{Actifs}} \\times \\frac{\\text{Actifs}}{\\text{CP}}"}
                    ],
                    "piege_cfa": "Attention aux unités : dans DuPont, on utilise les actifs MOYENS et capitaux propres MOYENS (début + fin / 2) quand on combine un flux (Résultat Net) avec un stock (Bilan) !",
                },
                "questions_qcm": [
                    {
                        "id": "s9-lm2-q1",
                        "difficulte": "easy",
                        "enonce": "Une entreprise a une marge nette de 8 %, une rotation des actifs de 1,5 et un levier (Actifs/CP) de 2,5. Quel est son ROE ?",
                        "choix": ["12 %", "30 %", "20 %"],
                        "reponse_index": 1,
                        "explication": "ROE = 8 % × 1,5 × 2,5 = 30 %.",
                    },
                    {
                        "id": "s9-lm2-q2",
                        "difficulte": "medium",
                        "enonce": "Entre deux entreprises ayant toutes deux un ROE de 18 %, laquelle présente généralement un profil de risque financier plus faible ?",
                        "choix": [
                            "Celle dont le ROE provient d'une forte marge opérationnelle et d'un faible levier",
                            "Celle dont le ROE provient d'un levier financier de 6×",
                            "Elles ont exactement le même risque",
                        ],
                        "reponse_index": 0,
                        "explication": "Un ROE obtenu sans surendettement est beaucoup plus résilient en cas de retournement économique.",
                    },
                    {
                        "id": "s9-lm2-q3",
                        "difficulte": "medium",
                        "enonce": "Dans la décomposition DuPont en 5 facteurs, quel ratio mesure l'impact de la fiscalité (Tax Burden) ?",
                        "choix": ["Résultat Net / EBT", "EBIT / Ventes", "EBT / EBIT"],
                        "reponse_index": 0,
                        "explication": "Tax Burden = Net Income / EBT = (1 - taux effectif d'imposition).",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "La formule en 3 blocs pour démasquer une entreprise qui dope artificiellement sa rentabilité 🔎",
                    "script_reel_30s": "0-4s (Hook) : Une action affiche un ROE génial de 25 % : pépite ou bombe à retardement ? Fais le test DuPont.\n4-14s (Formule) : ROE = Marge nette × Rotation des actifs × Levier de dette.\n14-24s (Lecture) : Si le 25 % vient de fortes marges comme Hermès ou Microsoft, c'est de l'or. Si ça vient d'un levier de dette énorme, danger dès que les taux montent !\n24-30s (CTA) : Ne regarde jamais le ROE sans regarder la dette derrière. Enregistre ce post !",
                    "slides_carrousel": [
                        {"slide": 1, "titre": "Le scanner DuPont (ROE) 🔎", "texte": "Décoder d'où vient VRAIMENT la rentabilité d'une action."},
                        {"slide": 2, "titre": "Moteur 1 : La Marge", "texte": "Combien elle garde sur chaque 1 $ vendu (ex: Luxe, Tech)."},
                        {"slide": 3, "titre": "Moteur 2 : La Rotation", "texte": "À quelle vitesse elle fait tourner ses actifs (ex: Costco)."},
                        {"slide": 4, "titre": "Moteur 3 : Le Levier (Danger !)", "texte": "La dette peut gonfler artificiellement un ROE fragile."},
                    ],
                    "caption_hashtags": "#roe #dupont #analysefinanciere #cfa #bourse #actions",
                },
            },
            {
                "id": "s9-lm3-inventories-redflags",
                "titre": "Stocks (FIFO vs LIFO), Amortissements & Red Flags",
                "sous_titre": "FRA 3 • Comment les choix comptables modifient les bénéfices",
                "niveau": 3,
                "xp_reward": 60,
                "duree_estimee_min": 5,
                "source_files": ["S9/CFA L1 1.2 v2.pptx", "S9/CFA L1 1.3 v2.ppt"],
                "lexique": [
                    {"terme": "FIFO (First-In, First-Out)", "definition": "Les produits les plus ANCIENS sont comptés vendus en premier (autorisé en IFRS et US GAAP)."},
                    {"terme": "LIFO (Last-In, First-Out)", "definition": "Les produits les plus RÉCENTS sont comptés vendus en premier (autorisé en US GAAP, INTERDIT en IFRS !)."},
                    {"terme": "Capitaliser vs Passer en charge", "definition": "Passer en charge réduit le bénéfice tout de suite ; capitaliser étale la dépense sur plusieurs années (gonfle le bénéfice année 1)."},
                ],
                "lecon_slides": [
                    {
                        "badge": "Slide 1 • Le duel FIFO vs LIFO",
                        "titre": "En période d'inflation, FIFO et LIFO changent le bénéfice !",
                        "type": "exemple",
                        "explication": "Imagine que tu achètes un stock à 10 $ en janvier, puis un autre identique à 15 $ en juin (inflation), et tu en vends un seul à 20 $ :",
                        "etapes": [
                            "En FIFO (le vieux sort d'abord, coût = 10 $) : profit affiché = 10 $ (PLUS ÉLEVÉ !), impôts plus élevés, et le stock restant au bilan vaut 15 $ (plus proche de la réalité).",
                            "En LIFO (le récent sort d'abord, coût = 15 $) : profit affiché = 5 $ (plus bas), donc MOINS D'IMPÔTS à payer (meilleur cash flow !).",
                        ],
                        "mini_defi": {
                            "question": "En période de hausse des prix (inflation), quelle méthode donne le BÉNÉFICE NET le plus élevé ?",
                            "options": [
                                "FIFO (car les vieux coûts plus bas passent en charge)",
                                "LIFO",
                            ],
                            "bonne_reponse": 0,
                            "feedback": "Exact ! Retiens : en inflation, FIFO = Bénéfice ↑, Stocks au bilan ↑, Impôts ↑. LIFO = Coûts ↑, Impôts ↓, Cash ↑ (et LIFO est interdit en IFRS !).",
                        },
                    },
                    {
                        "badge": "Slide 2 • Repérer les Red Flags comptables",
                        "titre": "3 signaux d'alerte d'un bénéfice « maquillé »",
                        "type": "piege",
                        "explication": "Les meilleurs analystes cherchent toujours la qualité des bénéfices (Earnings Quality) :",
                        "etapes": [
                            "1. Bénéfice net qui monte alors que le Cash Flow Opérationnel (CFO) baisse → ventes peut-être trop agressives ou clients qui ne paient pas !",
                            "2. Capitaliser des dépenses courantes au lieu de les passer en charges (ex: scandale WorldCom) → gonfle artificiellement le bénéfice et le CFO.",
                            "3. Créances clients (DSO) qui grimpent beaucoup plus vite que les ventes → signe de « channel stuffing » (forcer les clients à commander en fin de trimestre).",
                        ],
                        "a_retenir": "Règle d'or anti-fraude : vérifie toujours que le Cash Flow Opérationnel (CFO) est au moins égal au Résultat Net sur plusieurs années.",
                    },
                ],
                "fiche_technique": {
                    "resume": "Les choix comptables (FIFO vs LIFO, capitalisation vs charge) influencent fortement les profits affichés sans changer la réalité économique. Toujours comparer le bénéfice au CFO.",
                    "points_cles": [
                        "LIFO est INTERDIT sous les normes IFRS (autorisé uniquement en US GAAP).",
                        "En inflation : FIFO donne COGS ↓, Bénéfice ↑, Impôts ↑, Stock Bilan ↑.",
                        "Capitaliser une dépense (vs expensing) : Bénéfice année 1 ↑, Actifs ↑, CFO ↑ (car la sortie passe en CFI !).",
                        "Red flag majeur : divergence durable entre Résultat Net croissant et CFO en baisse.",
                    ],
                    "formules_latex": [
                        {"label": "Ratio de qualité des bénéfices", "latex": "\\text{Qualité} = \\frac{\\text{CFO}}{\\text{Résultat Net}} \\ge 1"}
                    ],
                    "piege_cfa": "Passer de « charge immédiate » à « capitalisation » augmente le CFO parce que la dépense est déplacée du CFO vers le CFI (investissement) — même si le cash total ne change pas !",
                },
                "questions_qcm": [
                    {
                        "id": "s9-lm3-q1",
                        "difficulte": "easy",
                        "enonce": "Quelle méthode de valorisation des stocks est STRICTEMENT INTERDITE sous les normes IFRS ?",
                        "choix": ["FIFO", "Coût moyen pondéré", "LIFO"],
                        "reponse_index": 2,
                        "explication": "LIFO est autorisé aux États-Unis (US GAAP) mais interdit par les normes internationales IFRS.",
                    },
                    {
                        "id": "s9-lm3-q2",
                        "difficulte": "medium",
                        "enonce": "En période d'inflation (coûts croissants) et quantités stables, comparé au LIFO, le FIFO produit :",
                        "choix": [
                            "Un bénéfice net plus élevé et des stocks au bilan plus élevés",
                            "Un bénéfice net plus bas et moins d'impôts",
                            "Exactement les mêmes chiffres",
                        ],
                        "reponse_index": 0,
                        "explication": "En FIFO, les vieux stocks moins chers passent en coût des ventes → bénéfice plus haut et stocks récents plus chers au bilan.",
                    },
                    {
                        "id": "s9-lm3-q3",
                        "difficulte": "medium",
                        "enonce": "Quel est l'effet immédiat (année 1) de capitaliser une dépense au lieu de la passer en charge ?",
                        "choix": [
                            "Résultat net plus élevé et CFO plus élevé",
                            "Résultat net plus bas et CFO plus bas",
                            "Aucun effet sur les états financiers",
                        ],
                        "reponse_index": 0,
                        "explication": "La dépense est étalée en amortissement (résultat net ↑) et la sortie de cash est reclassée en CFI au lieu de CFO (donc CFO ↑).",
                    },
                ],
                "angle_instagram": {
                    "hook_2s": "Le Red Flag comptable n°1 qui permettait de repérer les grosses fraudes boursières 🚩",
                    "script_reel_30s": "0-4s (Hook) : Comment repérer une entreprise qui maquille ses bénéfices avant le krach ? Regarde un seul ratio.\n4-14s (Le test) : Divise le Cash Flow Opérationnel (CFO) par le Résultat Net. Sur plusieurs années, ce ratio doit rester proche ou au-dessus de 1.\n14-24s (Alerte) : Si les bénéfices montent chaque année mais que le cash qui rentre vraiment s'effondre, il y a un loup (ventes fictives ou frais cachés).\n24-30s (CTA) : Les pros du CFA vérifient toujours la qualité des résultats avant d'acheter. Enregistre !",
                    "slides_carrousel": [
                        {"slide": 1, "titre": "Repérer les Red Flags comptables 🚩", "texte": "3 signaux d'alerte tirés du programme CFA Level 1."},
                        {"slide": 2, "titre": "Red Flag #1 : Bénéfice ↑ mais Cash ↓", "texte": "Vérifie toujours que CFO / Résultat Net ≥ 1."},
                        {"slide": 3, "titre": "Red Flag #2 : Clients qui paient tard", "texte": "Créances clients qui explosent plus vite que les ventes."},
                        {"slide": 4, "titre": "Red Flag #3 : Frais « capitalisés »", "texte": "Étaler des dépenses courantes gonfle artificiellement le profit."},
                    ],
                    "caption_hashtags": "#redflag #comptabilite #fraude #cfa #bourse #analysefinanciere",
                },
            },
        ],
    },
}
