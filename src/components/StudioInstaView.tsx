'use client';

import React, { useState } from 'react';
import {
  Check,
  Clapperboard,
  Copy,
  Hash,
  Layers,
  Sparkles,
  Zap,
} from 'lucide-react';
import type { ModuleData, UserProgress } from '@/types/cfa';

interface StudioInstaViewProps {
  modules: ModuleData[];
  activeModule: ModuleData;
  selectedConceptId: string;
  progress: UserProgress;
  onSelectModule: (moduleId: string) => void;
  onSelectConcept: (conceptId: string) => void;
}

export const StudioInstaView: React.FC<StudioInstaViewProps> = ({
  modules,
  activeModule,
  selectedConceptId,
  progress,
  onSelectModule,
  onSelectConcept,
}) => {
  const [copiedKey, setCopiedKey] = useState<string | null>(null);

  const concept =
    activeModule.concepts.find((c) => c.id === selectedConceptId) ??
    activeModule.concepts[0];

  const copyText = async (key: string, text: string) => {
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      const textarea = document.createElement('textarea');
      textarea.value = text;
      document.body.appendChild(textarea);
      textarea.select();
      document.execCommand('copy');
      document.body.removeChild(textarea);
    }
    setCopiedKey(key);
    window.setTimeout(() => {
      setCopiedKey((prev) => (prev === key ? null : prev));
    }, 1800);
  };

  if (!concept) return null;

  const totalPacks = modules.reduce((sum, m) => sum + m.concepts.length, 0);
  const insta = concept.angle_instagram;

  const carouselFullText = insta.slides_carrousel
    .map((s) => `Slide ${s.slide} — ${s.titre}\n${s.texte}`)
    .join('\n\n');

  const fullPackText = [
    `=== ${concept.titre} (${activeModule.module}) ===`,
    '',
    `🔥 HOOK (2 SEC) :\n${insta.hook_2s}`,
    '',
    `🎬 SCRIPT REEL (30 SEC) :\n${insta.script_reel_30s}`,
    '',
    `🖼️ CARROUSEL INSTAGRAM :\n${carouselFullText}`,
    '',
    `🏷️ HASHTAGS :\n${insta.caption_hashtags}`,
  ].join('\n');

  const scriptLines = insta.script_reel_30s.split('\n').filter(Boolean);

  return (
    <div className="space-y-5 pb-28">
      {/* Header Studio Insta */}
      <div className="flex items-start justify-between gap-3 rounded-2xl border border-finance-border bg-finance-card p-4">
        <div>
          <div className="inline-flex items-center gap-1.5 rounded-full border border-finance-emerald/30 bg-finance-emerald/10 px-2.5 py-0.5 text-[11px] font-semibold uppercase tracking-wider text-finance-emerald">
            <Sparkles className="h-3 w-3" />
            Studio Insta • {totalPacks} Scripts & Carrousels
          </div>
          <h1 className="mt-1.5 font-heading text-xl font-extrabold text-finance-text">
            Générateur Reels & Carrousels
          </h1>
          <p className="mt-0.5 text-xs text-finance-muted">
            Choisis un module CFA puis une fiche pour copier le Hook, Script 30 s
            et Carrousel en 1 clic.
          </p>
        </div>

        <button
          type="button"
          onClick={() => copyText('all', fullPackText)}
          className="flex shrink-0 items-center gap-1.5 rounded-xl bg-finance-emerald px-3.5 py-2.5 font-heading text-xs font-extrabold text-finance-bg transition hover:bg-emerald-400 active:scale-95"
        >
          {copiedKey === 'all' ? (
            <>
              <Check className="h-4 w-4" />
              Copié !
            </>
          ) : (
            <>
              <Copy className="h-4 w-4" />
              Tout copier
            </>
          )}
        </button>
      </div>

      {/* Sélecteur de Module (S1 à S9) */}
      <div className="space-y-2">
        <div className="-mx-1 flex gap-1.5 overflow-x-auto px-1 pb-1">
          {modules.map((mod) => {
            const isSelected = mod.module_id === activeModule.module_id;
            return (
              <button
                key={mod.module_id}
                type="button"
                onClick={() => onSelectModule(mod.module_id)}
                className={`shrink-0 rounded-xl border px-3 py-1.5 font-heading text-xs font-bold transition ${
                  isSelected
                    ? 'border-finance-emerald bg-finance-emerald text-finance-bg'
                    : 'border-finance-border bg-finance-card text-finance-muted hover:border-finance-muted hover:text-finance-text'
                }`}
              >
                {mod.dossier_source} • {mod.module_fr}
              </button>
            );
          })}
        </div>

        {/* Sélecteur de fiche / concept dans le module */}
        <div className="-mx-1 flex gap-2 overflow-x-auto px-1 pb-1">
          {activeModule.concepts.map((c) => {
            const isSelected = c.id === concept.id;
            const isDone = Boolean(progress.completedConcepts[c.id]);
            return (
              <button
                key={c.id}
                type="button"
                onClick={() => onSelectConcept(c.id)}
                className={`shrink-0 rounded-xl border px-3.5 py-2 text-left transition ${
                  isSelected
                    ? 'border-finance-emerald bg-finance-emerald/15 text-finance-text'
                    : 'border-finance-border bg-finance-card text-finance-muted hover:border-finance-muted'
                }`}
              >
                <div className="flex items-center gap-1.5 text-[10px] font-bold uppercase tracking-wider">
                  <span className={isSelected ? 'text-finance-emerald' : ''}>
                    Niveau {c.niveau}
                  </span>
                  {isDone ? (
                    <Check className="h-3 w-3 text-finance-emerald" />
                  ) : null}
                </div>
                <div className="mt-0.5 max-w-[180px] truncate font-heading text-xs font-bold">
                  {c.titre}
                </div>
              </button>
            );
          })}
        </div>
      </div>

      {/* Bloc 1 : Hook 2 secondes */}
      <div className="rounded-2xl border border-finance-emerald/40 bg-gradient-to-br from-emerald-950/40 to-finance-card p-4">
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-finance-emerald">
            <Zap className="h-4 w-4" />
            Hook 2 secondes (Arrêt de scroll)
          </div>
          <button
            type="button"
            onClick={() => copyText('hook', insta.hook_2s)}
            className="flex items-center gap-1 rounded-lg border border-finance-border bg-finance-bg px-2.5 py-1 text-xs font-semibold text-finance-text transition hover:border-finance-emerald hover:text-finance-emerald"
          >
            {copiedKey === 'hook' ? (
              <>
                <Check className="h-3.5 w-3.5 text-finance-emerald" />
                Copié
              </>
            ) : (
              <>
                <Copy className="h-3.5 w-3.5" />
                Copier
              </>
            )}
          </button>
        </div>
        <p className="mt-3 font-heading text-lg font-extrabold leading-snug text-finance-text">
          « {insta.hook_2s} »
        </p>
      </div>

      {/* Bloc 2 : Script Reel 30 secondes */}
      <div className="rounded-2xl border border-finance-border bg-finance-card p-4">
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-finance-text">
            <Clapperboard className="h-4 w-4 text-finance-emerald" />
            Script Reel 30 secondes (Voix-off)
          </div>
          <button
            type="button"
            onClick={() => copyText('reel', insta.script_reel_30s)}
            className="flex items-center gap-1 rounded-lg border border-finance-border bg-finance-bg px-2.5 py-1 text-xs font-semibold text-finance-text transition hover:border-finance-emerald hover:text-finance-emerald"
          >
            {copiedKey === 'reel' ? (
              <>
                <Check className="h-3.5 w-3.5 text-finance-emerald" />
                Copié
              </>
            ) : (
              <>
                <Copy className="h-3.5 w-3.5" />
                Copier
              </>
            )}
          </button>
        </div>

        <div className="mt-3 space-y-2.5">
          {scriptLines.map((line, i) => {
            const colonIdx = line.indexOf(':');
            const timeLabel =
              colonIdx > 0 ? line.slice(0, colonIdx).trim() : null;
            const body = colonIdx > 0 ? line.slice(colonIdx + 1).trim() : line;
            return (
              <div
                key={i}
                className="rounded-xl border border-finance-border/70 bg-finance-bg/80 p-3"
              >
                {timeLabel ? (
                  <div className="mb-1 text-[11px] font-bold uppercase tracking-wider text-finance-emerald">
                    {timeLabel}
                  </div>
                ) : null}
                <p className="text-sm leading-relaxed text-finance-text/95">
                  {body}
                </p>
              </div>
            );
          })}
        </div>
      </div>

      {/* Bloc 3 : Slides Carrousel */}
      <div className="rounded-2xl border border-finance-border bg-finance-card p-4">
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-finance-text">
            <Layers className="h-4 w-4 text-finance-emerald" />
            Slides Carrousel ({insta.slides_carrousel.length} slides)
          </div>
          <button
            type="button"
            onClick={() => copyText('carousel', carouselFullText)}
            className="flex items-center gap-1 rounded-lg border border-finance-border bg-finance-bg px-2.5 py-1 text-xs font-semibold text-finance-text transition hover:border-finance-emerald hover:text-finance-emerald"
          >
            {copiedKey === 'carousel' ? (
              <>
                <Check className="h-3.5 w-3.5 text-finance-emerald" />
                Copié
              </>
            ) : (
              <>
                <Copy className="h-3.5 w-3.5" />
                Copier tout
              </>
            )}
          </button>
        </div>

        <div className="mt-3 flex gap-3 overflow-x-auto pb-2">
          {insta.slides_carrousel.map((slide) => (
            <div
              key={slide.slide}
              className="flex min-h-[210px] w-60 shrink-0 flex-col justify-between rounded-2xl border border-finance-border bg-finance-bg p-4 shadow-md"
            >
              <div>
                <div className="flex items-center justify-between">
                  <span className="rounded-full bg-finance-emerald/15 px-2 py-0.5 font-heading text-[10px] font-extrabold text-finance-emerald">
                    SLIDE {slide.slide}/{insta.slides_carrousel.length}
                  </span>
                  <button
                    type="button"
                    onClick={() =>
                      copyText(
                        `slide-${slide.slide}`,
                        `${slide.titre}\n${slide.texte}`,
                      )
                    }
                    className="text-finance-muted transition hover:text-finance-emerald"
                    title="Copier cette slide"
                  >
                    {copiedKey === `slide-${slide.slide}` ? (
                      <Check className="h-3.5 w-3.5 text-finance-emerald" />
                    ) : (
                      <Copy className="h-3.5 w-3.5" />
                    )}
                  </button>
                </div>
                <h3 className="mt-3 font-heading text-base font-extrabold leading-snug text-finance-text">
                  {slide.titre}
                </h3>
                <p className="mt-2 text-xs leading-relaxed text-finance-muted">
                  {slide.texte}
                </p>
              </div>
              <div className="mt-4 h-1 w-10 rounded-full bg-finance-emerald/70" />
            </div>
          ))}
        </div>
      </div>

      {/* Bloc 4 : Hashtags */}
      <div className="flex items-center justify-between gap-3 rounded-2xl border border-finance-border bg-finance-card p-4">
        <div className="min-w-0">
          <div className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-finance-muted">
            <Hash className="h-3.5 w-3.5 text-finance-emerald" />
            Hashtags suggérés
          </div>
          <p className="mt-1 truncate text-sm text-finance-emerald">
            {insta.caption_hashtags}
          </p>
        </div>
        <button
          type="button"
          onClick={() => copyText('tags', insta.caption_hashtags)}
          className="flex shrink-0 items-center gap-1 rounded-lg border border-finance-border bg-finance-bg px-2.5 py-1.5 text-xs font-semibold text-finance-text transition hover:border-finance-emerald hover:text-finance-emerald"
        >
          {copiedKey === 'tags' ? (
            <>
              <Check className="h-3.5 w-3.5 text-finance-emerald" />
              Copié
            </>
          ) : (
            <>
              <Copy className="h-3.5 w-3.5" />
              Copier
            </>
          )}
        </button>
      </div>
    </div>
  );
};
