export interface FormulaItem {
  label: string;
  latex: string;
}

export interface FormulaLegendItem {
  symbole: string;
  sens: string;
}

export interface MiniChallenge {
  question: string;
  options: string[];
  bonne_reponse: number;
  feedback: string;
}

export interface LessonSlide {
  badge: string;
  titre: string;
  type: 'intuition' | 'analogie' | 'formule' | 'exemple' | 'piege' | 'recap';
  explication: string;
  analogie?: string;
  etapes?: string[];
  formule?: {
    label: string;
    latex: string;
    legende: FormulaLegendItem[];
  };
  mini_defi?: MiniChallenge;
  a_retenir?: string;
}

export interface GlossaryTerm {
  terme: string;
  definition: string;
}

export interface FicheTechnique {
  resume: string;
  points_cles: string[];
  formules_latex: FormulaItem[];
  piege_cfa: string;
}

export interface QuestionQCM {
  id: string;
  difficulte: 'easy' | 'medium' | 'hard' | string;
  enonce: string;
  choix: string[];
  reponse_index: number;
  explication: string;
}

export interface CarouselSlide {
  slide: number;
  titre: string;
  texte: string;
}

export interface AngleInstagram {
  hook_2s: string;
  script_reel_30s: string;
  slides_carrousel: CarouselSlide[];
  caption_hashtags: string;
}

export interface ConceptData {
  id: string;
  titre: string;
  sous_titre: string;
  niveau: number;
  xp_reward: number;
  duree_estimee_min: number;
  source_files: string[];
  lecon_slides?: LessonSlide[];
  lexique?: GlossaryTerm[];
  fiche_technique: FicheTechnique;
  questions_qcm: QuestionQCM[];
  angle_instagram: AngleInstagram;
}

export interface ModuleData {
  module_id: string;
  module: string;
  module_fr: string;
  dossier_source: string;
  ordre: number;
  icone: string;
  couleur: string;
  poids_cfa: string;
  concepts: ConceptData[];
}

export interface CatalogModuleEntry {
  module_id: string;
  module: string;
  module_fr: string;
  dossier_source: string;
  ordre: number;
  icone: string;
  couleur: string;
  poids_cfa: string;
  nb_fichiers_uniques: number;
  statut: 'ready' | 'coming_soon' | string;
  nb_concepts: number;
}

export interface CatalogData {
  titre: string;
  source_dir: string;
  modules: CatalogModuleEntry[];
}

export interface ConceptCompletion {
  completedAt: string;
  bestScore: number;
  totalQuestions: number;
  attempts: number;
}

export interface UserProgress {
  xp: number;
  streak: number;
  lastStudyDate: string | null;
  completedConcepts: Record<string, ConceptCompletion>;
}
