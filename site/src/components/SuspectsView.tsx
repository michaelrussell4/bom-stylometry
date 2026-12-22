import React, { useMemo, useState } from 'react';
import EChart, { LAB_THEME } from './EChart';
import PipelineToggle from './PipelineToggle';
import { CLASS_LABELS, GROUP_COLORS, VERDICT_META, fmtNum, fmtPct, fmtPval } from './labMeta';
import exp04 from '../data/exp04_open_set_attribution.json';
import exp08 from '../data/exp08_verdicts_voices_creative.json';

type Pipe = 'raw' | 'controlled';
type PcaPreset = 'culprits' | 'with_pb' | 'js_split' | 'all';

const PRESET_GROUPS: Record<PcaPreset, { label: string; groups: Set<string> }> = {
  culprits: {
    label: 'Culprits Only',
    groups: new Set(['bom_skousen_earliest', 'spalding', 'rigdon_early', 'ethan_smith', 'cowdery', 'pratt', 'phelps']),
  },
  with_pb: {
    label: '+ Pseudo-Biblical & KJV',
    groups: new Set(['bom_skousen_earliest', 'pseudo_biblical', 'kjv_1769', 'spalding', 'rigdon_early', 'ethan_smith', 'cowdery']),
  },
  js_split: {
    label: 'JS Writing vs. Dictating',
    groups: new Set(['bom_skousen_earliest', 'joseph_smith_holograph', 'joseph_smith_dictated', 'pseudo_biblical', 'kjv_1769']),
  },
  all: {
    label: 'Full Stylistic Space',
    groups: new Set(Object.keys(GROUP_COLORS)),
  },
};

