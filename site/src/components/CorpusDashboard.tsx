import React, { useMemo, useState } from 'react';
import EChart from './EChart';
import audit from '../data/phase1_corpus_audit.json';
import manifest from '../data/corpus_manifest.json';
import skAudit from '../data/skousen_earliest_audit.json';

type ManifestRow = {
  doc_id: string;
  group: string;
  author: string;
  author_class: string;
  holograph: boolean;
  year: number;
  genre: string;
  source_format: string;
  ocr_error_rate: number;
  word_count: number;
  included: boolean;
  exclusion_reason: string;
};

const GROUP_LABELS: Record<string, string> = {
  diachronic_tcp: 'EEBO/ECCO/Evans-TCP (1500–1799)',
  impostor: '19th-c. Impostors (Gutenberg)',
  kjv_1769: '1769 Blayney KJV',
  pseudo_biblical: 'Pseudo-Biblical Controls',
  candidate_19c: '19th-c. Candidates (Signed)',
  control_single_author_multivoice: 'Control: Bleak House',
  control_twain_modern: 'Control: Twain Modern',
  control_twain_pastiche: 'Control: Twain Archaic Pastiche',
  primary_bom: 'Primary: Skousen Earliest Text',
  sensitivity_bom: 'Sensitivity: 1830 First Ed.',
  control_federalist: 'Control: Federalist Papers',
  candidate_js_dictated: 'JS Clerk-Dictated (Isolated)',
  candidate_js: 'JS Pure Holographs (1829–1839)',
};

