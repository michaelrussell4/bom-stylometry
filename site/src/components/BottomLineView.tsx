import React, { useMemo, useState } from 'react';
import EChart, { LAB_THEME } from './EChart';
import PipelineToggle from './PipelineToggle';
import { CLASS_LABELS, VERDICT_META, fmtNum, fmtPct, fmtPval } from './labMeta';
import exp08 from '../data/exp08_verdicts_voices_creative.json';
import exp02 from '../data/exp02_personal_relatives.json';
import exp05 from '../data/exp05_orthogonal_segmentation.json';
import exp06 from '../data/exp06_diachronic_dating.json';
import audit from '../data/phase1_corpus_audit.json';

type Pipe = 'raw' | 'controlled';

export default function BottomLineView() {
  const [pipe, setPipe] = useState<Pipe>('controlled');
  const p8 = (exp08.primary_results as any)[pipe];
  const rows: any[] = p8?.suspect_plausibility_matrix ?? [];
  const yard = p8?.calibration_yardsticks ?? {};
  const histNN = (exp08.primary_results as any)?.historical_nearest_neighbors ?? {};
  const top25: any[] = histNN?.top_25 ?? [];
  const voices = p8?.voice_distinctness ?? {};
  const lobo = voices?.lobo_eval ?? {};
  const yardLobo = voices?.yardstick_lobo ?? {};
  const exp5Bench = (exp05.control_group_sanity_check as any) ?? {};
  const exp6Best = (exp06.control_group_sanity_check as any)?.best_tcp_bin_by_text ?? {};

  // Look up key suspect rows dynamically
  const byCls = useMemo(() => {
    const m: Record<string, any> = {};
    for (const r of rows) m[r.author_class] = r;
    return m;
  }, [rows]);

  const bomWhich = p8?.bom_personal_which_strict_pct ?? 0;
  const jsHolo = byCls['joseph_smith_holograph'];
  const jsDict = byCls['joseph_smith_dictated'];
  const rigdon = byCls['rigdon_early'];
  const spalding = byCls['spalding'];
  const ethan = byCls['ethan_smith'];
  const pb = byCls['pseudo_biblical'];
  const kjv = byCls['kjv_1769'];

  // 350-year Nearest-Neighbor Leaderboard Chart (Top 18 for crisp legibility)
  const nnOption = useMemo(() => {
    const slice = top25.slice(0, 18).slice().reverse();
    const colorForGroup = (g: string, cls: string) => {
      if (g === 'kjv_1769') return LAB_THEME.amber;
      if (g === 'pseudo_biblical') return LAB_THEME.violet;
      if (cls === 'joseph_smith_dictated' || cls === 'joseph_smith_holograph') return LAB_THEME.emerald;
      if (g === 'candidate_19c') return LAB_THEME.rose;
      if (g === 'diachronic_tcp') return LAB_THEME.cyan;
      return LAB_THEME.slate;
    };
    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 12 },
        formatter: (params: any) => {
          const item = slice[params[0].dataIndex];
          return [
            `<div style="font-weight:600;color:#EEF2F7;margin-bottom:4px">#${item.rank} · ${item.readable_title}</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:#94A3B8">Group: ${item.group} · ${item.word_count.toLocaleString()} words</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:#22D3EE;margin-top:3px">Cosine Delta: ${item.distance.toFixed(4)}</div>`,
            item.rare_4gram_per10k != null
              ? `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:#A78BFA">Rare 4-grams / 10k: ${item.rare_4gram_per10k}</div>`
              : '',
          ].join('');
        },
      },
      grid: { top: 18, right: 32, bottom: 28, left: 260 },
      xAxis: {
        type: 'value',
        name: 'Cosine Delta distance to Skousen (lower = closer)',
        nameLocation: 'middle',
        nameGap: 20,
        nameTextStyle: { color: LAB_THEME.dim, fontSize: 10, fontFamily: 'JetBrains Mono' },
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 },
        splitLine: { lineStyle: { color: LAB_THEME.grid } },
      },
      yAxis: {
        type: 'category',
        data: slice.map((d) => `#${d.rank} ${d.readable_title}`),
        axisLabel: { color: '#CBD5E1', fontSize: 11, width: 245, overflow: 'truncate' },
        axisLine: { lineStyle: { color: LAB_THEME.border } },
      },
      series: [
        {
          type: 'bar',
          data: slice.map((d) => ({
            value: d.distance,
            itemStyle: { color: colorForGroup(d.group, d.author_class), borderRadius: [0, 5, 5, 0] },
          })),
          barMaxWidth: 16,
        },
      ],
    };
  }, [top25]);

  const base = import.meta.env.BASE_URL?.replace(/\/$/, '') || '/bom-stylometry';

  return (
    <div className="space-y-8">
      {/* Hero Header */}
      <header className="flex flex-col lg:flex-row lg:items-end lg:justify-between gap-4 border-b border-borderline pb-6">
        <div className="space-y-2 max-w-3xl">
          <div className="eyebrow">Executive Findings · Open-Set Forensic Investigation</div>
          <h1 className="text-3xl sm:text-4xl font-bold tracking-tight text-ink">
            Who wrote the Book of Mormon?
          </h1>
          <p className="text-sm sm:text-[15px] text-muted leading-relaxed">
            An independent, reproducible stylometric audit of Royal Skousen&apos;s <em className="text-ink">Earliest Text</em> (2009)
            tested against <span className="font-mono text-ink">{audit.total_docs_included}</span> historical and control documents
            (<span className="font-mono text-ink">{(audit.total_words_included / 1e6).toFixed(2)}M</span> words). Every score below uses
            <strong className="text-ink font-medium"> zero punctuation features</strong> and <strong className="text-ink font-medium">strict open-set methods</strong> —
            never forced-choice attribution.
          </p>
        </div>
        <div className="flex flex-col items-start lg:items-end gap-2 shrink-0">
          <PipelineToggle pipeline={pipe} onChange={setPipe} />
          <div className="text-[11px] font-mono text-dim">
            {pipe === 'controlled' ? '1769 KJV + "it came to pass" masked' : 'Unmasked token stream (punct stripped)'}
          </div>
        </div>
      </header>

      {/* 4 Plain-English Answer Cards */}
      <section className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
        {/* Card 1: Spalding / Rigdon / Ethan Smith */}
        <div className="panel border-lab-rose/25 flex flex-col justify-between space-y-3">
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <span className="kpi-label">19c Alternative Theorists</span>
              <span className="badge badge-rose">IMPLAUSIBLE</span>
            </div>
            <h2 className="text-lg font-semibold text-ink leading-snug">
              Spalding, Rigdon &amp; Ethan Smith fail open-set tests
            </h2>
            <p className="text-xs text-muted leading-relaxed">
              Against calibrated Federalist same-author limits (<span className="font-mono text-ink">p95 Δ={fmtNum(yard.same_author_p95)}</span>),
              early Rigdon (<span className="font-mono text-lab-rose">Δ={fmtNum(rigdon?.cosine_delta_mfw200)}</span>, GI={fmtNum(rigdon?.gi_score_with_pb, 2)}),
              Spalding (<span className="font-mono text-lab-rose">Δ={fmtNum(spalding?.cosine_delta_mfw200)}</span>, GI={fmtNum(spalding?.gi_score_with_pb, 2)}),
              and Ethan Smith (<span className="font-mono text-lab-rose">Δ={fmtNum(ethan?.cosine_delta_mfw200)}</span>, GI={fmtNum(ethan?.gi_score_with_pb, 2)})
              all sit far outside sole-author proximity.
            </p>
          </div>
          <a href={`${base}/suspects`} className="text-[11px] font-mono text-lab-cyan hover:underline">
            Inspect culprit evidence →
          </a>
        </div>

        {/* Card 2: Joseph Smith Writing vs Dictating */}
        <div className="panel border-lab-cyan/25 flex flex-col justify-between space-y-3">
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <span className="kpi-label">Joseph Smith Split</span>
              <span className="badge badge-cyan">CONFOUNDED</span>
            </div>
            <h2 className="text-lg font-semibold text-ink leading-snug">
              Clerk-dictated D&amp;C is closest; solo holographs are not
            </h2>
            <p className="text-xs text-muted leading-relaxed">
              Verified sole-scribe JS holographs sit at <span className="font-mono text-ink">Δ={fmtNum(jsHolo?.cosine_delta_mfw200)}</span> (GI+PB={fmtNum(jsHolo?.gi_score_with_pb, 2)}).
              Clerk-dictated revelations sit much closer (<span className="font-mono text-lab-cyan">Δ={fmtNum(jsDict?.cosine_delta_mfw200)}</span>, GI+PB={fmtNum(jsDict?.gi_score_with_pb, 2)}) —
              consistent with <strong className="text-ink font-medium">shared dictation register</strong> rather than ordinary JS prose.
            </p>
          </div>
          <a href={`${base}/suspects`} className="text-[11px] font-mono text-lab-cyan hover:underline">
            Compare writing vs. dictating →
          </a>
        </div>

        {/* Card 3: Internal Voices */}
        <div className="panel border-lab-violet/25 flex flex-col justify-between space-y-3">
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <span className="kpi-label">Internal Authorship</span>
              <span className="badge badge-violet">REAL BUT MIXED</span>
            </div>
            <h2 className="text-lg font-semibold text-ink leading-snug">
              Voices separate sharply — but so does Dickens
            </h2>
            <p className="text-xs text-muted leading-relaxed">
              Leave-one-block-out accuracy across 6 BoM voices hits{' '}
              <span className="font-mono text-lab-violet">{fmtPct(lobo.lobo_accuracy)}</span> (chance {fmtPct(lobo.majority_chance_baseline)}).
              Yet single-author <em>Bleak House</em> achieves{' '}
              <span className="font-mono text-ink">{fmtPct(yardLobo?.bleak_house_single_author_multivoice?.lobo_accuracy)}</span> — so genre &amp; persona
              still confound pure multi-author claims.
            </p>
          </div>
          <a href={`${base}/voices`} className="text-[11px] font-mono text-lab-cyan hover:underline">
            Explore 239-chapter genome →
          </a>
        </div>

        {/* Card 4: Historical & Register Signal */}
        <div className="panel border-lab-amber/25 flex flex-col justify-between space-y-3">
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <span className="kpi-label">Archaic / Register Signal</span>
              <span className="badge badge-amber">DUAL SIGNAL</span>
            </div>
            <h2 className="text-lg font-semibold text-ink leading-snug">
              Pseudo-biblical wins LM; personal &ldquo;which&rdquo; stands alone
            </h2>
            <p className="text-xs text-muted leading-relaxed">
              On 3-gram perplexity, BoM best matches <span className="font-mono text-ink">1700–1719</span> among TCP bins — and matches
              <span className="text-lab-amber"> pseudo-biblical 1740–1863</span> even better. Yet BoM&apos;s strict personal{' '}
              <code className="text-lab-amber">which</code> (<span className="font-mono text-lab-amber">{bomWhich}%</span>) dwarfs
              pseudo-biblical (<span className="font-mono text-ink">{pb?.personal_which_pct ?? '—'}%</span>) and KJV (<span className="font-mono text-ink">{kjv?.personal_which_pct ?? '—'}%</span>).
            </p>
          </div>
          <a href={`${base}/voices#diachronic`} className="text-[11px] font-mono text-lab-cyan hover:underline">
            Inspect 1500–1855 curve →
          </a>
        </div>
      </section>

      {/* Suspect Plausibility Scorecard */}
      <section className="panel space-y-4">
        <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-2">
          <div>
            <div className="eyebrow">Multi-Test Verdict Matrix</div>
            <h2 className="text-xl sm:text-2xl font-semibold text-ink mt-0.5">
              Suspect Plausibility Scorecard
            </h2>
            <p className="text-xs text-muted mt-1">
              Calibrated against Federalist Papers held-out essays: same-author median{' '}
              <span className="font-mono text-ink">Δ={fmtNum(yard.same_author_p50)}</span>, p95{' '}
              <span className="font-mono text-lab-emerald">Δ={fmtNum(yard.same_author_p95)}</span>, unrelated 19c impostors median{' '}
              <span className="font-mono text-lab-rose">Δ={fmtNum(yard.diff_author_oos_p50)}</span>.
              BoM strict personal <code className="text-ink">which</code> = <span className="font-mono text-ink">{bomWhich}%</span> (n={p8?.bom_personal_which_strict_n}).
            </p>
          </div>
          <div className="text-[11px] font-mono text-dim">
            Lower Δ = closer · Higher GI = stronger match
          </div>
        </div>

        <div className="overflow-x-auto -mx-5 px-5">
          <table className="w-full text-left border-collapse min-w-[920px]">
            <thead>
              <tr className="border-b border-borderline text-[10px] font-mono uppercase tracking-[0.1em] text-dim">
                <th className="py-2.5 pr-3">Candidate / Baseline</th>
                <th className="py-2.5 px-2">Verdict</th>
                <th className="py-2.5 px-2 text-right">Words</th>
                <th className="py-2.5 px-2 text-right">MFW Δ</th>
                <th className="py-2.5 px-2 text-right">Char-4 Δ</th>
                <th className="py-2.5 px-2 text-right">GI (+PB)</th>
                <th className="py-2.5 px-2 text-right">GI (No PB)</th>
                <th className="py-2.5 px-2 text-right">ENSC Acc.</th>
                <th className="py-2.5 px-2 text-right">Pers. which</th>
                <th className="py-2.5 pl-2 text-right">4-gram/10k</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-borderline/60 text-[12.5px]">
              {rows.map((r) => {
                const vm = VERDICT_META[r.verdict_band] ?? VERDICT_META.WEAK_OR_CONFOUNDED;
                const dColor =
                  r.is_reference
                    ? 'text-muted'
                    : r.cosine_delta_mfw200 <= yard.same_author_p95
                      ? 'text-lab-emerald'
                      : r.cosine_delta_mfw200 <= yard.diff_author_similar_genre_p50 + 0.12
                        ? 'text-lab-amber'
                        : 'text-lab-rose';
                return (
                  <tr
                    key={r.author_class}
                    className={`hover:bg-white/[0.025] transition-colors ${r.is_reference ? 'bg-inset/30' : ''}`}
                  >
                    <td className="py-3 pr-3">
                      <div className="font-medium text-ink">{r.display_label}</div>
                      <div className="text-[11px] text-dim mt-0.5 max-w-[330px] leading-snug">
                        {r.evidence_rationale}
                      </div>
                    </td>
                    <td className="py-3 px-2 align-top">
                      <span className={`badge ${vm.badgeClass}`}>{vm.short}</span>
                    </td>
                    <td className="py-3 px-2 text-right font-mono text-xs text-muted align-top tabular-nums">
                      {r.word_count.toLocaleString()}
                    </td>
                    <td className={`py-3 px-2 text-right font-mono text-xs font-semibold align-top tabular-nums ${dColor}`}>
                      {fmtNum(r.cosine_delta_mfw200, 3)}
                    </td>
                    <td className="py-3 px-2 text-right font-mono text-xs text-muted align-top tabular-nums">
                      {fmtNum(r.cosine_delta_char4, 3)}
                    </td>
                    <td className="py-3 px-2 text-right font-mono text-xs text-ink align-top tabular-nums">
                      {fmtNum(r.gi_score_with_pb, 2)}
                    </td>
                    <td className="py-3 px-2 text-right font-mono text-xs text-muted align-top tabular-nums">
                      {fmtNum(r.gi_score_no_pb, 2)}
                    </td>
                    <td className="py-3 px-2 text-right font-mono text-xs text-muted align-top tabular-nums">
                      {fmtPct(r.ensc_accept_rate, 1)}
                    </td>
                    <td className="py-3 px-2 text-right font-mono text-xs align-top tabular-nums">
                      <div className="text-ink">{r.personal_which_pct != null ? `${r.personal_which_pct.toFixed(1)}%` : '—'}</div>
                      <div className="text-[10px] text-dim">p={fmtPval(r.personal_which_p_vs_bom)}</div>
                    </td>
                    <td className="py-3 pl-2 text-right font-mono text-xs text-muted align-top tabular-nums">
                      {r.rare_4gram_per10k != null ? r.rare_4gram_per10k.toFixed(1) : '—'}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        <div className="flex flex-wrap gap-x-5 gap-y-2 pt-2 border-t border-borderline text-[11px] text-muted">
          <span>
            <strong className="text-ink">Note on ENSC Acc.:</strong> Shows share of Skousen chunks accepted (not rejected as UNKNOWN) — Regime D for all suspects &amp; controls, Regime C for <code>joseph_smith_dictated</code>.
          </span>
          <span>
            <strong className="text-ink">Note on GI shift:</strong> Big drops from <em>GI (No PB)</em> → <em>GI (+PB)</em> expose pseudo-biblical register confounding.
          </span>
        </div>
      </section>

      {/* 350-Year Historical Nearest-Neighbor Leaderboard */}
      <section className="panel space-y-4">
        <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-2">
          <div>
            <div className="eyebrow">350-Year Blind Search · 1500–1863</div>
            <h2 className="text-xl sm:text-2xl font-semibold text-ink mt-0.5">
              Closest Individual Texts in the Entire {histNN.n_documents_scored}-Document Corpus
            </h2>
            <p className="text-xs text-muted mt-1">
              Every included text (&ge;1,500 words, excluding BoM editions) scored blind against Skousen&apos;s <em className="text-ink">Earliest Text</em> (Pipeline B, MFW-200 Würzburg Cosine Delta).
            </p>
          </div>
          <div className="flex flex-wrap gap-2 text-[10px] font-mono">
            <span className="inline-flex items-center gap-1.5 text-muted"><span className="w-2.5 h-2.5 rounded-sm bg-lab-amber" />KJV 1769</span>
            <span className="inline-flex items-center gap-1.5 text-muted"><span className="w-2.5 h-2.5 rounded-sm bg-lab-violet" />Pseudo-Biblical</span>
            <span className="inline-flex items-center gap-1.5 text-muted"><span className="w-2.5 h-2.5 rounded-sm bg-lab-emerald" />JS Corpus</span>
            <span className="inline-flex items-center gap-1.5 text-muted"><span className="w-2.5 h-2.5 rounded-sm bg-lab-cyan" />EEBO/ECCO/Evans TCP</span>
            <span className="inline-flex items-center gap-1.5 text-muted"><span className="w-2.5 h-2.5 rounded-sm bg-lab-rose" />19c Candidate</span>
          </div>
        </div>

        <EChart option={nnOption} height={470} />

        {/* Era Champions Strip */}
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-2.5 pt-2 border-t border-borderline">
          {(histNN?.closest_by_era ?? []).map((e: any) => (
            <div key={e.era} className="panel-inset p-3 space-y-1">
              <div className="text-[10px] font-mono text-lab-cyan uppercase tracking-wider">{e.era}</div>
              <div className="text-xs font-medium text-ink line-clamp-2 leading-snug" title={e.readable_title}>
                {e.readable_title}
              </div>
              <div className="text-[11px] font-mono text-muted">Δ = {e.distance.toFixed(3)}</div>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
