import type { UserProgress } from '@/types/cfa';

const STORAGE_KEY = 'cfa_duolingo_progress_v1';

export const DEFAULT_PROGRESS: UserProgress = {
  xp: 0,
  streak: 0,
  lastStudyDate: null,
  completedConcepts: {},
};

function getTodayIso(): string {
  const now = new Date();
  const y = now.getFullYear();
  const m = String(now.getMonth() + 1).padStart(2, '0');
  const d = String(now.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
}

function getYesterdayIso(): string {
  const d = new Date();
  d.setDate(d.getDate() - 1);
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  return `${y}-${m}-${day}`;
}

/**
 * Persistance locale (localStorage) isolée pour brancher Supabase facilement en Phase 2.
 */
export function loadProgress(): UserProgress {
  if (typeof window === 'undefined') return DEFAULT_PROGRESS;
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return DEFAULT_PROGRESS;
    const parsed = JSON.parse(raw) as Partial<UserProgress>;
    return {
      xp: typeof parsed.xp === 'number' ? parsed.xp : 0,
      streak: typeof parsed.streak === 'number' ? parsed.streak : 0,
      lastStudyDate: parsed.lastStudyDate ?? null,
      completedConcepts: parsed.completedConcepts ?? {},
    };
  } catch {
    return DEFAULT_PROGRESS;
  }
}

export function saveProgress(progress: UserProgress): void {
  if (typeof window === 'undefined') return;
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(progress));
  } catch {
    // Ignore quota errors
  }
}

export function recordSessionCompletion(
  current: UserProgress,
  conceptId: string,
  score: number,
  totalQuestions: number,
  xpReward: number,
): { next: UserProgress; earnedXp: number } {
  const today = getTodayIso();
  const yesterday = getYesterdayIso();

  let nextStreak = current.streak;
  if (current.lastStudyDate === today) {
    nextStreak = Math.max(1, current.streak);
  } else if (current.lastStudyDate === yesterday) {
    nextStreak = current.streak + 1;
  } else {
    nextStreak = 1;
  }

  const prev = current.completedConcepts[conceptId];
  const ratio = totalQuestions > 0 ? score / totalQuestions : 1;
  // Plein XP la 1ère fois (pondéré par le score, minimum 40%), bonus révision +15 XP ensuite
  const earnedXp = prev
    ? Math.max(10, Math.round(15 * Math.max(0.5, ratio)))
    : Math.max(Math.round(xpReward * 0.4), Math.round(xpReward * ratio));

  const next: UserProgress = {
    xp: current.xp + earnedXp,
    streak: nextStreak,
    lastStudyDate: today,
    completedConcepts: {
      ...current.completedConcepts,
      [conceptId]: {
        completedAt: new Date().toISOString(),
        bestScore: Math.max(prev?.bestScore ?? 0, score),
        totalQuestions,
        attempts: (prev?.attempts ?? 0) + 1,
      },
    },
  };

  saveProgress(next);
  return { next, earnedXp };
}

export function resetProgress(): UserProgress {
  saveProgress(DEFAULT_PROGRESS);
  return DEFAULT_PROGRESS;
}
