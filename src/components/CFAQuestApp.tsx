'use client';

import React, { useEffect, useState } from 'react';
import { Compass, Sparkles } from 'lucide-react';
import { getAllModules } from '@/lib/courses';
import {
  DEFAULT_PROGRESS,
  loadProgress,
  recordSessionCompletion,
  resetProgress,
} from '@/lib/progress';
import type { ConceptData, ModuleData, UserProgress } from '@/types/cfa';
import { DuolingoPath } from './DuolingoPath';
import { SessionView } from './SessionView';
import { StudioInstaView } from './StudioInstaView';

type ActiveTab = 'parcours' | 'studio';

export const CFAQuestApp: React.FC = () => {
  const modules = getAllModules();

  const [tab, setTab] = useState<ActiveTab>('parcours');
  const [selectedModuleId, setSelectedModuleId] = useState<string>(
    modules[0]?.module_id ?? '',
  );
  const [progress, setProgress] = useState<UserProgress>(DEFAULT_PROGRESS);
  const [activeSession, setActiveSession] = useState<{
    module: ModuleData;
    concept: ConceptData;
  } | null>(null);
  const [studioConceptId, setStudioConceptId] = useState<string>(
    modules[0]?.concepts[0]?.id ?? '',
  );

  useEffect(() => {
    setProgress(loadProgress());
  }, []);

  const activeModule =
    modules.find((m) => m.module_id === selectedModuleId) ?? modules[0];

  if (!activeModule) {
    return (
      <main className="mx-auto max-w-2xl px-4 py-12 text-center text-finance-muted">
        Aucun module chargé. Lance{' '}
        <code>python3 scripts/extract_courses.py --all</code>.
      </main>
    );
  }

  const handleSelectModule = (moduleId: string) => {
    setSelectedModuleId(moduleId);
    const mod = modules.find((m) => m.module_id === moduleId);
    if (mod && mod.concepts[0]) {
      setStudioConceptId(mod.concepts[0].id);
    }
  };

  // Mode Session plein écran (Cours guidé en slides + Quiz QCM)
  if (activeSession) {
    return (
      <SessionView
        moduleName={activeSession.module.module}
        concept={activeSession.concept}
        onExit={() => setActiveSession(null)}
        onComplete={(score, totalQuestions) => {
          const { next, earnedXp } = recordSessionCompletion(
            progress,
            activeSession.concept.id,
            score,
            totalQuestions,
            activeSession.concept.xp_reward,
          );
          setProgress(next);
          return { earnedXp, newStreak: next.streak };
        }}
        onOpenStudio={(conceptId) => {
          setSelectedModuleId(activeSession.module.module_id);
          setStudioConceptId(conceptId);
          setActiveSession(null);
          setTab('studio');
        }}
      />
    );
  }

  return (
    <div className="min-h-screen bg-finance-bg">
      <main className="mx-auto w-full max-w-2xl px-4 pt-5">
        {tab === 'parcours' ? (
          <DuolingoPath
            modules={modules}
            activeModule={activeModule}
            progress={progress}
            onSelectModule={handleSelectModule}
            onStartSession={(mod, concept) =>
              setActiveSession({ module: mod, concept })
            }
            onOpenStudioForConcept={(moduleId, conceptId) => {
              setSelectedModuleId(moduleId);
              setStudioConceptId(conceptId);
              setTab('studio');
            }}
            onResetProgress={() => {
              setProgress(resetProgress());
            }}
          />
        ) : (
          <StudioInstaView
            modules={modules}
            activeModule={activeModule}
            selectedConceptId={studioConceptId}
            progress={progress}
            onSelectModule={handleSelectModule}
            onSelectConcept={setStudioConceptId}
          />
        )}
      </main>

      {/* Barre de navigation mobile-first fixe en bas */}
      <nav className="fixed bottom-0 left-0 right-0 z-40 border-t border-finance-border bg-finance-bg/95 px-4 py-2.5 backdrop-blur">
        <div className="mx-auto grid max-w-2xl grid-cols-2 gap-2">
          <button
            type="button"
            onClick={() => setTab('parcours')}
            className={`flex items-center justify-center gap-2 rounded-xl py-3 font-heading text-sm font-bold transition ${
              tab === 'parcours'
                ? 'bg-finance-emerald/15 text-finance-emerald ring-1 ring-finance-emerald/40'
                : 'text-finance-muted hover:bg-finance-card hover:text-finance-text'
            }`}
          >
            <Compass className="h-4 w-4" />
            <span>Parcours CFA</span>
          </button>

          <button
            type="button"
            onClick={() => setTab('studio')}
            className={`flex items-center justify-center gap-2 rounded-xl py-3 font-heading text-sm font-bold transition ${
              tab === 'studio'
                ? 'bg-finance-emerald/15 text-finance-emerald ring-1 ring-finance-emerald/40'
                : 'text-finance-muted hover:bg-finance-card hover:text-finance-text'
            }`}
          >
            <Sparkles className="h-4 w-4" />
            <span>Studio Insta</span>
          </button>
        </div>
      </nav>
    </div>
  );
};
