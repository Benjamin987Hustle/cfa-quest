import catalogJson from '@data/catalog.json';
import s1Json from '@data/modules/s1-ethics.json';
import s2Json from '@data/modules/s2-quantitative-methods.json';
import s3Json from '@data/modules/s3-economics.json';
import s4Json from '@data/modules/s4-corporate-issuers.json';
import s5Json from '@data/modules/s5-equity-investments.json';
import s7Json from '@data/modules/s7-fixed-income.json';
import s8Json from '@data/modules/s8-portfolio-derivatives-alts.json';
import s9Json from '@data/modules/s9-financial-statement-analysis.json';
import type { CatalogData, ConceptData, ModuleData } from '@/types/cfa';

export const CATALOG: CatalogData = catalogJson as CatalogData;

const ALL_MODULE_LIST: ModuleData[] = [
  s1Json as ModuleData,
  s2Json as ModuleData,
  s3Json as ModuleData,
  s4Json as ModuleData,
  s5Json as ModuleData,
  s7Json as ModuleData,
  s8Json as ModuleData,
  s9Json as ModuleData,
].sort((a, b) => a.ordre - b.ordre);

export const LOADED_MODULES: Record<string, ModuleData> = Object.fromEntries(
  ALL_MODULE_LIST.map((m) => [m.module_id, m]),
);

export function getAllModules(): ModuleData[] {
  return ALL_MODULE_LIST;
}

export function getModuleById(moduleId: string): ModuleData | undefined {
  return LOADED_MODULES[moduleId];
}

export function getConceptById(
  conceptId: string,
): { module: ModuleData; concept: ConceptData } | undefined {
  for (const mod of ALL_MODULE_LIST) {
    const concept = mod.concepts.find((c) => c.id === conceptId);
    if (concept) {
      return { module: mod, concept };
    }
  }
  return undefined;
}
