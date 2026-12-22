export const CLASS_LABELS: Record<string, string> = {
  bom_skousen_earliest: 'Book of Mormon (Skousen)',
  bom_earliest_ctrl: 'BoM Earliest (KJV Masked)',
  bom_1830: 'Book of Mormon (1830)',
  bom_1830_ctrl: 'BoM 1830 (KJV Masked)',
  spalding: 'Solomon Spalding',
  rigdon_early: 'Sidney Rigdon (1835–38)',
  ethan_smith: 'Ethan Smith',
  cowdery: 'Oliver Cowdery',
  pratt: 'Parley P. Pratt',
  phelps: 'W. W. Phelps',
  joseph_smith_holograph: 'JS Holograph (Sole)',
  joseph_smith_dictated: 'JS Dictated / D&C',
  kjv_1769: '1769 Blayney KJV',
  pseudo_biblical: 'Pseudo-Biblical Controls',
  pseudo_biblical_all: 'Pseudo-Biblical Controls',
  impostors_19c: '19c Novelists / Essayists',
  impostors_19c_prose: '19c Novelists / Prose',
  tcp_1550_1599: 'EEBO-TCP (1550–1599)',
  tcp_1600_1649: 'EEBO-TCP (1600–1649)',
  tcp_1750_1799: 'ECCO/Evans (1750–1799)',
  isaiah_malachi: 'Isaiah / Malachi',
  longfellow: 'Longfellow',
  barlow: 'Barlow',
  UNKNOWN: 'UNKNOWN (Out-of-Set)',
};

export const VERDICT_META: Record<string, { label: string; short: string; badgeClass: string; color: string }> = {
  IMPLAUSIBLE: {
    label: 'Ruled Out (as sole author)',
    short: 'RULED OUT',
    badgeClass: 'badge-rose',
    color: '#F43F5E',
  },
  REGISTER_CONFOUNDED: {
    label: 'Style Overlap (Confounds)',
    short: 'STYLE OVERLAP',
    badgeClass: 'badge-amber',
    color: '#F59E0B',
  },
  CLOSEST_PROXIMITY_CONFOUNDED: {
    label: 'Closest — Register/Scribe Confounded',
    short: 'CLOSEST (CONFOUNDED)',
    badgeClass: 'badge-cyan',
    color: '#22D3EE',
  },
  WEAK_OR_CONFOUNDED: {
    label: 'Weak / Confounded',
    short: 'WEAK / CONFOUNDED',
    badgeClass: 'badge-violet',
    color: '#A78BFA',
  },
  REFERENCE_BASELINE: {
    label: 'Reference Baseline',
    short: 'BASELINE',
    badgeClass: 'badge-muted',
    color: '#8B99B0',
  },
};

export const GROUP_COLORS: Record<string, string> = {
  bom_skousen_earliest: '#22D3EE',
  kjv_1769: '#F59E0B',
  pseudo_biblical: '#A78BFA',
  joseph_smith_holograph: '#10B981',
  joseph_smith_dictated: '#34D399',
  rigdon_early: '#F43F5E',
  spalding: '#FB7185',
  cowdery: '#F97316',
  pratt: '#60A5FA',
  phelps: '#E879F9',
  ethan_smith: '#FBBF24',
  impostors_19c: '#64748B',
};

export function fmtNum(x: number | null | undefined, digits = 3): string {
  if (x === null || x === undefined || Number.isNaN(x)) return '—';
  return Number(x).toFixed(digits);
}

export function fmtPct(x: number | null | undefined, digits = 1): string {
  if (x === null || x === undefined || Number.isNaN(x)) return '—';
  return `${(x * 100).toFixed(digits)}%`;
}

export function fmtPval(p: number | null | undefined): string {
  if (p === null || p === undefined || Number.isNaN(p)) return '—';
  if (p < 0.0001) return '< 1e-4';
  if (p < 0.001) return p.toExponential(1);
  return p.toFixed(4);
}