export default function SuspectsView() {
  const [pipe, setPipe] = useState<Pipe>('controlled');
  const [selected, setSelected] = useState<string>('rigdon_early');
  const [preset, setPreset] = useState<PcaPreset>('with_pb');
  const [priorIdx, setPriorIdx] = useState<number>(3); // default p(UNKNOWN) = 0.50

  const p8 = (exp08.primary_results as any)[pipe];
  const p4 = (exp04.primary_results as any)[pipe];
  const rows: any[] = p8?.suspect_plausibility_matrix ?? [];
  const sigMap = p8?.signature_words_suspects ?? {};
  const yard = p8?.calibration_yardsticks ?? {};
  const activeRow = rows.find((r) => r.author_class === selected) ?? rows[0];
  const activeVm = VERDICT_META[activeRow?.verdict_band] ?? VERDICT_META.WEAK_OR_CONFOUNDED;

  // Diverging Monroe Log-Odds Signature Words Chart
  const sigOption = useMemo(() => {
    const entry = sigMap[selected] ?? { overused_in_a: [], underused_in_a: [] };
    const over: any[] = (entry.overused_in_a ?? []).slice(0, 8);
    const under: any[] = (entry.underused_in_a ?? []).slice(0, 8);
    const combined = [...under.slice().reverse(), ...over];
    const shortName = CLASS_LABELS[selected] ?? selected;
    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 12 },
        formatter: (params: any) => {
          const item = combined[params[0].dataIndex];
          const side = item.z_score > 0 ? `Overused in ${shortName}` : 'Overused in BoM';
          return [
            `<div style="font-weight:600;color:#EEF2F7;margin-bottom:4px">"${item.word}" · ${side}</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:#22D3EE">Monroe z-score: ${item.z_score > 0 ? '+' : ''}${item.z_score}</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:#94A3B8">${shortName}: ${item.rate_per_1k_a}/1k (${item.count_a})</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:#94A3B8">Book of Mormon: ${item.rate_per_1k_b}/1k (${item.count_b})</div>`,
          ].join('');
        },
      },
      grid: { top: 28, right: 32, bottom: 26, left: 105 },
      xAxis: {
        type: 'value',
        name: `← More BoM   |   Monroe Log-Odds z-score   |   More ${shortName} →`,
        nameLocation: 'middle',
        nameGap: 18,
        nameTextStyle: { color: LAB_THEME.dim, fontSize: 10, fontFamily: 'JetBrains Mono' },
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 },
        splitLine: { lineStyle: { color: LAB_THEME.grid } },
      },
      yAxis: {
        type: 'category',
        data: combined.map((d) => d.word),
        axisLabel: { color: '#E2E8F0', fontFamily: 'JetBrains Mono', fontSize: 11 },
        axisLine: { lineStyle: { color: LAB_THEME.border } },
      },
      series: [
        {
          type: 'bar',
          data: combined.map((d) => ({
            value: d.z_score,
            itemStyle: {
              color: d.z_score > 0 ? LAB_THEME.rose : LAB_THEME.cyan,
              borderRadius: d.z_score > 0 ? [0, 4, 4, 0] : [4, 0, 0, 4],
            },
          })),
          barMaxWidth: 16,
        },
      ],
    };
  }, [sigMap, selected]);

  // GI Without PB vs. With PB Comparison Chart
  const giCompareOption = useMemo(() => {
    const order = rows.filter((r) => !r.is_reference);
    const cats = order.map((r) => CLASS_LABELS[r.author_class] ?? r.author_class);
    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 12 },
      },
      legend: { top: 0, textStyle: { color: LAB_THEME.muted, fontSize: 11 } },
      grid: { top: 34, right: 20, bottom: 52, left: 48 },
      xAxis: {
        type: 'category',
        data: cats,
        axisLabel: { color: LAB_THEME.muted, fontSize: 10, rotate: 22 },
        axisLine: { lineStyle: { color: LAB_THEME.border } },
      },
      yAxis: {
        type: 'value',
        min: 0,
        max: 1,
        name: 'GI score',
        nameTextStyle: { color: LAB_THEME.dim, fontSize: 10, fontFamily: 'JetBrains Mono' },
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 },
        splitLine: { lineStyle: { color: LAB_THEME.grid } },
      },
      series: [
        {
          name: 'Without Pseudo-Biblical Controls',
          type: 'bar',
          data: order.map((r) => r.gi_score_no_pb ?? 0),
          itemStyle: { color: '#475569', borderRadius: [4, 4, 0, 0] },
        },
        {
          name: 'With Pseudo-Biblical + KJV Controls',
          type: 'bar',
          data: order.map((r) => r.gi_score_with_pb ?? 0),
          itemStyle: { color: LAB_THEME.cyan, borderRadius: [4, 4, 0, 0] },
        },
      ],
    };
  }, [rows]);

  // 2D PCA with Preset Filtering
  const pcaOption = useMemo(() => {
    const pts: any[] = p4?.pca_2d?.points ?? [];
    const evr: number[] = p4?.pca_2d?.explained_variance_ratio ?? [0, 0];
    const allowed = PRESET_GROUPS[preset].groups;
    const byGroup: Record<string, any[]> = {};
    for (const pt of pts) {
      if (!allowed.has(pt.plot_group)) continue;
      (byGroup[pt.plot_group] ??= []).push([pt.pc1, pt.pc2, pt.doc_id, pt.year]);
    }
    return {
      tooltip: {
        trigger: 'item',
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 11 },
        formatter: (params: any) =>
          `<div style="font-weight:600;color:${params.color}">${params.seriesName}</div>` +
          `<div style="font-family:JetBrains Mono,monospace;font-size:10px;color:#94A3B8">${params.data[2]} (${params.data[3]})</div>` +
          `<div style="font-family:JetBrains Mono,monospace;font-size:10px;color:#CBD5E1">PC1: ${params.data[0]} · PC2: ${params.data[1]}</div>`,
      },
      legend: { type: 'scroll', bottom: 0, textStyle: { color: LAB_THEME.muted, fontSize: 10 } },
      grid: { top: 20, right: 20, bottom: 52, left: 48 },
      xAxis: {
        type: 'value',
        name: `PC1 (${(evr[0] * 100).toFixed(1)}%)`,
        nameLocation: 'middle',
        nameGap: 22,
        nameTextStyle: { color: LAB_THEME.dim, fontSize: 10, fontFamily: 'JetBrains Mono' },
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 },
        splitLine: { lineStyle: { color: LAB_THEME.grid } },
      },
      yAxis: {
        type: 'value',
        name: `PC2 (${(evr[1] * 100).toFixed(1)}%)`,
        nameTextStyle: { color: LAB_THEME.dim, fontSize: 10, fontFamily: 'JetBrains Mono' },
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 },
        splitLine: { lineStyle: { color: LAB_THEME.grid } },
      },
      series: Object.entries(byGroup).map(([grp, data]) => ({
        name: CLASS_LABELS[grp] ?? grp,
        type: 'scatter',
        data,
        symbolSize: grp === 'bom_skousen_earliest' ? 9 : 8,
        itemStyle: {
          color: GROUP_COLORS[grp] ?? '#94A3B8',
          opacity: grp === 'bom_skousen_earliest' ? 0.88 : 0.78,
        },
      })),
    };
  }, [p4, preset]);

  // Cosine Delta Bar vs. Calibrated Thresholds
  const distOption = useMemo(() => {
    const sorted = rows.slice().sort((a, b) => (a.cosine_delta_mfw200 ?? 9) - (b.cosine_delta_mfw200 ?? 9));
    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 12 },
      },
      grid: { top: 24, right: 32, bottom: 26, left: 170 },
      xAxis: {
        type: 'value',
        min: 0,
        max: 1.4,
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 },
        splitLine: { lineStyle: { color: LAB_THEME.grid } },
      },
      yAxis: {
        type: 'category',
        data: sorted.map((r) => CLASS_LABELS[r.author_class] ?? r.author_class),
        axisLabel: { color: '#CBD5E1', fontSize: 11 },
        axisLine: { lineStyle: { color: LAB_THEME.border } },
      },
      series: [
        {
          type: 'bar',
          data: sorted.map((r) => ({
            value: r.cosine_delta_mfw200,
            itemStyle: {
              color: (VERDICT_META[r.verdict_band] ?? VERDICT_META.WEAK_OR_CONFOUNDED).color,
              borderRadius: [0, 4, 4, 0],
            },
          })),
          barMaxWidth: 18,
          markLine: {
            symbol: 'none',
            label: { fontFamily: 'JetBrains Mono', fontSize: 9, color: '#CBD5E1', formatter: '{b}' },
            data: [
              { xAxis: yard.same_author_p95, name: 'Fed p95', lineStyle: { color: LAB_THEME.emerald, type: 'dashed', width: 1.5 } },
              { xAxis: yard.diff_author_oos_p50, name: '19c OOS med', lineStyle: { color: LAB_THEME.rose, type: 'dashed', width: 1.5 } },
            ],
          },
        },
      ],
    };
  }, [rows, yard]);

  // Bayesian Prior Sensitivity
  const bayesSweep: any[] = p4?.bayesian_prior_sensitivity ?? [];
  const activePrior = bayesSweep[Math.min(priorIdx, Math.max(0, bayesSweep.length - 1))];
  const bayesOption = useMemo(() => {
    if (!activePrior) return {};
    const entries = Object.entries(activePrior.mean_posterior as Record<string, number>).sort((a, b) => b[1] - a[1]);
    return {
      tooltip: {
        trigger: 'axis',
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 12 },
      },
      grid: { top: 18, right: 24, bottom: 26, left: 160 },
      xAxis: {
        type: 'value',
        min: 0,
        max: 1,
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 },
        splitLine: { lineStyle: { color: LAB_THEME.grid } },
      },
      yAxis: {
        type: 'category',
        data: entries.map(([k]) => CLASS_LABELS[k] ?? k),
        axisLabel: { color: '#CBD5E1', fontSize: 11 },
        axisLine: { lineStyle: { color: LAB_THEME.border } },
      },
      series: [
        {
          type: 'bar',
          data: entries.map(([k, v]) => ({
            value: Number(v.toFixed(4)),
            itemStyle: { color: k === 'UNKNOWN' ? LAB_THEME.violet : LAB_THEME.cyan, borderRadius: [0, 4, 4, 0] },
          })),
          barMaxWidth: 16,
        },
      ],
    };
  }, [activePrior]);

  return (
    <div className="space-y-8">
      {/* Header */}
      <header className="flex flex-col lg:flex-row lg:items-end lg:justify-between gap-4 border-b border-borderline pb-6">
        <div className="space-y-2 max-w-3xl">
          <div className="eyebrow">02 · Testing Every Candidate</div>
          <h1 className="text-3xl sm:text-4xl font-bold text-ink">Who Wrote It? — Suspect Inspector</h1>
          <p className="text-sm text-muted leading-relaxed">
            Could Sidney Rigdon, Solomon Spalding, Ethan Smith, Oliver Cowdery, or Joseph Smith have written the Book of Mormon?
            Click any name below to see their test scores and the exact everyday words that separate their writing from the book.
          </p>
        </div>
        <PipelineToggle pipeline={pipe} onChange={setPipe} />
      </header>

      {/* 3-Step Mini Reading Guide */}
      <section className="grid grid-cols-1 md:grid-cols-3 gap-3">
        {[
          ['1. Pick a suspect', 'Start with Sidney Rigdon or Solomon Spalding, then try Joseph Smith writing alone vs. dictating revelations.'],
          ['2. Check the distance & impostor test', 'Same-author pairs usually score under 0.44 on Style Distance and above 0.80 when tested against random impostors.'],
          ['3. Watch the word duel', 'Even without character names, real authors share unconscious function words (as, has, unto, ye, which). Big bars = big mismatch.'],
        ].map(([title, desc]) => (
          <div key={title} className="panel-inset p-3.5 space-y-1">
            <div className="font-mono text-[11px] font-semibold text-lab-cyan">{title}</div>
            <p className="text-xs text-muted leading-relaxed">{desc}</p>
          </div>
        ))}
      </section>

      {/* Interactive Suspect Pill Bar */}
      <section className="panel space-y-5">
        <div className="flex flex-wrap gap-2">
          {rows.map((r) => {
            const vm = VERDICT_META[r.verdict_band] ?? VERDICT_META.WEAK_OR_CONFOUNDED;
            const isSel = r.author_class === selected;
            return (
              <button
                key={r.author_class}
                type="button"
                onClick={() => setSelected(r.author_class)}
                className={`px-3 py-1.5 rounded-xl text-xs font-medium border transition-all flex items-center gap-2 ${
                  isSel
                    ? 'bg-lab-cyan/15 border-lab-cyan/50 text-ink shadow-[0_0_0_1px_rgba(34,211,238,0.2)]'
                    : 'bg-inset/60 border-borderline text-muted hover:text-ink hover:border-slate-500/50'
                }`}
              >
                <span className="w-2 h-2 rounded-full" style={{ backgroundColor: vm.color }} />
                <span>{CLASS_LABELS[r.author_class] ?? r.author_class}</span>
              </button>
            );
          })}
        </div>

        {/* Active Suspect Detail Strip + Monroe Signature Words Duel */}
        {activeRow && (
          <div className="grid grid-cols-1 xl:grid-cols-12 gap-5 pt-2 border-t border-borderline">
            <div className="xl:col-span-5 space-y-4">
              <div className="space-y-2">
                <span className={`badge ${activeVm.badgeClass}`}>{activeVm.label}</span>
                <h2 className="text-2xl font-semibold text-ink">{activeRow.display_label}</h2>
                <p className="text-xs text-muted leading-relaxed">{activeRow.evidence_rationale}</p>
              </div>

              <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5">
                <div className="panel-inset p-3">
                  <div className="kpi-label">Style Distance</div>
                  <div className="font-mono text-lg font-semibold text-ink mt-1">{fmtNum(activeRow.cosine_delta_mfw200, 3)}</div>
                  <div className="text-[10px] text-dim">Same author usually &lt; {fmtNum(yard.same_author_p95, 2)}</div>
                </div>
                <div className="panel-inset p-3">
                  <div className="kpi-label">Letter-Chunk Check</div>
                  <div className="font-mono text-lg font-semibold text-ink mt-1">{fmtNum(activeRow.cosine_delta_char4, 3)}</div>
                  <div className="text-[10px] text-dim">4-letter patterns (confirms word score)</div>
                </div>
                <div className="panel-inset p-3">
                  <div className="kpi-label">Impostor Test</div>
                  <div className="font-mono text-lg font-semibold text-lab-cyan mt-1">{fmtNum(activeRow.gi_score_with_pb, 2)} / 1</div>
                  <div className="text-[10px] text-dim">No Bible ctrl: {fmtNum(activeRow.gi_score_no_pb, 2)}</div>
                </div>
                <div className="panel-inset p-3">
                  <div className="kpi-label">Open-Set Match</div>
                  <div className="font-mono text-lg font-semibold text-ink mt-1">{fmtPct(activeRow.ensc_accept_rate, 1)}</div>
                  <div className="text-[10px] text-dim">% of chapters not flagged &ldquo;unknown&rdquo;</div>
                </div>
                <div className="panel-inset p-3">
                  <div className="kpi-label">Old &ldquo;Which&rdquo; Habit</div>
                  <div className="font-mono text-lg font-semibold text-ink mt-1">
                    {activeRow.personal_which_pct != null ? `${activeRow.personal_which_pct.toFixed(1)}%` : '—'}
                  </div>
                  <div className="text-[10px] text-dim">BoM uses {p8?.bom_personal_which_strict_pct}%</div>
                </div>
                <div className="panel-inset p-3">
                  <div className="kpi-label">Text Sample</div>
                  <div className="font-mono text-lg font-semibold text-ink mt-1">{(activeRow.word_count / 1000).toFixed(1)}k</div>
                  <div className="text-[10px] text-dim">{activeRow.n_docs} docs · {activeRow.n_chunks_2k} chunks</div>
                </div>
              </div>
              <div className="text-[11px] font-mono text-dim">
                Mean OOV: {(activeRow.mean_oov_rate * 100).toFixed(2)}% · Rare 4-gram overlap: {activeRow.rare_4gram_per10k ?? '—'}/10k · Fisher p(which vs BoM): {fmtPval(activeRow.personal_which_p_vs_bom)}
              </div>
            </div>

            <div className="xl:col-span-7 space-y-2">
              <div className="flex items-center justify-between">
                <div className="eyebrow">Signature Word Duel (Monroe Log-Odds)</div>
                <div className="text-[10px] font-mono text-dim">Character &amp; place names excluded</div>
              </div>
              <p className="text-xs text-muted leading-relaxed">
                <strong className="text-ink">How to read the word duel:</strong> We stripped out story names (like <em className="text-ink">Nephi</em> and <em className="text-ink">Zarahemla</em>) so we only compare writing habits.
                Words pointing <strong className="text-lab-rose">right (rose)</strong> are strongly overused by <strong className="text-ink">{CLASS_LABELS[selected]}</strong>;
                words pointing <strong className="text-lab-cyan">left (cyan)</strong> are strongly overused by the Book of Mormon.
              </p>
              <EChart option={sigOption} height={360} />
            </div>
          </div>
        )}
      </section>

      {/* Side-by-side: Cosine Delta vs Thresholds & GI Register-Confounding Collapse */}
      <section className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="panel space-y-3">
          <div>
            <div className="eyebrow">Style Distance · Top 200 Everyday Words</div>
            <h3 className="text-lg font-semibold text-ink mt-0.5">Distance vs. Real-World Author Benchmarks</h3>
            <p className="text-xs text-muted mt-1 leading-relaxed">
              <strong className="text-ink">What this shows:</strong> Two essays by the same author (Federalist Papers) usually land left of the green line (<span className="font-mono text-lab-emerald">{fmtNum(yard.same_author_p95)}</span>). Unrelated 19th-century novelists land near the red line (<span className="font-mono text-lab-rose">{fmtNum(yard.diff_author_oos_p50)}</span>). Shorter bars = closer match.
            </p>
          </div>
          <EChart option={distOption} height={340} />
        </div>

        <div className="panel space-y-3">
          <div>
            <div className="eyebrow">General Impostors Stress Test</div>
            <h3 className="text-lg font-semibold text-ink mt-0.5">Why Older Studies Got Fooled by Bible Style</h3>
            <p className="text-xs text-muted mt-1 leading-relaxed">
              <strong className="text-ink">What this shows:</strong> Slate bars compare suspects only to regular novels; <strong className="text-lab-cyan">cyan bars</strong> add Bible-style imitations to the lineup. When a bar shrinks, the test was picking up shared <em className="text-ink">biblical tone</em> rather than a true author match.
            </p>
          </div>
          <EChart option={giCompareOption} height={340} />
        </div>
      </section>

      {/* Interactive 2D PCA with Presets */}
      <section className="panel space-y-4">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-3">
          <div>
            <div className="eyebrow">Stylistic Map · A 2D Shadow of 200 Everyday Word Habits</div>
            <h3 className="text-xl font-semibold text-ink mt-0.5">Who actually clusters near the Book of Mormon?</h3>
            <p className="text-xs text-muted mt-1 leading-relaxed max-w-2xl">
              Each dot is a 2,000-word chunk. Texts that share similar word habits sit close together. Try the presets to see how <strong className="text-ink">Bible-style imitations</strong> and <strong className="text-ink">dictated D&amp;C</strong> sit much closer than Spalding, Rigdon, or Ethan Smith.
            </p>
          </div>
          <div className="flex flex-wrap gap-1.5">
            {(Object.keys(PRESET_GROUPS) as PcaPreset[]).map((k) => (
              <button
                key={k}
                type="button"
                onClick={() => setPreset(k)}
                className={`px-3 py-1.5 rounded-lg text-[11px] font-mono border transition-colors ${
                  preset === k
                    ? 'bg-lab-cyan/15 border-lab-cyan/40 text-lab-cyan'
                    : 'bg-inset border-borderline text-muted hover:text-ink'
                }`}
              >
                {PRESET_GROUPS[k].label}
              </button>
            ))}
          </div>
        </div>
        <EChart option={pcaOption} height={430} />
      </section>

      {/* Bayesian Prior Sensitivity Slider */}
      <section className="panel space-y-4">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div>
            <div className="eyebrow">Bayesian Prior Sensitivity · Why &ldquo;99% Probability&rdquo; Claims Mislead</div>
            <h3 className="text-xl font-semibold text-ink mt-0.5">What happens when we allow the real author to be &ldquo;Someone Else&rdquo;?</h3>
            <p className="text-xs text-muted mt-1 leading-relaxed max-w-2xl">
              Old &ldquo;forced-choice&rdquo; studies forced probabilities among a short suspect list to add up to 100% — guaranteeing a fake winner. Drag this slider to change how likely we think it is that the true author is missing from our suspect list.
            </p>
          </div>
          <div className="panel-inset px-4 py-2.5 flex items-center gap-4 min-w-[260px]">
            <label htmlFor="prior-slider" className="font-mono text-[11px] text-muted whitespace-nowrap">
              P(UNKNOWN) = <strong className="text-lab-violet">{activePrior ? (activePrior.prior_unknown * 100).toFixed(0) : 50}%</strong>
            </label>
            <input
              id="prior-slider"
              type="range"
              min={0}
              max={Math.max(0, bayesSweep.length - 1)}
              step={1}
              value={priorIdx}
              onChange={(e) => setPriorIdx(Number(e.target.value))}
              className="w-full accent-[#A78BFA]"
            />
          </div>
        </div>
        <EChart option={bayesOption} height={280} />
      </section>
    </div>
  );
}