export default function CorpusDashboard() {
  const [query, setQuery] = useState('');
  const [groupFilter, setGroupFilter] = useState('ALL');
  const [statusFilter, setStatusFilter] = useState<'ALL' | 'INCLUDED' | 'EXCLUDED'>('ALL');

  const rows = manifest as ManifestRow[];
  const groups = useMemo(() => ['ALL', ...Array.from(new Set(rows.map((r) => r.group))).sort()], [rows]);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return rows
      .filter((r) => (groupFilter === 'ALL' ? true : r.group === groupFilter))
      .filter((r) =>
        statusFilter === 'ALL' ? true : statusFilter === 'INCLUDED' ? r.included : !r.included
      )
      .filter(
        (r) =>
          !q ||
          r.doc_id.toLowerCase().includes(q) ||
          r.author_class.toLowerCase().includes(q) ||
          r.genre.toLowerCase().includes(q)
      )
      .sort((a, b) => b.word_count - a.word_count);
  }, [rows, query, groupFilter, statusFilter]);

  const groupChart = useMemo(() => {
    const entries = Object.entries(audit.by_group)
      .filter(([, v]) => v.words_included > 0)
      .sort((a, b) => a[1].words_included - b[1].words_included);
    return {
      tooltip: {
        trigger: 'axis' as const,
        axisPointer: { type: 'shadow' as const },
        formatter: (params: any) => {
          const p = params[0];
          return `<strong>${p.name}</strong><br/>${Number(p.value).toLocaleString()} words`;
        },
      },
      grid: { left: 220, right: 28, top: 16, bottom: 28 },
      xAxis: { type: 'log' as const, name: 'Words (log scale)', nameLocation: 'middle' as const, nameGap: 20 },
      yAxis: {
        type: 'category' as const,
        data: entries.map(([k]) => GROUP_LABELS[k] || k),
        axisLabel: { fontSize: 11, color: '#14181F' },
      },
      series: [
        {
          type: 'bar' as const,
          data: entries.map(([k, v]) => ({
            value: v.words_included,
            itemStyle: {
              color:
                k === 'primary_bom'
                  ? '#3B4CCA'
                  : k === 'pseudo_biblical'
                  ? '#0F766E'
                  : k === 'candidate_js'
                  ? '#9F1239'
                  : '#64748B',
              borderRadius: [0, 4, 4, 0],
            },
          })),
        },
      ],
    };
  }, []);

  const skMask = audit.kjv_masking_summary.skousen_earliest;

  return (
    <div className="space-y-8">
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="card">
          <div className="metric-label">Included Documents</div>
          <div className="metric-value mt-1">{audit.total_docs_included.toLocaleString()}</div>
          <div className="text-xs text-muted mt-1">{audit.total_docs_cataloged} cataloged ({audit.total_docs_cataloged - audit.total_docs_included} quarantined)</div>
        </div>
        <div className="card">
          <div className="metric-label">Total Included Words</div>
          <div className="metric-value mt-1">{(audit.total_words_included / 1_000_000).toFixed(2)}M</div>
          <div className="text-xs text-muted mt-1">Zero-punctuation ASCII tokens</div>
        </div>
        <div className="card">
          <div className="metric-label">Skousen Earliest Text OCR</div>
          <div className="metric-value mt-1">{(skAudit.ocr_metrics.oov_rate * 100).toFixed(2)}%</div>
          <div className="text-xs text-muted mt-1">{skAudit.skousen_total_words.toLocaleString()} words ({skAudit.word_count_delta_pct >= 0 ? '+' : ''}{skAudit.word_count_delta_pct}% vs. 1830)</div>
        </div>
        <div className="card">
          <div className="metric-label">Pipeline B Masking (Skousen)</div>
          <div className="metric-value mt-1">{(skMask.kjv_masked_words + skMask.formula_removed_words).toLocaleString()}</div>
          <div className="text-xs text-muted mt-1">{skMask.kjv_masked_words.toLocaleString()} KJV + {skMask.formula_removed_words.toLocaleString()} formula words</div>
        </div>
      </div>

      <div className="card">
        <h2 className="text-lg font-semibold mb-1">Corpus Volume by Group (Log Scale)</h2>
        <p className="text-xs text-muted mb-4">Includes 15 twenty-year EEBO/ECCO/Evans-TCP bins (1500–1799), pseudo-biblical register controls, strictly isolated Joseph Smith holographs vs. clerk-dictated texts, and known-truth controls.</p>
        <EChart option={groupChart} height={420} />
      </div>

      <div className="card space-y-4">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <h2 className="text-lg font-semibold">Interactive Corpus Manifest</h2>
            <p className="text-xs text-muted">Showing {Math.min(filtered.length, 150)} of {filtered.length} matching documents.</p>
          </div>
          <div className="flex flex-wrap gap-2 text-xs">
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search doc ID, author, genre…"
              className="px-3 py-1.5 rounded-lg border border-rule bg-paper focus:outline-none focus:ring-2 focus:ring-accent-indigo/30"
            />
            <select
              value={groupFilter}
              onChange={(e) => setGroupFilter(e.target.value)}
              className="px-2.5 py-1.5 rounded-lg border border-rule bg-paper"
            >
              {groups.map((g) => (
                <option key={g} value={g}>{g === 'ALL' ? 'All groups' : g}</option>
              ))}
            </select>
            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value as any)}
              className="px-2.5 py-1.5 rounded-lg border border-rule bg-paper"
            >
              <option value="ALL">All statuses</option>
              <option value="INCLUDED">Included only</option>
              <option value="EXCLUDED">Quarantined/Excluded</option>
            </select>
          </div>
        </div>

        <div className="overflow-x-auto max-h-[480px] border border-rule rounded-lg">
          <table className="w-full text-left text-xs border-collapse">
            <thead className="bg-paper sticky top-0 border-b border-rule text-muted uppercase tracking-wider text-[10px]">
              <tr>
                <th className="py-2 px-3">Document ID</th>
                <th className="py-2 px-3">Author Class</th>
                <th className="py-2 px-3">Year</th>
                <th className="py-2 px-3 text-right">Words</th>
                <th className="py-2 px-3 text-right">OOV %</th>
                <th className="py-2 px-3">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-rule/70">
              {filtered.slice(0, 150).map((r) => (
                <tr key={r.doc_id} className="hover:bg-paper/60">
                  <td className="py-2 px-3 font-mono text-[11px] max-w-[300px] truncate" title={r.doc_id}>{r.doc_id}</td>
                  <td className="py-2 px-3">{r.author_class}{r.holograph ? ' ✓' : ''}</td>
                  <td className="py-2 px-3 tabular-nums">{r.year || '—'}</td>
                  <td className="py-2 px-3 text-right tabular-nums">{r.word_count.toLocaleString()}</td>
                  <td className="py-2 px-3 text-right tabular-nums">{(r.ocr_error_rate * 100).toFixed(2)}%</td>
                  <td className="py-2 px-3">
                    {r.included ? (
                      <span className="pill border-accent-teal/30 bg-accent-teal/10 text-accent-teal">Included</span>
                    ) : (
                      <span className="pill border-accent-crimson/30 bg-accent-crimson/10 text-accent-crimson" title={r.exclusion_reason}>Excluded</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
