'use client';

import React, { useEffect, useState } from 'react';
import {
  AlertTriangle,
  ArrowLeft,
  ArrowRight,
  BookMarked,
  BookOpen,
  Calculator,
  CheckCircle2,
  Flame,
  GraduationCap,
  HelpCircle,
  Lightbulb,
  ListChecks,
  Sparkles,
  Trophy,
  X,
  XCircle,
  Zap,
} from 'lucide-react';
import type { ConceptData, LessonSlide } from '@/types/cfa';
import { MathFormula } from './MathFormula';

interface SessionViewProps {
  moduleName: string;
  concept: ConceptData;
  onExit: () => void;
  onComplete: (
    score: number,
    totalQuestions: number,
  ) => { earnedXp: number; newStreak: number };
  onOpenStudio: (conceptId: string) => void;
}

type SessionStage = 'lesson' | 'quiz' | 'victory';
type LessonMode = 'slides' | 'express';

const DIFFICULTY_STYLES: Record<string, string> = {
  easy: 'border-emerald-500/30 bg-emerald-500/10 text-emerald-400',
  medium: 'border-amber-500/30 bg-amber-500/10 text-amber-400',
  hard: 'border-red-500/30 bg-red-500/10 text-red-400',
};

const DIFFICULTY_LABELS: Record<string, string> = {
  easy: 'Facile',
  medium: 'Moyen',
  hard: 'Difficile (Exam)',
};

const SLIDE_TYPE_META: Record<
  LessonSlide['type'],
  { accent: string; icon: React.ReactNode }
> = {
  intuition: {
    accent: 'border-emerald-500/30 bg-emerald-500/10 text-emerald-400',
    icon: <Lightbulb className="h-3.5 w-3.5" />,
  },
  analogie: {
    accent: 'border-sky-500/30 bg-sky-500/10 text-sky-400',
    icon: <Sparkles className="h-3.5 w-3.5" />,
  },
  formule: {
    accent: 'border-violet-500/30 bg-violet-500/10 text-violet-400',
    icon: <Calculator className="h-3.5 w-3.5" />,
  },
  exemple: {
    accent: 'border-teal-500/30 bg-teal-500/10 text-teal-400',
    icon: <ListChecks className="h-3.5 w-3.5" />,
  },
  piege: {
    accent: 'border-amber-500/40 bg-amber-500/10 text-amber-400',
    icon: <AlertTriangle className="h-3.5 w-3.5" />,
  },
  recap: {
    accent: 'border-emerald-500/30 bg-emerald-500/10 text-emerald-400',
    icon: <GraduationCap className="h-3.5 w-3.5" />,
  },
};

