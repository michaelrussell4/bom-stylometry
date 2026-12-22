import React, { useMemo, useState } from 'react';
import EChart, { LAB_THEME } from './EChart';
import { CLASS_LABELS, fmtNum, fmtPct, fmtPval } from './labMeta';
import audit from '../data/phase1_corpus_audit.json';
import skAudit from '../data/skousen_earliest_audit.json';
import exp01 from '../data/exp01_jockers_vs_ensc.json';
import exp02 from '../data/exp02_personal_relatives.json';
import exp03 from '../data/exp03_mosiah_priority.json';
import exp07 from '../data/exp07_adversarial_audit.json';
import manifestRaw from '../data/corpus_manifest.json';

type Tab = 'protocol' | 'replications' | 'audit' | 'manifest';

export default function MethodologyView() {
  const [tab, setTab] = useState<Tab>('protocol');
  const [query, setQuery] = useState('');
  const [groupFilter, setGroupFilter] = useState('all');

  const manifest: any[] = manifestRaw as any[];
  const groups = useMemo(() => ['all', ...Array.from(new Set(manifest.map((m) => m.group))).sort()], [manifest]);
  const filteredManifest = useMemo(() => {
    const q = query.trim().toLowerCase();
    return manifest.filter((m) => {
      if (groupFilter !== 'all' && m.group !== groupFilter) return false;
      if (!q) return true;
      return `${m.doc_id} ${m.author} ${m.author_class} ${m.genre}`.toLowerCase().includes(q);
    });
  }, [manifest, query, groupFilter]);

  // Jockers Replication vs Published
  const jRep = (exp01.primary_results as any)?.jockers_2008_stanford_nsc_replication ?? {};
  const jOption = useMemo(() => {
    const ours = jRep?.bom_assigned_shares ?? {};
    const pub = jRep?.published_jockers_2008_benchmark_shares ?? {};
    const keys = Array.from(new Set([...Object.keys(pub), ...Object.keys(ours)]));
    return {
      tooltip: { trigger: 'axis', backgroundColor: '#0F172A', borderColor: '#334155', textStyle: { color: '#EEF2F7', fontSize: 12 } },
      legend: { top: 0, textStyle: { color: LAB_THEME.muted, fontSize: 11 } },
      grid: { top: 34, right: 20, bottom: 38, left: 48 },
      xAxis: { type: 'category', data: keys.map((k) => CLASS_LABELS[k] ?? k), axisLabel: { color: '#CBD5E1', fontSize: 10.5 } },
      yAxis: { type: 'value', min: 0, max: 0.55, axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 }, splitLine: { lineStyle: { color: LAB_THEME.grid } } },
      series: [
        { name: 'Published Jockers (2008)', type: 'bar', data: keys.map((k) => pub[k] ?? 0), itemStyle: { color: '#475569', borderRadius: [4, 4, 0, 0] } },
        { name: 'Our Exact Replication', type: 'bar', data: keys.map((k) => ours[k] ?? 0), itemStyle: { color: LAB_THEME.cyan, borderRadius: [4, 4, 0, 0] } },
      ],
    };
  }, [jRep]);

  // Feature-Family Concordance Table (MFW-50/100/200/300 & Char-3/4/5)
  const e7 = (exp07.primary_results as any) ?? {};
  const featSens = e7?.feature_family_concordance ?? {};
  const chunkSens = e7?.chunk_size_sensitivity ?? {};
  const dictShift = e7?.dictation_shift_calibration ?? {};
  const edSens = e7?.skousen_vs_1830_sensitivity ?? {};
  const ocrCorr = e7?.ocr_noise_correlation ?? {};
  const lodoCounts = e7?.lodo_jackknife_closest_class_counts ?? {};

  const e2Strict = (exp02.primary_results as any)?.strict_antecedents ?? {};
  const e3Ctrl = (exp03.primary_results as any)?.controlled?.large_vs_small_therefore_wherefore ?? {};

  return (
    <div className="space-y-8">
      <header className="border-b border-borderline pb-6 space-y-2">
        <div className="eyebrow">04 · Full Transparency, Plain-English Glossary &amp; Adversarial Audit</div>
        <h1 className="text-3xl sm:text-4xl font-bold text-ink">How We Tested It — Methodology &amp; Audit</h1>
        <p className="text-sm text-muted max-w-3xl leading-relaxed">
          Start with the 30-second plain-English guide below, or dive into every preprocessing rule, baseline replication, adversarial sensitivity check, and all {manifest.length} documents in our library — including the 3 code bugs we found and fixed in V2.
        </p>
      </header>

      {/* Tab Strip */}
      <div className="flex flex-wrap gap-2">
        {[
          { id: 'protocol', label: 'Protocol & Data Hygiene' },
          { id: 'replications', label: 'Baseline Replications' },
          { id: 'audit', label: 'Adversarial Self-Audit' },
          { id: 'manifest', label: `Corpus Manifest (${manifest.length} docs)` },
        ].map((t) => (
          <button
            key={t.id}
            type="button"
            onClick={() => setTab(t.id as Tab)}
            className={`px-4 py-2 rounded-xl text-xs font-mono border transition-all ${
              tab === t.id
                ? 'bg-lab-cyan/15 border-lab-cyan/45 text-lab-cyan font-medium'
                : 'bg-surface border-borderline text-muted hover:text-ink'
            }`}
          >
            {t.label}
          </button>
        ))}
      </div>

      {/* TAB 1: Protocol & Hygiene */}
      {tab === 'protocol' && (
        <div className="space-y-6">
          <div className="panel border-lab-cyan/25 bg-lab-cyan/[0.025] space-y-4">
            <div>
              <div className="eyebrow">30-Second Plain-English Guide</div>
              <h2 className="text-xl font-semibold text-ink mt-0.5">What each statistical test actually measures</h2>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3 text-xs">
              {[
                ['Style Distance (Cosine Delta)', 'Compares how often two texts use the top 200 everyday words (like "the", "of", "unto", "which"). Zero means identical habits; under ~0.44 is typical for two essays by the same author, and ~1.05 is typical for two unrelated novelists.'],
                ['General Impostors Test', 'Runs 80 random head-to-head rounds asking: "Is this suspect closer to the Book of Mormon than a bunch of random unrelated books?" A score near 1.0 means consistently closest; near 0.0 means it loses almost every round.'],
                ['Pipeline A vs. B (KJV Masking)', 'Pipeline A keeps the raw word stream (punctuation stripped). Pipeline B also removes direct King James Bible quotes and repeated "and it came to pass" formulas so shared scripture text cannot artificially inflate similarity.'],
                ['Signature Words (Monroe Log-Odds)', 'Finds everyday function and discourse words that strongly favor one author over another while adjusting for sample size. We exclude character and place names so story topic never masquerades as writing style.'],
                ['Leave-One-Block-Out Test', 'Hides one ~1,600-word passage at a time and checks whether the computer can guess which internal narrator wrote it based on the rest. Comparing against Dickens’s Bleak House tells us how seriously to take that score.'],
                ['Perplexity (Historical Era Test)', 'Measures how "surprised" a 3-word language model trained on each 20-year slice of historical English is by a book. Lower perplexity means phrasing feels more familiar — though Bible imitations can confuse era with style.'],
              ].map(([title, desc]) => (
                <div key={title} className="panel-inset p-3.5 space-y-1">
                  <div className="font-mono text-[11px] font-semibold text-lab-cyan">{title}</div>
                  <p className="text-muted leading-relaxed">{desc}</p>
                </div>
              ))}
            </div>
          </div>

          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="panel">
              <div className="kpi-label">Hygiene Unit Tests</div>
              <div className="kpi-value text-lab-emerald mt-1">6 / 6 PASS</div>
              <div className="text-xs text-muted mt-1">pytest tests/test_hygiene.py</div>
            </div>
            <div className="panel">
              <div className="kpi-label">Skousen OCR Audit</div>
              <div className="kpi-value text-ink mt-1">{(skAudit as any)?.skousen_total_words?.toLocaleString() ?? '—'}</div>
              <div className="text-xs text-muted mt-1">
                OOV {(((skAudit as any)?.ocr_metrics?.oov_rate ?? 0) * 100).toFixed(2)}% · {(skAudit as any)?.ocr_pages_processed ?? '—'} body pages
              </div>
            </div>
            <div className="panel">
              <div className="kpi-label">Included Corpus</div>
              <div className="kpi-value text-lab-cyan mt-1">{audit.total_docs_included}</div>
              <div className="text-xs text-muted mt-1">{(audit.total_words_included / 1e6).toFixed(2)}M total words</div>
            </div>
            <div className="panel">
              <div className="kpi-label">Copyright Policy</div>
              <div className="kpi-value text-lab-violet mt-1">ZERO TEXT</div>
              <div className="text-xs text-muted mt-1">Stats &amp; metadata only exported</div>
            </div>
          </div>

          <div className="panel space-y-4">
            <h2 className="text-xl font-semibold text-ink">Six Non-Negotiable Data Hygiene Rules</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
              {[
                ['1. Primary Text Locked', 'Uses Royal Skousen’s The Earliest Text (2009) locally (gitignored) with 1830 OpenScripture as secondary check. Modern 1981/2013 LDS editions are banned in code.'],
                ['2. Zero Punctuation Features', 'John Gilbert added ~99% of 1830 punctuation. Every pipeline tokenizes strictly to lowercase ASCII [a-z]+; sentence/clause length features are banned.'],
                ['3. Dual KJV & Formula Masking', 'Every experiment runs on Pipeline A (raw) and Pipeline B (1769 Blayney KJV spans + "it came to pass" formulas masked).'],
                ['4. Strict Scribe Isolation', 'joseph_smith_holograph restricts to verified sole-scribe 1829–1839 JSP pages (6,761 w). Clerk-dictated D&C/revelations (102,225 w) live in a separate class.'],
                ['5. Signed Periodical Bylines Only', 'Evening and Morning Star raw IA scan is quarantined. Rigdon (1835–38, ~15.5k w) and Phelps (1834–36, ~18.6k w) include strictly signed letters/orations only.'],
                ['6. OCR Cleaning & OOV Logging', 'Long-s, ligatures, running headers, and end-of-line hyphens are repaired before tokenization; per-document OOV rates are logged and noisy files quarantined.'],
              ].map(([title, desc]) => (
                <div key={title} className="panel-inset p-4 space-y-1">
                  <div className="font-mono text-xs text-lab-emerald font-semibold">{title}</div>
                  <p className="text-muted leading-relaxed">{desc}</p>
                </div>
              ))}
            </div>
          </div>

          <div className="panel border-lab-amber/30 space-y-2">
            <div className="eyebrow">V1 → V2 Forensic Code Audit Log</div>
            <h3 className="text-lg font-semibold text-ink">3 Real Code Bugs Found &amp; Patched</h3>
            <ul className="space-y-2 text-xs text-muted list-disc pl-5 leading-relaxed">
              <li><strong className="text-ink">Bug #1 (exp07 char_3/char_5):</strong> <code>build_char_ngram_matrix</code> omitted <code>n=n_char</code> on query matrix, producing all-zero vectors for char-3 and char-5. Fixed and re-verified.</li>
              <li><strong className="text-ink">Bug #2 (exp01 Jockers spelling):</strong> Stanford <code>dataMatrix.txt</code> spells Oliver Cowdery&apos;s 19 rows as <code>"Cowdrey"</code>. Added alias; now exact <code>239</code> BoM chapters &amp; <code>217</code> candidate rows.</li>
              <li><strong className="text-ink">Bug #3 (exp04 Cosine Delta control):</strong> Two-class z-score standardization degraded the Federalist control. Switched to standard multi-author Würzburg background standardization + explicit GI pairwise accuracy.</li>
            </ul>
          </div>
        </div>
      )}

      {/* TAB 2: Baseline Replications */}
      {tab === 'replications' && (
        <div className="space-y-6">
          <div className="panel space-y-3">
            <div className="eyebrow">Jockers et al. (2008) Stanford Replication</div>
            <h2 className="text-xl font-semibold text-ink">Closed-Set NSC — Exact Matrix Audit ({jRep.n_bom_chapters} BoM chapters / {jRep.n_candidates_docs} candidate rows)</h2>
            <p className="text-xs text-muted">
              Fixing the <code>"Cowdrey"</code> typo restores all 19 Cowdery rows and yields exact 239 BoM chapters. Remember: closed-set NSC forces probabilities to sum to 1.0 even for unrelated authors (Dickens, Hawthorne, Melville).
            </p>
            <EChart option={jOption} height={320} />
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="panel space-y-3">
              <div className="eyebrow">Carmack (2021) Benchmark</div>
              <h3 className="text-lg font-semibold text-ink">Strict Personal Relative &ldquo;which&rdquo; Rates</h3>
              <div className="space-y-2 text-xs">
                {['bom_earliest_ctrl', 'bom_1830_ctrl', 'kjv_1769', 'tcp_1550_1599', 'tcp_1600_1649', 'pseudo_biblical_all', 'joseph_smith_dictated', 'tcp_1750_1799', 'joseph_smith_holograph', 'rigdon_early', 'spalding', 'ethan_smith', 'impostors_19c_prose'].map((k) => {
                  const row = e2Strict[k];
                  if (!row) return null;
                  return (
                    <div key={k} className="flex items-center justify-between gap-3">
                      <span className="text-muted w-44 truncate" title={CLASS_LABELS[k] ?? k}>{CLASS_LABELS[k] ?? k}</span>
                      <div className="flex-1 h-2 bg-inset rounded-full overflow-hidden">
                        <div className="h-full bg-lab-amber rounded-full" style={{ width: `${Math.min(100, row.which_pct * 2.2)}%` }} />
                      </div>
                      <span className="font-mono text-ink w-14 text-right">{row.which_pct}%</span>
                    </div>
                  );
                })}
              </div>
            </div>

            <div className="panel space-y-3">
              <div className="eyebrow">Metcalfe (1993) Benchmark</div>
              <h3 className="text-lg font-semibold text-ink">Mosiah-Priority therefore vs. wherefore</h3>
              <div className="grid grid-cols-2 gap-3 pt-2">
                <div className="panel-inset p-4">
                  <div className="kpi-label">Large Plates (Mosiah–Moroni)</div>
                  <div className="font-mono text-2xl font-semibold text-lab-cyan mt-1">{fmtPct(e3Ctrl.large_therefore_share, 1)}</div>
                  <div className="text-[11px] font-mono text-dim">{e3Ctrl.large_plates_therefore} th / {e3Ctrl.large_plates_wherefore} wh</div>
                </div>
                <div className="panel-inset p-4">
                  <div className="kpi-label">Small Plates (1 Ne–WoM)</div>
                  <div className="font-mono text-2xl font-semibold text-lab-amber mt-1">{fmtPct(e3Ctrl.small_therefore_share, 1)}</div>
                  <div className="text-[11px] font-mono text-dim">{e3Ctrl.small_plates_therefore} th / {e3Ctrl.small_plates_wherefore} wh</div>
                </div>
              </div>
              <div className="text-xs font-mono text-muted pt-2">
                Odds Ratio = <span className="text-ink">{e3Ctrl.odds_ratio}</span> · Fisher exact p = <span className="text-lab-emerald">{fmtPval(e3Ctrl.fisher_exact_p)}</span>
              </div>
              <p className="text-xs text-muted leading-relaxed">
                This sharp break coincides with both the 1829 dictation pause AND the claimed ancient Large/Small Plates boundary — see Internal Voices for the within-Mormon drift test that separates the two.
              </p>
            </div>
          </div>
        </div>
      )}

      {/* TAB 3: Adversarial Self-Audit */}
      {tab === 'audit' && (
        <div className="space-y-6">
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="panel">
              <div className="kpi-label">1k vs. 5k Chunk Stability</div>
              <div className="kpi-value text-lab-emerald mt-1">ρ = {fmtNum(e7?.chunk_1k_vs_5k_spearman?.rho, 3)}</div>
              <div className="text-[11px] font-mono text-dim">p = {fmtPval(e7?.chunk_1k_vs_5k_spearman?.p)}</div>
            </div>
            <div className="panel">
              <div className="kpi-label">MFW-200 vs. Char-4</div>
              <div className="kpi-value text-lab-cyan mt-1">ρ = {fmtNum(e7?.mfw200_vs_char4_spearman?.rho, 3)}</div>
              <div className="text-[11px] font-mono text-dim">p = {fmtPval(e7?.mfw200_vs_char4_spearman?.p)}</div>
            </div>
            <div className="panel">
              <div className="kpi-label">Skousen vs. 1830 Ed.</div>
              <div className="kpi-value text-lab-violet mt-1">ρ = {fmtNum(edSens?.spearman_rho, 3)}</div>
              <div className="text-[11px] font-mono text-dim">max Δ = {fmtNum(edSens?.max_abs_delta, 4)}</div>
            </div>
            <div className="panel">
              <div className="kpi-label">OCR Noise Corr.</div>
              <div className="kpi-value text-lab-amber mt-1">ρ = {fmtNum(ocrCorr?.spearman_rho, 3)}</div>
              <div className="text-[11px] font-mono text-dim">p = {fmtPval(ocrCorr?.spearman_p)} (n={ocrCorr?.n_candidate_docs})</div>
            </div>
          </div>

          <div className="panel space-y-3 overflow-x-auto">
            <div className="eyebrow">Cross-Feature Rank Concordance (Pipeline B)</div>
            <h3 className="text-lg font-semibold text-ink">Top-3 Closest Classes Across Every Feature Family</h3>
            <table className="w-full text-left border-collapse text-xs min-w-[680px]">
              <thead>
                <tr className="border-b border-borderline font-mono text-[10px] uppercase text-dim">
                  <th className="py-2 pr-3">Feature Set</th>
                  <th className="py-2 px-2">#1 Closest</th>
                  <th className="py-2 px-2">#2 Closest</th>
                  <th className="py-2 px-2">#3 Closest</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-borderline/60 font-mono">
                {Object.entries(featSens).map(([fk, ranks]: [string, any]) => {
                  const arr = Object.entries(ranks);
                  return (
                    <tr key={fk}>
                      <td className="py-2.5 pr-3 text-ink font-semibold">{fk}</td>
                      {[0, 1, 2].map((idx) => (
                        <td key={idx} className="py-2.5 px-2 text-muted">
                          {arr[idx] ? `${arr[idx][0]} (${Number(arr[idx][1]).toFixed(3)})` : '—'}
                        </td>
                      ))}
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="panel space-y-2">
              <div className="eyebrow">Dictation-vs-Writing Calibration</div>
              <h3 className="text-lg font-semibold text-ink">How far does oral dictation move a single author?</h3>
              <div className="space-y-2 pt-2 text-xs font-mono">
                {Object.entries(dictShift).map(([k, v]: [string, any]) => (
                  <div key={k} className="flex justify-between py-1.5 border-b border-borderline/40">
                    <span className="text-muted">{k}</span>
                    <span className="text-ink font-semibold">Δ = {Number(v).toFixed(4)}</span>
                  </div>
                ))}
              </div>
            </div>
            <div className="panel space-y-2">
              <div className="eyebrow">Leave-One-Document-Out Jackknife</div>
              <h3 className="text-lg font-semibold text-ink">Closest Class Stability Across 35 Drops</h3>
              <div className="space-y-2 pt-2 text-xs font-mono">
                {Object.entries(lodoCounts).map(([k, v]: [string, any]) => (
                  <div key={k} className="flex justify-between py-1.5 border-b border-borderline/40">
                    <span className="text-ink">{CLASS_LABELS[k] ?? k}</span>
                    <span className="text-lab-emerald font-semibold">{v} drops</span>
                  </div>
                ))}
              </div>
              <p className="text-[11px] text-muted pt-2">
                Chunk sizes 1k/2k/5k also preserve rank order: top-1 in 5k = <code className="text-ink">{Object.keys(chunkSens?.size_5000 ?? {})[0]}</code>.
              </p>
            </div>
          </div>
        </div>
      )}

      {/* TAB 4: Searchable Corpus Manifest */}
      {tab === 'manifest' && (
        <div className="panel space-y-4">
          <div className="flex flex-col sm:flex-row gap-3">
            <input
              type="text"
              placeholder="Search doc_id, author, class, genre..."
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              className="flex-1 bg-inset border border-borderline rounded-xl px-3.5 py-2 text-xs text-ink placeholder:text-dim focus:outline-none focus:border-lab-cyan/50"
            />
            <select
              value={groupFilter}
              onChange={(e) => setGroupFilter(e.target.value)}
              className="bg-inset border border-borderline rounded-xl px-3 py-2 text-xs font-mono text-ink focus:outline-none focus:border-lab-cyan/50"
            >
              {groups.map((g) => (
                <option key={g} value={g}>{g}</option>
              ))}
            </select>
          </div>
          <div className="text-[11px] font-mono text-dim">Showing {Math.min(filteredManifest.length, 150)} of {filteredManifest.length} matching docs</div>
          <div className="overflow-x-auto max-h-[520px] overflow-y-auto">
            <table className="w-full text-left border-collapse text-[11.5px] min-w-[780px]">
              <thead className="sticky top-0 bg-surface z-10">
                <tr className="border-b border-borderline font-mono text-[10px] uppercase text-dim">
                  <th className="py-2 pr-3">doc_id</th>
                  <th className="py-2 px-2">Group</th>
                  <th className="py-2 px-2">Year</th>
                  <th className="py-2 px-2 text-right">Words</th>
                  <th className="py-2 px-2 text-right">OOV</th>
                  <th className="py-2 pl-2">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-borderline/50">
                {filteredManifest.slice(0, 150).map((m) => (
                  <tr key={m.doc_id} className="hover:bg-white/[0.02]">
                    <td className="py-2 pr-3 font-mono text-[11px] text-ink truncate max-w-[300px]" title={m.doc_id}>{m.doc_id}</td>
                    <td className="py-2 px-2 text-muted">{m.group}</td>
                    <td className="py-2 px-2 font-mono text-muted">{m.year || '—'}</td>
                    <td className="py-2 px-2 text-right font-mono text-ink">{m.word_count.toLocaleString()}</td>
                    <td className="py-2 px-2 text-right font-mono text-muted">{(m.ocr_error_rate * 100).toFixed(2)}%</td>
                    <td className="py-2 pl-2">
                      {m.included ? (
                        <span className="badge badge-emerald">INCL</span>
                      ) : (
                        <span className="badge badge-rose" title={m.exclusion_reason}>EXCL</span>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}
