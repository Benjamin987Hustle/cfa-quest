'use client';

import React from 'react';
import {
  BookOpen,
  Building2,
  Calculator,
  Check,
  ChevronRight,
  FileSpreadsheet,
  Flame,
  Globe,
  Landmark,
  PieChart,
  Play,
  RotateCcw,
  ShieldCheck,
  Sparkles,
  TrendingUp,
  Trophy,
  Zap,
} from 'lucide-react';
import type { ConceptData, ModuleData, UserProgress } from '@/types/cfa';

interface DuolingoPathProps {
  modules: ModuleData[];
  activeModule: ModuleData;
  progress: UserProgress;
  onSelectModule: (moduleId: string) => void;
  onStartSession: (module: ModuleData, concept: ConceptData) => void;
  onOpenStudioForConcept: (moduleId: string, conceptId: string) => void;
  onResetProgress: () => void;
}

const renderModuleIcon = (iconName: string, className = 'h-4 w-4') => {
  switch (iconName) {
    case 'shield':
      return <ShieldCheck className={className} />;
    case 'calculator':
      return <Calculator className={className} />;
    case 'globe':
      return <Globe className={className} />;
    case 'building':
      return <Building2 className={className} />;
    case 'trending-up':
      return <TrendingUp className={className} />;
    case 'landmark':
      return <Landmark className={className} />;
    case 'pie-chart':
      return <PieChart className={className} />;
    case 'file-spreadsheet':
      return <FileSpreadsheet className={className} />;
    default:
      return <BookOpen className={className} />;
  }
};