export const SessionView: React.FC<SessionViewProps> = ({
  moduleName,
  concept,
  onExit,
  onComplete,
  onOpenStudio,
}) => {
  const slides = concept.lecon_slides ?? [];
  const glossary = concept.lexique ?? [];
  const hasSlides = slides.length > 0;

  const [stage, setStage] = useState<SessionStage>('lesson');
  const [lessonMode, setLessonMode] = useState<LessonMode>(
    hasSlides ? 'slides' : 'express',
  );
  const [slideIdx, setSlideIdx] = useState(0);
  const [showGlossary, setShowGlossary] = useState(false);
  const [miniAnswers, setMiniAnswers] = useState<Record<number, number>>({});

  // État Quiz
  const [questionIdx, setQuestionIdx] = useState(0);
  const [selectedChoice, setSelectedChoice] = useState<number | null>(null);
  const [isSubmitted, setIsSubmitted] = useState(false);
  const [score, setScore] = useState(0);
  const [resultStats, setResultStats] = useState<{
    earnedXp: number;
    newStreak: number;
  } | null>(null);

  const questions = concept.questions_qcm;
  const currentQuestion = questions[questionIdx];
  const currentSlide = slides[slideIdx];

  // Navigation clavier ← / → sur les slides du cours
  useEffect(() => {
    if (stage !== 'lesson' || lessonMode !== 'slides' || !hasSlides) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'ArrowRight' && slideIdx < slides.length - 1) {
        setSlideIdx((prev) => prev + 1);
      } else if (e.key === 'ArrowLeft' && slideIdx > 0) {
        setSlideIdx((prev) => prev - 1);
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [stage, lessonMode, hasSlides, slideIdx, slides.length]);

  // Calcul de la barre de progression globale (Slides + Quiz)
  const lessonStepCount = lessonMode === 'slides' && hasSlides ? slides.length : 1;
  const totalSteps = lessonStepCount + questions.length;
  const completedSteps =
    stage === 'lesson'
      ? lessonMode === 'slides' && hasSlides
        ? slideIdx + 1
        : 1
      : stage === 'quiz'
        ? lessonStepCount + questionIdx + (isSubmitted ? 1 : 0.35)
        : totalSteps;
  const progressPct = Math.min(
    100,
    Math.round((completedSteps / Math.max(1, totalSteps)) * 100),
  );

  const handleCheckAnswer = () => {
    if (selectedChoice === null || isSubmitted) return;
    setIsSubmitted(true);
    if (selectedChoice === currentQuestion.reponse_index) {
      setScore((prev) => prev + 1);
    }
  };

  const handleNextQuestion = () => {
    if (questionIdx + 1 < questions.length) {
      setQuestionIdx((prev) => prev + 1);
      setSelectedChoice(null);
      setIsSubmitted(false);
    } else {
      const stats = onComplete(score, questions.length);
      setResultStats(stats);
      setStage('victory');
    }
  };

  return (
    <div className="flex min-h-screen flex-col pb-28">
      {/* Barre supérieure de session */}
      <div className="sticky top-0 z-30 border-b border-finance-border bg-finance-bg/95 px-4 py-3 backdrop-blur">
        <div className="mx-auto flex max-w-2xl items-center gap-3">
          <button
            type="button"
            onClick={onExit}
            aria-label="Quitter la session"
            className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl border border-finance-border bg-finance-card text-finance-muted transition hover:text-finance-text"
          >
            <X className="h-5 w-5" />
          </button>

          <div className="h-3 flex-1 overflow-hidden rounded-full bg-finance-card">
            <div
              className="h-full rounded-full bg-finance-emerald transition-all duration-300"
              style={{ width: `${progressPct}%` }}
            />
          </div>

          {stage === 'lesson' && glossary.length > 0 ? (
            <button
              type="button"
              onClick={() => setShowGlossary((v) => !v)}
              className={`flex shrink-0 items-center gap-1.5 rounded-xl border px-2.5 py-1.5 text-xs font-bold transition ${
                showGlossary
                  ? 'border-finance-emerald bg-finance-emerald/15 text-finance-emerald'
                  : 'border-finance-border bg-finance-card text-finance-muted hover:text-finance-text'
              }`}
            >
              <BookMarked className="h-3.5 w-3.5" />
              <span>Lexique</span>
            </button>
          ) : (
            <span className="shrink-0 font-heading text-xs font-bold text-finance-muted">
              {stage === 'quiz'
                ? `Q${questionIdx + 1}/${questions.length}`
                : 'Terminé'}
            </span>
          )}
        </div>
      </div>

      {/* Contenu principal */}
      <div className="mx-auto w-full max-w-2xl flex-1 px-4 pt-5">
        {/* Panneau Lexique Débutant (accessible sur toutes les slides) */}
        {stage === 'lesson' && showGlossary && glossary.length > 0 ? (
          <div className="mb-5 rounded-2xl border border-finance-emerald/40 bg-finance-card p-4 shadow-xl">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-finance-emerald">
                <BookMarked className="h-4 w-4" />
                Lexique débutant — Zéro jargon
              </div>
              <button
                type="button"
                onClick={() => setShowGlossary(false)}
                className="text-xs font-semibold text-finance-muted hover:text-finance-text"
              >
                Fermer
              </button>
            </div>
            <div className="mt-3 divide-y divide-finance-border/70">
              {glossary.map((item, i) => (
                <div key={i} className="py-2.5 first:pt-0 last:pb-0">
                  <div className="font-heading text-xs font-bold text-finance-text">
                    {item.terme}
                  </div>
                  <p className="mt-0.5 text-xs leading-relaxed text-finance-muted">
                    {item.definition}
                  </p>
                </div>
              ))}
            </div>
          </div>
        ) : null}

        {/* PHASE 1 : COURS GUIDÉ (SLIDES) OU FICHE EXPRESS */}
        {stage === 'lesson' ? (
          <div className="space-y-5">
            {/* En-tête + Sélecteur Mode Slides / Fiche Express */}
            <div className="space-y-3">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div className="inline-flex items-center gap-1.5 rounded-full border border-finance-emerald/30 bg-finance-emerald/10 px-3 py-1 text-xs font-semibold text-finance-emerald">
                  <GraduationCap className="h-3.5 w-3.5" />
                  {moduleName} • Niveau {concept.niveau}
                </div>

                {hasSlides ? (
                  <div className="inline-flex rounded-xl border border-finance-border bg-finance-card p-0.5">
                    <button
                      type="button"
                      onClick={() => setLessonMode('slides')}
                      className={`rounded-lg px-3 py-1 text-xs font-bold transition ${
                        lessonMode === 'slides'
                          ? 'bg-finance-emerald text-finance-bg'
                          : 'text-finance-muted hover:text-finance-text'
                      }`}
                    >
                      Cours guidé ({slides.length})
                    </button>
                    <button
                      type="button"
                      onClick={() => setLessonMode('express')}
                      className={`rounded-lg px-3 py-1 text-xs font-bold transition ${
                        lessonMode === 'express'
                          ? 'bg-finance-emerald text-finance-bg'
                          : 'text-finance-muted hover:text-finance-text'
                      }`}
                    >
                      Fiche express
                    </button>
                  </div>
                ) : null}
              </div>

              <div>
                <h1 className="font-heading text-xl font-extrabold leading-tight text-finance-text sm:text-2xl">
                  {concept.titre}
                </h1>
                <p className="mt-1 text-xs text-finance-muted">
                  Sources HEC : {concept.source_files.join(' • ')}
                </p>
              </div>
            </div>

            {/* MODE A : SLIDES PAS À PAS (DÉBUTANT / ÉTUDE EN PROFONDEUR) */}
            {lessonMode === 'slides' && currentSlide ? (
              <div className="space-y-4">
                {/* Indicateur de slides cliquable */}
                <div className="flex items-center gap-1.5">
                  {slides.map((s, idx) => (
                    <button
                      key={idx}
                      type="button"
                      onClick={() => setSlideIdx(idx)}
                      title={s.titre}
                      className={`h-2 flex-1 rounded-full transition-all ${
                        idx === slideIdx
                          ? 'bg-finance-emerald'
                          : idx < slideIdx
                            ? 'bg-finance-emerald/45'
                            : 'bg-finance-border hover:bg-finance-muted/60'
                      }`}
                    />
                  ))}
                </div>

                {/* Carte Slide Principale */}
                <div className="rounded-3xl border border-finance-border bg-finance-card p-5 shadow-xl sm:p-6">
                  {/* Badge de la slide */}
                  <div className="flex items-center justify-between gap-2">
                    <span
                      className={`inline-flex items-center gap-1.5 rounded-full border px-3 py-1 text-xs font-bold ${
                        SLIDE_TYPE_META[currentSlide.type].accent
                      }`}
                    >
                      {SLIDE_TYPE_META[currentSlide.type].icon}
                      {currentSlide.badge}
                    </span>
                    <span className="font-heading text-xs font-bold text-finance-muted">
                      {slideIdx + 1} / {slides.length}
                    </span>
                  </div>

                  {/* Titre de la slide */}
                  <h2 className="mt-4 font-heading text-xl font-extrabold leading-snug text-finance-text">
                    {currentSlide.titre}
                  </h2>

                  {/* Explication pédagogique claire */}
                  <p className="mt-3 text-[15px] leading-relaxed text-finance-text/95">
                    {currentSlide.explication}
                  </p>

                  {/* Analogie concrète */}
                  {currentSlide.analogie ? (
                    <div className="mt-4 rounded-2xl border border-sky-500/30 bg-sky-500/10 p-4">
                      <div className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-sky-400">
                        <Lightbulb className="h-3.5 w-3.5" />
                        Image concrète
                      </div>
                      <p className="mt-1.5 text-sm leading-relaxed text-sky-100/95">
                        {currentSlide.analogie}
                      </p>
                    </div>
                  ) : null}

                  {/* Formule LaTeX + Décodeur de symboles */}
                  {currentSlide.formule ? (
                    <div className="mt-4 space-y-3">
                      <MathFormula
                        label={currentSlide.formule.label}
                        latex={currentSlide.formule.latex}
                      />
                      <div className="rounded-2xl border border-finance-border bg-finance-bg/70 p-4">
                        <div className="mb-2.5 text-[11px] font-bold uppercase tracking-wider text-finance-muted">
                          Chaque symbole décodé simplement
                        </div>
                        <div className="space-y-2">
                          {currentSlide.formule.legende.map((leg, i) => (
                            <div
                              key={i}
                              className="flex items-start gap-3 text-sm"
                            >
                              <span className="shrink-0 rounded-lg border border-finance-emerald/30 bg-finance-emerald/10 px-2 py-0.5 font-mono text-xs font-bold text-finance-emerald">
                                {leg.symbole}
                              </span>
                              <span className="leading-snug text-finance-text/90">
                                {leg.sens}
                              </span>
                            </div>
                          ))}
                        </div>
                      </div>
                    </div>
                  ) : null}

                  {/* Étapes pas-à-pas / Calcul guidé */}
                  {currentSlide.etapes && currentSlide.etapes.length > 0 ? (
                    <div className="mt-4 space-y-2.5">
                      {currentSlide.etapes.map((step, i) => (
                        <div
                          key={i}
                          className="flex items-start gap-3 rounded-2xl border border-finance-border/80 bg-finance-bg/80 p-3.5"
                        >
                          <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-finance-emerald/15 font-heading text-xs font-extrabold text-finance-emerald">
                            {i + 1}
                          </span>
                          <p className="text-sm leading-relaxed text-finance-text/95">
                            {step}
                          </p>
                        </div>
                      ))}
                    </div>
                  ) : null}

                  {/* Mini-défi interactif dans la slide */}
                  {currentSlide.mini_defi ? (
                    <div className="mt-5 rounded-2xl border border-violet-500/40 bg-violet-500/10 p-4">
                      <div className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-violet-300">
                        <HelpCircle className="h-4 w-4" />
                        Mini-défi : vérifie ton intuition
                      </div>
                      <p className="mt-2 text-sm font-semibold leading-snug text-finance-text">
                        {currentSlide.mini_defi.question}
                      </p>

                      <div className="mt-3 grid grid-cols-1 gap-2">
                        {currentSlide.mini_defi.options.map((opt, oIdx) => {
                          const picked = miniAnswers[slideIdx];
                          const hasPicked = picked !== undefined;
                          const isThisPicked = picked === oIdx;
                          const isGood =
                            oIdx === currentSlide.mini_defi!.bonne_reponse;

                          let btnStyle =
                            'border-finance-border bg-finance-bg text-finance-text hover:border-violet-400';
                          if (hasPicked && isGood) {
                            btnStyle =
                              'border-finance-emerald bg-finance-emerald/20 text-finance-text';
                          } else if (hasPicked && isThisPicked && !isGood) {
                            btnStyle =
                              'border-finance-red bg-finance-red/15 text-finance-text';
                          } else if (hasPicked) {
                            btnStyle =
                              'border-finance-border/60 bg-finance-bg/50 text-finance-muted opacity-70';
                          }

                          return (
                            <button
                              key={oIdx}
                              type="button"
                              onClick={() =>
                                setMiniAnswers((prev) => ({
                                  ...prev,
                                  [slideIdx]: oIdx,
                                }))
                              }
                              className={`flex items-center justify-between gap-2 rounded-xl border px-3.5 py-2.5 text-left text-sm font-medium transition ${btnStyle}`}
                            >
                              <span>{opt}</span>
                              {hasPicked && isGood ? (
                                <CheckCircle2 className="h-4 w-4 shrink-0 text-finance-emerald" />
                              ) : null}
                              {hasPicked && isThisPicked && !isGood ? (
                                <XCircle className="h-4 w-4 shrink-0 text-finance-red" />
                              ) : null}
                            </button>
                          );
                        })}
                      </div>

                      {miniAnswers[slideIdx] !== undefined ? (
                        <p className="mt-3 rounded-xl bg-finance-bg/80 p-3 text-xs leading-relaxed text-finance-text/95">
                          {currentSlide.mini_defi.feedback}
                        </p>
                      ) : null}
                    </div>
                  ) : null}

                  {/* Encart À retenir */}
                  {currentSlide.a_retenir ? (
                    <div className="mt-5 rounded-2xl border border-finance-emerald/40 bg-finance-emerald/10 px-4 py-3.5">
                      <div className="text-[11px] font-bold uppercase tracking-wider text-finance-emerald">
                        À retenir absolument
                      </div>
                      <p className="mt-1 text-sm font-semibold leading-snug text-finance-text">
                        {currentSlide.a_retenir}
                      </p>
                    </div>
                  ) : null}
                </div>

                {/* Boutons Précédent / Suivant / Lancer le Quiz */}
                <div className="flex items-center gap-3 pt-1">
                  <button
                    type="button"
                    disabled={slideIdx === 0}
                    onClick={() => setSlideIdx((prev) => Math.max(0, prev - 1))}
                    className="flex items-center justify-center gap-1.5 rounded-2xl border border-finance-border bg-finance-card px-4 py-4 font-heading text-sm font-bold text-finance-text transition hover:border-finance-muted disabled:cursor-not-allowed disabled:opacity-40"
                  >
                    <ArrowLeft className="h-4 w-4" />
                    <span>Précédent</span>
                  </button>

                  {slideIdx < slides.length - 1 ? (
                    <button
                      type="button"
                      onClick={() => setSlideIdx((prev) => prev + 1)}
                      className="flex flex-1 items-center justify-center gap-2 rounded-2xl bg-finance-emerald px-6 py-4 font-heading text-sm font-extrabold text-finance-bg shadow-[0_8px_24px_rgba(16,185,129,0.28)] transition hover:bg-emerald-400 active:scale-[0.98]"
                    >
                      <span>Slide suivante</span>
                      <ArrowRight className="h-4 w-4" />
                    </button>
                  ) : (
                    <button
                      type="button"
                      onClick={() => setStage('quiz')}
                      className="flex flex-1 items-center justify-center gap-2 rounded-2xl bg-finance-emerald px-6 py-4 font-heading text-sm font-extrabold text-finance-bg shadow-[0_8px_24px_rgba(16,185,129,0.35)] transition hover:bg-emerald-400 active:scale-[0.98]"
                    >
                      <span>Passer au Quiz ({questions.length} QCM)</span>
                      <ArrowRight className="h-5 w-5" />
                    </button>
                  )}
                </div>
              </div>
            ) : (
              /* MODE B : FICHE EXPRESS (RÉVISION RAPIDE) */
              <div className="space-y-4">
                <div className="rounded-2xl border border-finance-border bg-finance-card p-4">
                  <div className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-finance-emerald">
                    <BookOpen className="h-3.5 w-3.5" />
                    Résumé express
                  </div>
                  <p className="mt-2 text-sm leading-relaxed text-finance-text">
                    {concept.fiche_technique.resume}
                  </p>
                </div>

                <div className="rounded-2xl border border-finance-border bg-finance-card p-4">
                  <div className="text-xs font-bold uppercase tracking-wider text-finance-muted">
                    Points clés CFA Level 1
                  </div>
                  <ul className="mt-3 space-y-2.5">
                    {concept.fiche_technique.points_cles.map((pt, i) => (
                      <li
                        key={i}
                        className="flex items-start gap-2.5 text-sm text-finance-text"
                      >
                        <span className="mt-1.5 h-2 w-2 shrink-0 rounded-full bg-finance-emerald" />
                        <span className="leading-relaxed">{pt}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                {concept.fiche_technique.formules_latex.length > 0 ? (
                  <div className="space-y-2.5">
                    <div className="px-1 text-xs font-bold uppercase tracking-wider text-finance-muted">
                      Formules à maîtriser
                    </div>
                    <div className="grid grid-cols-1 gap-2.5">
                      {concept.fiche_technique.formules_latex.map((f, i) => (
                        <MathFormula key={i} label={f.label} latex={f.latex} />
                      ))}
                    </div>
                  </div>
                ) : null}

                <div className="rounded-2xl border border-amber-500/40 bg-amber-500/10 p-4">
                  <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-amber-400">
                    <AlertTriangle className="h-4 w-4" />
                    Piège classique d&apos;examen CFA
                  </div>
                  <p className="mt-1.5 text-sm leading-relaxed text-amber-100/90">
                    {concept.fiche_technique.piege_cfa}
                  </p>
                </div>

                <button
                  type="button"
                  onClick={() => setStage('quiz')}
                  className="flex w-full items-center justify-center gap-2 rounded-2xl bg-finance-emerald px-6 py-4 font-heading text-base font-extrabold text-finance-bg shadow-[0_10px_30px_rgba(16,185,129,0.3)] transition hover:bg-emerald-400 active:scale-[0.98]"
                >
                  <span>Passer au Quiz ({questions.length} questions)</span>
                  <ArrowRight className="h-5 w-5" />
                </button>
              </div>
            )}
          </div>
        ) : null}

        {/* PHASE 2 : QUIZ QCM INTERACTIF */}
        {stage === 'quiz' && currentQuestion ? (
          <div className="space-y-5">
            <div className="flex items-center justify-between">
              <button
                type="button"
                onClick={() => setStage('lesson')}
                className="inline-flex items-center gap-1 text-xs font-semibold text-finance-muted transition hover:text-finance-emerald"
              >
                <ArrowLeft className="h-3.5 w-3.5" />
                Revoir le cours
              </button>
              <span
                className={`rounded-full border px-2.5 py-0.5 text-xs font-semibold ${
                  DIFFICULTY_STYLES[currentQuestion.difficulte] ??
                  DIFFICULTY_STYLES.medium
                }`}
              >
                {DIFFICULTY_LABELS[currentQuestion.difficulte] ??
                  currentQuestion.difficulte}
              </span>
            </div>

            <div className="rounded-2xl border border-finance-border bg-finance-card p-5">
              <div className="mb-2 text-[11px] font-bold uppercase tracking-wider text-finance-muted">
                Question {questionIdx + 1} sur {questions.length}
              </div>
              <p className="font-heading text-lg font-bold leading-snug text-finance-text">
                {currentQuestion.enonce}
              </p>
            </div>

            <div className="space-y-3">
              {currentQuestion.choix.map((choice, idx) => {
                const letter = ['A', 'B', 'C'][idx] ?? String(idx + 1);
                const isSelected = selectedChoice === idx;
                const isCorrectChoice = idx === currentQuestion.reponse_index;

                let cardStyle =
                  'border-finance-border bg-finance-card text-finance-text hover:border-finance-muted';
                if (!isSubmitted && isSelected) {
                  cardStyle =
                    'border-finance-emerald bg-finance-emerald/15 text-finance-text ring-1 ring-finance-emerald';
                } else if (isSubmitted && isCorrectChoice) {
                  cardStyle =
                    'border-finance-emerald bg-finance-emerald/20 text-finance-text';
                } else if (isSubmitted && isSelected && !isCorrectChoice) {
                  cardStyle =
                    'border-finance-red bg-finance-red/15 text-finance-text';
                } else if (isSubmitted) {
                  cardStyle =
                    'border-finance-border/60 bg-finance-card/50 text-finance-muted opacity-70';
                }

                return (
                  <button
                    key={idx}
                    type="button"
                    disabled={isSubmitted}
                    onClick={() => setSelectedChoice(idx)}
                    className={`flex w-full items-center gap-3.5 rounded-2xl border p-4 text-left transition active:scale-[0.99] ${cardStyle}`}
                  >
                    <span
                      className={`flex h-8 w-8 shrink-0 items-center justify-center rounded-lg border font-heading text-sm font-extrabold ${
                        isSubmitted && isCorrectChoice
                          ? 'border-finance-emerald bg-finance-emerald text-finance-bg'
                          : isSubmitted && isSelected && !isCorrectChoice
                            ? 'border-finance-red bg-finance-red text-white'
                            : isSelected
                              ? 'border-finance-emerald bg-finance-emerald text-finance-bg'
                              : 'border-finance-border bg-finance-bg text-finance-muted'
                      }`}
                    >
                      {letter}
                    </span>
                    <span className="flex-1 text-sm font-medium leading-snug">
                      {choice}
                    </span>
                    {isSubmitted && isCorrectChoice ? (
                      <CheckCircle2 className="h-5 w-5 shrink-0 text-finance-emerald" />
                    ) : null}
                    {isSubmitted && isSelected && !isCorrectChoice ? (
                      <XCircle className="h-5 w-5 shrink-0 text-finance-red" />
                    ) : null}
                  </button>
                );
              })}
            </div>

            {isSubmitted ? (
              <div
                className={`rounded-2xl border p-4 ${
                  selectedChoice === currentQuestion.reponse_index
                    ? 'border-finance-emerald/50 bg-finance-emerald/10'
                    : 'border-finance-red/50 bg-finance-red/10'
                }`}
              >
                <div
                  className={`flex items-center gap-2 font-heading text-sm font-extrabold ${
                    selectedChoice === currentQuestion.reponse_index
                      ? 'text-finance-emerald'
                      : 'text-finance-red'
                  }`}
                >
                  {selectedChoice === currentQuestion.reponse_index ? (
                    <>
                      <CheckCircle2 className="h-4 w-4" />
                      Bonne réponse !
                    </>
                  ) : (
                    <>
                      <XCircle className="h-4 w-4" />
                      Pas tout à fait — voici l&apos;astuce :
                    </>
                  )}
                </div>
                <p className="mt-1.5 text-sm leading-relaxed text-finance-text/95">
                  {currentQuestion.explication}
                </p>
              </div>
            ) : null}

            <div className="pt-2">
              {!isSubmitted ? (
                <button
                  type="button"
                  disabled={selectedChoice === null}
                  onClick={handleCheckAnswer}
                  className="w-full rounded-2xl bg-finance-emerald px-6 py-4 font-heading text-base font-extrabold text-finance-bg transition hover:bg-emerald-400 disabled:cursor-not-allowed disabled:bg-finance-border disabled:text-finance-muted"
                >
                  Vérifier ma réponse
                </button>
              ) : (
                <button
                  type="button"
                  onClick={handleNextQuestion}
                  className="flex w-full items-center justify-center gap-2 rounded-2xl bg-finance-emerald px-6 py-4 font-heading text-base font-extrabold text-finance-bg transition hover:bg-emerald-400"
                >
                  <span>
                    {questionIdx + 1 < questions.length
                      ? 'Question suivante'
                      : 'Voir mes résultats'}
                  </span>
                  <ArrowRight className="h-5 w-5" />
                </button>
              )}
            </div>
          </div>
        ) : null}

        {/* PHASE 3 : VICTOIRE */}
        {stage === 'victory' ? (
          <div className="flex flex-col items-center py-8 text-center">
            <div className="flex h-20 w-20 items-center justify-center rounded-full border-2 border-finance-emerald bg-finance-emerald/15 shadow-[0_0_40px_rgba(16,185,129,0.3)]">
              <Trophy className="h-10 w-10 text-finance-emerald" />
            </div>

            <h2 className="mt-5 font-heading text-2xl font-extrabold text-finance-text">
              Session terminée !
            </h2>
            <p className="mt-1 text-sm text-finance-muted">{concept.titre}</p>

            <div className="mt-6 grid w-full grid-cols-3 gap-3">
              <div className="rounded-2xl border border-finance-border bg-finance-card p-4">
                <div className="text-xs text-finance-muted">Score</div>
                <div className="mt-1 font-heading text-2xl font-extrabold text-finance-text">
                  {score}/{questions.length}
                </div>
              </div>
              <div className="rounded-2xl border border-finance-emerald/40 bg-finance-emerald/10 p-4">
                <div className="flex items-center justify-center gap-1 text-xs text-finance-emerald">
                  <Zap className="h-3.5 w-3.5" />
                  XP gagnés
                </div>
                <div className="mt-1 font-heading text-2xl font-extrabold text-finance-emerald">
                  +{resultStats?.earnedXp ?? concept.xp_reward}
                </div>
              </div>
              <div className="rounded-2xl border border-amber-500/30 bg-amber-500/10 p-4">
                <div className="flex items-center justify-center gap-1 text-xs text-amber-400">
                  <Flame className="h-3.5 w-3.5" />
                  Streak
                </div>
                <div className="mt-1 font-heading text-2xl font-extrabold text-amber-400">
                  {resultStats?.newStreak ?? 1}j
                </div>
              </div>
            </div>

            <div className="mt-8 flex w-full flex-col gap-3">
              <button
                type="button"
                onClick={() => onOpenStudio(concept.id)}
                className="flex w-full items-center justify-center gap-2 rounded-2xl border border-finance-emerald/50 bg-finance-emerald/15 px-6 py-4 font-heading text-sm font-extrabold text-finance-emerald transition hover:bg-finance-emerald/25"
              >
                <Sparkles className="h-4 w-4" />
                <span>Transformer cette fiche en Reel / Carrousel Insta</span>
              </button>

              <button
                type="button"
                onClick={onExit}
                className="w-full rounded-2xl bg-finance-emerald px-6 py-4 font-heading text-base font-extrabold text-finance-bg transition hover:bg-emerald-400"
              >
                Retour au parcours
              </button>
            </div>
          </div>
        ) : null}
      </div>
    </div>
  );
};