export const DuolingoPath: React.FC<DuolingoPathProps> = ({
  modules,
  activeModule,
  progress,
  onSelectModule,
  onStartSession,
  onOpenStudioForConcept,
  onResetProgress,
}) => {
  const allConcepts = modules.flatMap((m) => m.concepts);
  const totalGlobal = allConcepts.length;
  const completedGlobal = allConcepts.filter((c) =>
    Boolean(progress.completedConcepts[c.id]),
  ).length;
  const globalPct =
    totalGlobal > 0 ? Math.round((completedGlobal / totalGlobal) * 100) : 0;

  const moduleCompletedCount = activeModule.concepts.filter((c) =>
    Boolean(progress.completedConcepts[c.id]),
  ).length;
  const moduleTotalSlides = activeModule.concepts.reduce(
    (sum, c) => sum + (c.lecon_slides?.length ?? 0),
    0,
  );
  const moduleTotalQcm = activeModule.concepts.reduce(
    (sum, c) => sum + c.questions_qcm.length,
    0,
  );

  const nextConceptId =
    activeModule.concepts.find((c) => !progress.completedConcepts[c.id])?.id ??
    activeModule.concepts[0]?.id;

  const userLevel = Math.floor(progress.xp / 150) + 1;

  const zigzagOffsets = [
    'translate-x-0',
    'translate-x-6 sm:translate-x-10',
    'translate-x-8 sm:translate-x-12',
    'translate-x-2',
    '-translate-x-6 sm:-translate-x-10',
    '-translate-x-8 sm:-translate-x-12',
    '-translate-x-2',
  ];

  return (
    <div className="space-y-5 pb-28">
      {/* Header Gamifié : Streak, XP, Progression Globale CFA L1 */}
      <div className="rounded-2xl border border-finance-border bg-finance-card p-4 shadow-lg">
        <div className="flex items-center justify-between gap-2">
          <div>
            <div className="inline-flex items-center gap-1.5 rounded-full border border-finance-emerald/30 bg-finance-emerald/10 px-2.5 py-0.5 text-[11px] font-semibold uppercase tracking-wider text-finance-emerald">
              <Sparkles className="h-3 w-3" />
              8/8 Modules Débloqués • HEC Montréal
            </div>
            <h1 className="mt-1.5 font-heading text-xl font-extrabold tracking-tight text-finance-text">
              CFA Quest — Level 1
            </h1>
          </div>

          <div className="flex items-center gap-2">
            <div className="flex items-center gap-1.5 rounded-xl border border-finance-border bg-finance-bg px-3 py-1.5">
              <Flame
                className={`h-4 w-4 ${
                  progress.streak > 0
                    ? 'fill-amber-400 text-amber-400'
                    : 'text-finance-muted'
                }`}
              />
              <span className="font-heading text-sm font-bold">
                {progress.streak}j
              </span>
            </div>

            <div className="flex items-center gap-1.5 rounded-xl border border-finance-emerald/30 bg-finance-emerald/10 px-3 py-1.5">
              <Zap className="h-4 w-4 fill-finance-emerald text-finance-emerald" />
              <span className="font-heading text-sm font-bold text-finance-emerald">
                {progress.xp} XP
              </span>
            </div>
          </div>
        </div>

        {/* Barre de progression globale */}
        <div className="mt-4">
          <div className="mb-1.5 flex items-center justify-between text-xs">
            <span className="font-medium text-finance-muted">
              Niveau {userLevel} • Progression totale ({completedGlobal}/
              {totalGlobal} chapitres)
            </span>
            <span className="font-heading font-bold text-finance-emerald">
              {globalPct} %
            </span>
          </div>
          <div className="h-2.5 w-full overflow-hidden rounded-full bg-finance-bg">
            <div
              className="h-full rounded-full bg-gradient-to-r from-emerald-500 to-teal-400 transition-all duration-500"
              style={{
                width: `${Math.max(globalPct, completedGlobal > 0 ? 6 : 2)}%`,
              }}
            />
          </div>
        </div>
      </div>

      {/* Sélecteur rapide des 8 modules CFA */}
      <div className="-mx-1 flex gap-2 overflow-x-auto px-1 pb-1">
        {modules.map((mod) => {
          const isSelected = mod.module_id === activeModule.module_id;
          const doneCount = mod.concepts.filter((c) =>
            Boolean(progress.completedConcepts[c.id]),
          ).length;
          const allDone = doneCount === mod.concepts.length;

          return (
            <button
              key={mod.module_id}
              type="button"
              onClick={() => onSelectModule(mod.module_id)}
              className={`flex shrink-0 items-center gap-2 rounded-xl border px-3 py-2 text-left transition ${
                isSelected
                  ? 'border-finance-emerald bg-finance-emerald/15 text-finance-text shadow-[0_0_16px_rgba(16,185,129,0.18)]'
                  : 'border-finance-border bg-finance-card text-finance-muted hover:border-finance-muted hover:text-finance-text'
              }`}
            >
              <span
                className="flex h-7 w-7 shrink-0 items-center justify-center rounded-lg"
                style={{
                  backgroundColor: `${mod.couleur}22`,
                  color: mod.couleur,
                }}
              >
                {renderModuleIcon(mod.icone, 'h-4 w-4')}
              </span>
              <div>
                <div className="flex items-center gap-1.5 text-[10px] font-bold uppercase tracking-wider">
                  <span style={{ color: isSelected ? mod.couleur : undefined }}>
                    {mod.dossier_source}
                  </span>
                  <span className="text-finance-muted">
                    {doneCount}/{mod.concepts.length}
                  </span>
                  {allDone ? (
                    <Check className="h-3 w-3 text-finance-emerald" />
                  ) : null}
                </div>
                <div className="max-w-[130px] truncate font-heading text-xs font-bold">
                  {mod.module_fr}
                </div>
              </div>
            </button>
          );
        })}
      </div>

      {/* Bannière du Module Actif */}
      <div
        className="relative overflow-hidden rounded-2xl border bg-finance-card p-5"
        style={{
          borderColor: `${activeModule.couleur}66`,
          background: `linear-gradient(135deg, ${activeModule.couleur}20 0%, #161B22 65%)`,
        }}
      >
        <div className="flex items-start justify-between gap-3">
          <div>
            <div
              className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider"
              style={{ color: activeModule.couleur }}
            >
              {renderModuleIcon(activeModule.icone, 'h-4 w-4')}
              <span>
                Dossier {activeModule.dossier_source} • Poids CFA{' '}
                {activeModule.poids_cfa}
              </span>
            </div>
            <h2 className="mt-1 font-heading text-lg font-extrabold text-finance-text">
              {activeModule.module}
            </h2>
            <p className="mt-0.5 text-xs text-finance-muted sm:text-sm">
              {activeModule.module_fr} • {activeModule.concepts.length}{' '}
              chapitres • {moduleTotalSlides} slides guidées • {moduleTotalQcm}{' '}
              QCM
            </p>
            <div className="mt-2 inline-flex items-center gap-1.5 rounded-full border border-finance-border bg-finance-bg/70 px-2.5 py-0.5 text-[11px] font-semibold text-finance-text">
              <span>
                Avancement module : {moduleCompletedCount}/
                {activeModule.concepts.length}
              </span>
            </div>
          </div>

          {completedGlobal > 0 ? (
            <button
              type="button"
              onClick={onResetProgress}
              title="Réinitialiser la progression locale"
              className="rounded-lg border border-finance-border bg-finance-bg/60 p-2 text-finance-muted transition hover:border-finance-red/50 hover:text-finance-red"
            >
              <RotateCcw className="h-4 w-4" />
            </button>
          ) : null}
        </div>
      </div>

      {/* Parcours vertical en zigzag du module sélectionné */}
      <div className="relative flex flex-col items-center gap-4 py-2">
        <div className="pointer-events-none absolute bottom-10 top-10 w-1 rounded-full bg-finance-border/60" />

        {activeModule.concepts.map((concept, idx) => {
          const completion = progress.completedConcepts[concept.id];
          const isCompleted = Boolean(completion);
          const isCurrent = concept.id === nextConceptId;
          const offsetClass = zigzagOffsets[idx % zigzagOffsets.length];

          return (
            <div
              key={concept.id}
              className={`relative z-10 flex w-full max-w-md flex-col items-center ${offsetClass}`}
            >
              <div className="flex w-full items-center gap-3.5 rounded-2xl border border-finance-border bg-finance-card p-3.5 shadow-md transition hover:border-finance-emerald/60">
                <button
                  type="button"
                  onClick={() => onStartSession(activeModule, concept)}
                  className={`relative flex h-14 w-14 shrink-0 items-center justify-center rounded-full border-2 font-heading text-lg font-extrabold transition active:scale-95 ${
                    isCompleted
                      ? 'border-finance-emerald bg-finance-emerald text-finance-bg shadow-[0_0_20px_rgba(16,185,129,0.35)]'
                      : isCurrent
                        ? 'border-finance-emerald bg-finance-emerald/20 text-finance-emerald shadow-[0_0_24px_rgba(16,185,129,0.28)]'
                        : 'border-finance-border bg-finance-elevated text-finance-text hover:border-finance-emerald/60'
                  }`}
                >
                  {isCurrent && !isCompleted ? (
                    <span className="absolute -inset-1.5 animate-ping rounded-full border border-finance-emerald/40" />
                  ) : null}
                  {isCompleted ? (
                    <Check className="h-7 w-7 stroke-[3]" />
                  ) : isCurrent ? (
                    <Play className="ml-0.5 h-6 w-6 fill-current" />
                  ) : (
                    <span>{concept.niveau}</span>
                  )}
                </button>

                <button
                  type="button"
                  onClick={() => onStartSession(activeModule, concept)}
                  className="min-w-0 flex-1 text-left"
                >
                  <div className="flex items-center gap-2">
                    <span className="text-[11px] font-bold uppercase tracking-wider text-finance-emerald">
                      Niveau {concept.niveau}
                    </span>
                    <span className="text-[11px] text-finance-muted">
                      • +{concept.xp_reward} XP
                    </span>
                    {completion ? (
                      <span className="inline-flex items-center gap-0.5 rounded-full bg-finance-emerald/15 px-2 py-0.5 text-[10px] font-bold text-finance-emerald">
                        <Trophy className="h-2.5 w-2.5" />
                        {completion.bestScore}/{completion.totalQuestions}
                      </span>
                    ) : null}
                  </div>
                  <div className="mt-0.5 truncate font-heading text-sm font-bold text-finance-text">
                    {concept.titre}
                  </div>
                  <div className="truncate text-xs text-finance-muted">
                    {concept.lecon_slides?.length
                      ? `${concept.lecon_slides.length} slides guidées • ${concept.questions_qcm.length} QCM`
                      : concept.sous_titre}
                  </div>
                </button>

                <button
                  type="button"
                  onClick={() =>
                    onOpenStudioForConcept(activeModule.module_id, concept.id)
                  }
                  title="Voir le script Reel & Carrousel"
                  className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border border-finance-border bg-finance-bg text-finance-muted transition hover:border-finance-emerald/60 hover:text-finance-emerald"
                >
                  <ChevronRight className="h-4 w-4" />
                </button>
              </div>
            </div>
          );
        })}
      </div>

      {/* Vue d'ensemble cliquable des 8 modules CFA Level 1 */}
      <div className="space-y-3 pt-2">
        <div className="flex items-center justify-between px-1">
          <h3 className="font-heading text-sm font-bold uppercase tracking-wider text-finance-muted">
            Tous les modules CFA Level 1
          </h3>
          <span className="text-xs font-semibold text-finance-emerald">
            8/8 actifs
          </span>
        </div>

        <div className="grid grid-cols-1 gap-2.5 sm:grid-cols-2">
          {modules.map((mod) => {
            const isSelected = mod.module_id === activeModule.module_id;
            const doneCount = mod.concepts.filter((c) =>
              Boolean(progress.completedConcepts[c.id]),
            ).length;
            const modPct = Math.round(
              (doneCount / Math.max(1, mod.concepts.length)) * 100,
            );

            return (
              <button
                key={mod.module_id}
                type="button"
                onClick={() => {
                  onSelectModule(mod.module_id);
                  window.scrollTo({ top: 0, behavior: 'smooth' });
                }}
                className={`flex items-center justify-between rounded-xl border px-4 py-3 text-left transition ${
                  isSelected
                    ? 'border-finance-emerald bg-finance-emerald/10'
                    : 'border-finance-border bg-finance-card hover:border-finance-muted'
                }`}
              >
                <div className="min-w-0 flex-1">
                  <div className="flex items-center gap-2 text-[11px] font-semibold text-finance-muted">
                    <span style={{ color: mod.couleur }}>
                      {renderModuleIcon(mod.icone, 'h-3.5 w-3.5')}
                    </span>
                    <span>{mod.dossier_source}</span>
                    <span>•</span>
                    <span>{mod.concepts.length} chapitres</span>
                    <span>•</span>
                    <span>CFA {mod.poids_cfa}</span>
                  </div>
                  <div className="mt-0.5 truncate font-heading text-sm font-bold text-finance-text">
                    {mod.module}
                  </div>
                  <div className="mt-2 h-1.5 w-full overflow-hidden rounded-full bg-finance-bg">
                    <div
                      className="h-full rounded-full transition-all"
                      style={{
                        width: `${Math.max(modPct, doneCount > 0 ? 12 : 0)}%`,
                        backgroundColor: mod.couleur,
                      }}
                    />
                  </div>
                </div>
                <ChevronRight className="ml-3 h-4 w-4 shrink-0 text-finance-muted" />
              </button>
            );
          })}
        </div>
      </div>
    </div>
  );
};
