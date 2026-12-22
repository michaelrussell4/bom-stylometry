import React, { useMemo, useState } from 'react';
import EChart, { LAB_THEME } from './EChart';
import PipelineToggle from './PipelineToggle';
import { CLASS_LABELS, VERDICT_META, fmtNum, fmtPct, fmtPval } from './labMeta';
import exp08 from '../data/exp08_verdicts_voices_creative.json';
import exp05 from '../data/exp05_orthogonal_segmentation.json';
import exp06 from '../data/exp06_diachronic_dating.json';
import audit from '../data/phase1_corpus_audit.json';

type Pipe = 'raw' | 'controlled';

export default function BottomLineView() {
  const [pipe, setPipe] = useState<Pipe>('controlled');
  const [showAllCols, setShowAllCols] = useState<boolean>(false);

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
  const cowdery = byCls['cowdery'];
  const pb = byCls['pseudo_biblical'];
  const kjv = byCls['kjv_1769'];

  const jsDictVm = VERDICT_META[jsDict?.verdict_band] ?? VERDICT_META.WEAK_OR_CONFOUNDED;
  const bestTcpBin = exp6Best?.bom_earliest_ctrl?.best_bin?.replace('_', '–') ?? '1700–1719';
  const topDoc = top25[0];

  // Simple "How Close Is Each Suspect?" Distance Bar Chart
  const distanceBarOption = useMemo(() => {
    const sorted = rows
      .slice()
      .sort((a, b) => (a.cosine_delta_mfw200 ?? 9) - (b.cosine_delta_mfw200 ?? 9))
      .reverse();
    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 12 },
        formatter: (params: any) => {
          const r = sorted[params[0].dataIndex];
          const vm = VERDICT_META[r.verdict_band] ?? VERDICT_META.WEAK_OR_CONFOUNDED;
          return [
            `<div style="font-weight:600;color:#EEF2F7;margin-bottom:4px">${r.display_label}</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:${vm.color}">${vm.label}</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:#CBD5E1;margin-top:3px">Style Distance: ${fmtNum(r.cosine_delta_mfw200, 3)} (lower = more alike)</div>`,
            `<div style="font-size:11px;color:#94A3B8;margin-top:3px;max-width:260px;white-space:normal">${r.evidence_rationale}</div>`,
          ].join('');
        },
      },
      grid: { top: 34, right: 36, bottom: 34, left: 210 },
      xAxis: {
        type: 'value',
        min: 0,
        max: 1.4,
        name: '← More like the Book of Mormon          Style Distance (Cosine Delta)          Less alike →',
        nameLocation: 'middle',
        nameGap: 22,
        nameTextStyle: { color: LAB_THEME.dim, fontSize: 10, fontFamily: 'JetBrains Mono' },
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 },
        splitLine: { lineStyle: { color: LAB_THEME.grid } },
      },
      yAxis: {
        type: 'category',
        data: sorted.map((r) => CLASS_LABELS[r.author_class] ?? r.author_class),
        axisLabel: { color: '#E2E8F0', fontSize: 11.5 },
        axisLine: { lineStyle: { color: LAB_THEME.border } },
      },
      series: [
        {
          type: 'bar',
          barMaxWidth: 20,
          data: sorted.map((r) => ({
            value: r.cosine_delta_mfw200,
            itemStyle: {
              color: (VERDICT_META[r.verdict_band] ?? VERDICT_META.WEAK_OR_CONFOUNDED).color,
              borderRadius: [0, 5, 5, 0],
            },
          })),
          markLine: {
            symbol: 'none',
            label: {
              fontFamily: 'JetBrains Mono',
              fontSize: 9.5,
              color: '#EEF2F7',
              backgroundColor: '#0F172A',
              padding: [2, 5],
              borderRadius: 4,
              formatter: '{b}',
            },
            data: [
              {
                xAxis: yard.same_author_p95,
                name: 'Same Author Zone (< 0.44)',
                lineStyle: { color: LAB_THEME.emerald, type: 'dashed', width: 1.8 },
              },
              {
                xAxis: yard.diff_author_oos_p50,
                name: 'Unrelated 19c Novelist (1.05)',
                lineStyle: { color: LAB_THEME.rose, type: 'dashed', width: 1.8 },
              },
            ],
          },
        },
      ],
    };
  }, [rows, yard]);

  // 350-year Nearest-Neighbor Leaderboard Chart (Top 18)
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
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:#22D3EE;margin-top:3px">Style Distance: ${item.distance.toFixed(4)} (lower = closer)</div>`,
            item.rare_4gram_per10k != null
              ? `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:#A78BFA">Shared rare 4-word phrases / 10k: ${item.rare_4gram_per10k}</div>`
              : '',
          ].join('');
        },
      },
      grid: { top: 18, right: 32, bottom: 28, left: 260 },
      xAxis: {
        type: 'value',
        name: 'Style Distance to Skousen (lower = more alike)',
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
        <div className="space-y-2.5 max-w-3xl">
          <div className="eyebrow">01 · Plain-English Findings · Independent Stylometry Audit</div>
          <h1 className="text-3xl sm:text-4xl font-bold tracking-tight text-ink">
            What do the writing patterns actually tell us?
          </h1>
          <p className="text-sm sm:text-[15px] text-muted leading-relaxed">
            <strong className="text-ink font-medium">Stylometry</strong> measures unconscious word habits — tiny words like{' '}
            <em className="text-ink">of</em>, <em className="text-ink">unto</em>, <em className="text-ink">which</em>, and{' '}
            <em className="text-ink">therefore</em> — that act like a statistical fingerprint. We compared Royal Skousen&apos;s{' '}
            <em className="text-ink">Earliest Text</em> (2009) against{' '}
            <span className="font-mono text-ink">{audit.total_docs_included}</span> historical books, letters, and Bible-style imitations (
            <span className="font-mono text-ink">{(audit.total_words_included / 1e6).toFixed(2)}M</span> words), ignoring punctuation added by the 1830 printer and refusing to force a winner when the real author might not be on the list.
          </p>
        </div>
        <div className="flex flex-col items-start lg:items-end gap-2 shrink-0">
          <PipelineToggle pipeline={pipe} onChange={setPipe} />
          <a
            href={`${base}/reports/bom-stylometry-report.pdf`}
            download="BoM-Forensic-Stylometry-Report.pdf"
            className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-xl text-xs font-mono font-medium bg-lab-cyan/15 text-lab-cyan border border-lab-cyan/40 hover:bg-lab-cyan/25 transition-colors"
          >
            <span>Download Full PDF Report</span>
            <span className="text-[10px] opacity-80">8 pp. ↓</span>
          </a>
          <div className="text-[11px] text-dim max-w-[260px] lg:text-right leading-snug">
            {pipe === 'controlled'
              ? 'Default view: quoted King James Bible verses and "and it came to pass" are removed so they can’t skew the comparison.'
              : 'Raw view: includes quoted Bible verses and repeated formulas (punctuation still stripped).'}
          </div>
        </div>
      </header>

      {/* What You Can — and Cannot — Conclude */}
      <section className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div className="panel border-lab-emerald/30 bg-lab-emerald/[0.03] space-y-3">
          <div className="flex items-center justify-between gap-2">
            <span className="eyebrow text-lab-emerald">What the Data Clearly Shows</span>
            <span className="badge badge-emerald">SUPPORTED</span>
          </div>
          <ul className="space-y-2.5 text-[13px] text-muted leading-relaxed">
            <li className="flex gap-2.5">
              <span className="text-lab-emerald font-bold shrink-0">✓</span>
              <span>
                <strong className="text-ink">Popular 19th-century alternate suspects don&apos;t match.</strong>{' '}
                Solomon Spalding, Sidney Rigdon, Ethan Smith, Oliver Cowdery, and Parley P. Pratt all write about as differently from the Book of Mormon as an unrelated novelist does.
              </span>
            </li>
            <li className="flex gap-2.5">
              <span className="text-lab-emerald font-bold shrink-0">✓</span>
              <span>
                <strong className="text-ink">Biblical style drives a huge part of the signal.</strong>{' '}
                When you include 18th/19th-century Bible-style imitations (like <em className="text-ink">The Book of America</em> or <em className="text-ink">The Late War</em>), apparent matches to modern writers shrink dramatically.
              </span>
            </li>
            <li className="flex gap-2.5">
              <span className="text-lab-emerald font-bold shrink-0">✓</span>
              <span>
                <strong className="text-ink">Joseph Smith&apos;s own letters look very different from his dictated revelations.</strong>{' '}
                His handwritten sole-scribe letters sit far away, while early clerk-dictated revelations (D&amp;C 1–108) are the closest 19th-century text in the entire corpus.
              </span>
            </li>
            <li className="flex gap-2.5">
              <span className="text-lab-emerald font-bold shrink-0">✓</span>
              <span>
                <strong className="text-ink">Internal voices genuinely differ from each other.</strong>{' '}
                A model holding out one block at a time can guess whether a passage belongs to Nephi, Jacob, Alma, Mormon, Moroni, or God <span className="font-mono text-ink">{fmtPct(lobo.lobo_accuracy, 0)}</span> of the time (far above <span className="font-mono text-ink">{fmtPct(lobo.majority_chance_baseline, 0)}</span> guessing).
              </span>
            </li>
          </ul>
        </div>

        <div className="panel border-lab-amber/30 bg-lab-amber/[0.03] space-y-3">
          <div className="flex items-center justify-between gap-2">
            <span className="eyebrow text-lab-amber">What the Data Does NOT Prove</span>
            <span className="badge badge-amber">BE CAREFUL</span>
          </div>
          <ul className="space-y-2.5 text-[13px] text-muted leading-relaxed">
            <li className="flex gap-2.5">
              <span className="text-lab-amber font-bold shrink-0">!</span>
              <span>
                <strong className="text-ink">It doesn&apos;t prove multiple real-world authors wrote the book.</strong>{' '}
                Charles Dickens alone wrote two narrators in <em className="text-ink">Bleak House</em> that a computer separates <span className="font-mono text-ink">{fmtPct(yardLobo?.bleak_house_single_author_multivoice?.lobo_accuracy, 0)}</span> of the time — even more sharply than the Book of Mormon&apos;s internal voices.
              </span>
            </li>
            <li className="flex gap-2.5">
              <span className="text-lab-amber font-bold shrink-0">!</span>
              <span>
                <strong className="text-ink">D&amp;C&apos;s closeness doesn&apos;t prove solo authorship by Joseph Smith.</strong>{' '}
                Even his closest dictated class still sits outside typical same-author distances (<span className="font-mono text-ink">Δ={fmtNum(jsDict?.cosine_delta_mfw200, 2)}</span> vs. <span className="font-mono text-ink">&lt;{fmtNum(yard.same_author_p95, 2)}</span>) and shares scripture-style phrasing and the same scribes.
              </span>
            </li>
            <li className="flex gap-2.5">
              <span className="text-lab-amber font-bold shrink-0">!</span>
              <span>
                <strong className="text-ink">Older-sounding grammar doesn&apos;t prove a 1500s date.</strong>{' '}
                The book&apos;s overall phrasing fits 1700–1719 English best among historical texts — yet it fits 18th/19th-century Bible-style imitations even better. Conversely, its habit of calling people <code className="text-lab-amber">which</code> (<span className="font-mono text-ink">{bomWhich}%</span>) exceeds both the KJV and every imitation we tested, which remains genuinely unusual.
              </span>
            </li>
            <li className="flex gap-2.5">
              <span className="text-lab-amber font-bold shrink-0">!</span>
              <span>
                <strong className="text-ink">A computer can&apos;t test supernatural claims or hidden collaborators.</strong>{' '}
                Stylometry tests whether two texts share measurable writing habits — it cannot directly detect translation, inspiration, or an unrecorded author with no surviving sample.
              </span>
            </li>
          </ul>
        </div>
      </section>

      {/* 4 Plain-English Answer Cards */}
      <section className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
        {/* Card 1 */}
        <div className="panel border-lab-rose/25 flex flex-col justify-between space-y-3">
          <div className="space-y-2">
            <div className="flex items-center justify-between gap-2">
              <span className="kpi-label">Other 19c Theories</span>
              <span className="badge badge-rose">RULED OUT</span>
            </div>
            <h2 className="text-lg font-semibold text-ink leading-snug">
              Spalding, Rigdon &amp; Ethan Smith aren&apos;t plausible sole authors
            </h2>
            <p className="text-xs text-muted leading-relaxed">
              Every single one sits at roughly the same distance as an unrelated 19th-century novelist (~<span className="font-mono text-ink">{fmtNum(yard.diff_author_oos_p50, 2)}</span>), far beyond where two texts by the same writer normally land (<span className="font-mono text-lab-emerald">&lt;{fmtNum(yard.same_author_p95, 2)}</span>).
            </p>
          </div>
          <div className="pt-2 border-t border-borderline/60 flex items-center justify-between text-[11px] font-mono">
            <span className="text-dim">Rigdon {fmtNum(rigdon?.cosine_delta_mfw200, 2)} · Spald {fmtNum(spalding?.cosine_delta_mfw200, 2)} · Ethan {fmtNum(ethan?.cosine_delta_mfw200, 2)}</span>
          </div>
          <a href={`${base}/suspects`} className="text-[11px] font-mono text-lab-cyan hover:underline">
            See why each suspect misses →
          </a>
        </div>

        {/* Card 2 */}
        <div className="panel border-lab-cyan/25 flex flex-col justify-between space-y-3">
          <div className="space-y-2">
            <div className="flex items-center justify-between gap-2">
              <span className="kpi-label">Joseph Smith</span>
              <span className={`badge ${jsDictVm.badgeClass}`}>{jsDictVm.short}</span>
            </div>
            <h2 className="text-lg font-semibold text-ink leading-snug">
              Closest when dictating — far apart when writing alone
            </h2>
            <p className="text-xs text-muted leading-relaxed">
              His handwritten letters look unrelated (<span className="font-mono text-ink">Δ={fmtNum(jsHolo?.cosine_delta_mfw200, 2)}</span>), while clerk-dictated revelations (D&amp;C) are the closest 19th-century text (<span className="font-mono text-lab-cyan">Δ={fmtNum(jsDict?.cosine_delta_mfw200, 2)}</span>). Shared dictation style &amp; scribes explain why this signal is ambiguous.
            </p>
          </div>
          <div className="pt-2 border-t border-borderline/60 text-[11px] font-mono text-dim">
            Dictated GI={fmtNum(jsDict?.gi_score_with_pb, 2)} · Holograph GI={fmtNum(jsHolo?.gi_score_with_pb, 2)}
          </div>
          <a href={`${base}/suspects`} className="text-[11px] font-mono text-lab-cyan hover:underline">
            Compare writing vs. dictating →
          </a>
        </div>

        {/* Card 3 */}
        <div className="panel border-lab-violet/25 flex flex-col justify-between space-y-3">
          <div className="space-y-2">
            <div className="flex items-center justify-between gap-2">
              <span className="kpi-label">Internal Voices</span>
              <span className="badge badge-violet">REAL BUT MIXED</span>
            </div>
            <h2 className="text-lg font-semibold text-ink leading-snug">
              Distinct voices exist — but one novelist can fake them too
            </h2>
            <p className="text-xs text-muted leading-relaxed">
              Nephi, Jacob, Alma, Mormon, Moroni, and God are clearly distinguishable (<span className="font-mono text-lab-violet">{fmtPct(lobo.lobo_accuracy, 0)}</span> accuracy). Yet Dickens&apos;s two narrators in <em className="text-ink">Bleak House</em> score <span className="font-mono text-ink">{fmtPct(yardLobo?.bleak_house_single_author_multivoice?.lobo_accuracy, 0)}</span>, proving voice shifts alone aren&apos;t proof of multiple authors.
            </p>
          </div>
          <div className="pt-2 border-t border-borderline/60 text-[11px] font-mono text-dim">
            Chance {fmtPct(lobo.majority_chance_baseline, 0)} · Fed {fmtPct(exp5Bench?.federalist_multi_author?.silhouette != null ? yardLobo?.federalist_multi_author?.lobo_accuracy : null, 0)}
          </div>
          <a href={`${base}/voices`} className="text-[11px] font-mono text-lab-cyan hover:underline">
            Explore the 239-chapter strip →
          </a>
        </div>

        {/* Card 4 */}
        <div className="panel border-lab-amber/25 flex flex-col justify-between space-y-3">
          <div className="space-y-2">
            <div className="flex items-center justify-between gap-2">
              <span className="kpi-label">Old-English Mystery</span>
              <span className="badge badge-amber">TWO SIGNALS</span>
            </div>
            <h2 className="text-lg font-semibold text-ink leading-snug">
              Overall flow sounds biblical; one pronoun habit stands out
            </h2>
            <p className="text-xs text-muted leading-relaxed">
              Its 3-word phrasing resembles {bestTcpBin} English — and Bible imitations even more closely. Yet calling people <code className="text-lab-amber">which</code> (<span className="font-mono text-lab-amber">{bomWhich}%</span>) is far higher than both the King James Bible (<span className="font-mono text-ink">{kjv?.personal_which_pct ?? '—'}%</span>) and every imitation (<span className="font-mono text-ink">{pb?.personal_which_pct ?? '—'}%</span>).
            </p>
          </div>
          <div className="pt-2 border-t border-borderline/60 text-[11px] font-mono text-dim">
            Cowdery Δ={fmtNum(cowdery?.cosine_delta_mfw200, 2)} · Best TCP {bestTcpBin}
          </div>
          <a href={`${base}/voices#diachronic`} className="text-[11px] font-mono text-lab-cyan hover:underline">
            See the 1500–1855 timeline →
          </a>
        </div>
      </section>

      {/* Simple Visual: How Close Is Each Suspect? */}
      <section className="panel space-y-3">
        <div className="space-y-1">
          <div className="eyebrow">At a Glance · One Chart to Remember</div>
          <h2 className="text-xl sm:text-2xl font-semibold text-ink">
            How close is each suspect&apos;s writing style to the Book of Mormon?
          </h2>
          <p className="text-xs sm:text-[13px] text-muted leading-relaxed max-w-3xl">
            <strong className="text-ink">How to read this chart:</strong> Shorter bars mean a closer match in everyday word habits.
            To look like the <em className="text-ink">same writer</em>, a bar usually needs to fall left of the dashed green line (calibrated on the Federalist Papers, <span className="font-mono text-lab-emerald">0.44</span>).
            Notice that <strong className="text-ink">no suspect comes close to that green line</strong> — most sit near the dashed red line where totally unrelated 19th-century novelists land (<span className="font-mono text-lab-rose">1.05</span>).
          </p>
        </div>
        <EChart option={distanceBarOption} height={370} />
      </section>

      {/* Simplified Suspect Plausibility Scorecard */}
      <section className="panel space-y-4">
        <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-3">
          <div className="space-y-1">
            <div className="eyebrow">Side-by-Side Evidence Table</div>
            <h2 className="text-xl sm:text-2xl font-semibold text-ink">
              Suspect Plausibility Scorecard
            </h2>
            <p className="text-xs text-muted max-w-2xl leading-relaxed">
              Every candidate tested with the exact same yardsticks. Toggle full statistics if you want to inspect sample sizes, sub-word scores, and rare 4-word phrase overlap.
            </p>
          </div>
          <button
            type="button"
            onClick={() => setShowAllCols((v) => !v)}
            className="px-3 py-1.5 rounded-xl text-xs font-mono border border-borderline bg-inset hover:border-lab-cyan/50 text-ink transition-colors self-start sm:self-auto"
          >
            {showAllCols ? 'Show simplified view' : 'Show full statistical columns'}
          </button>
        </div>

        <div className="overflow-x-auto -mx-5 px-5">
          <table className={`w-full text-left border-collapse ${showAllCols ? 'min-w-[940px]' : 'min-w-[680px]'}`}>
            <thead>
              <tr className="border-b border-borderline text-[10px] font-mono uppercase tracking-[0.1em] text-dim">
                <th className="py-2.5 pr-3">Suspect / Reference</th>
                <th className="py-2.5 px-2">Verdict</th>
                <th className="py-2.5 px-2 text-right" title="Cosine Delta on top 200 words. Lower = more alike.">
                  Style Distance
                </th>
                <th className="py-2.5 px-2 text-right" title="General Impostors score with Bible-style controls included (0 to 1). Higher = stronger match.">
                  Impostor Test
                </th>
                <th className="py-2.5 px-2 text-right" title={`Share of human relative pronouns using "which" (BoM = ${bomWhich}%).`}>
                  Old &ldquo;Which&rdquo; Habit
                </th>
                {showAllCols && (
                  <>
                    <th className="py-2.5 px-2 text-right">Words</th>
                    <th className="py-2.5 px-2 text-right">Char-4 Δ</th>
                    <th className="py-2.5 px-2 text-right">GI (No PB)</th>
                    <th className="py-2.5 px-2 text-right">ENSC Acc.</th>
                    <th className="py-2.5 pl-2 text-right">4-gram/10k</th>
                  </>
                )}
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
                      <div className="text-[11px] text-dim mt-0.5 max-w-[340px] leading-snug">
                        {r.evidence_rationale}
                      </div>
                    </td>
                    <td className="py-3 px-2 align-top">
                      <span className={`badge ${vm.badgeClass}`}>{vm.short}</span>
                    </td>
                    <td className={`py-3 px-2 text-right font-mono text-xs font-semibold align-top tabular-nums ${dColor}`}>
                      <div>{fmtNum(r.cosine_delta_mfw200, 3)}</div>
                      <div className="text-[10px] font-normal text-dim">lower = closer</div>
                    </td>
                    <td className="py-3 px-2 text-right font-mono text-xs text-ink align-top tabular-nums">
                      <div>{fmtNum(r.gi_score_with_pb, 2)} / 1.00</div>
                      <div className="text-[10px] font-normal text-dim">with Bible ctrl</div>
                    </td>
                    <td className="py-3 px-2 text-right font-mono text-xs align-top tabular-nums">
                      <div className="text-ink">{r.personal_which_pct != null ? `${r.personal_which_pct.toFixed(1)}%` : '—'}</div>
                      <div className="text-[10px] text-dim">BoM={bomWhich}% (p={fmtPval(r.personal_which_p_vs_bom)})</div>
                    </td>
                    {showAllCols && (
                      <>
                        <td className="py-3 px-2 text-right font-mono text-xs text-muted align-top tabular-nums">
                          {r.word_count.toLocaleString()}
                        </td>
                        <td className="py-3 px-2 text-right font-mono text-xs text-muted align-top tabular-nums">
                          {fmtNum(r.cosine_delta_char4, 3)}
                        </td>
                        <td className="py-3 px-2 text-right font-mono text-xs text-muted align-top tabular-nums">
                          {fmtNum(r.gi_score_no_pb, 2)}
                        </td>
                        <td className="py-3 px-2 text-right font-mono text-xs text-muted align-top tabular-nums">
                          {fmtPct(r.ensc_accept_rate, 1)}
                        </td>
                        <td className="py-3 pl-2 text-right font-mono text-xs text-muted align-top tabular-nums">
                          {r.rare_4gram_per10k != null ? r.rare_4gram_per10k.toFixed(1) : '—'}
                        </td>
                      </>
                    )}
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        <div className="flex flex-wrap gap-x-5 gap-y-1.5 pt-2 border-t border-borderline text-[11px] text-muted">
          <span>
            <strong className="text-ink">Quick legend:</strong> <span className="text-lab-rose">RULED OUT</span> = fails both distance and impostor tests · <span className="text-lab-amber">STYLE OVERLAP</span> = shrinks when Bible-style imitations are added · <span className="text-lab-violet">WEAK / CONFOUNDED</span> = closest match, still ambiguous.
          </span>
        </div>
      </section>

      {/* 350-Year Historical Nearest-Neighbor Leaderboard */}
      <section className="panel space-y-4">
        <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-2">
          <div className="space-y-1 max-w-3xl">
            <div className="eyebrow">Blind Library Search · 1500–1863</div>
            <h2 className="text-xl sm:text-2xl font-semibold text-ink">
              Out of {histNN.n_documents_scored} historical texts, which ones feel most like it?
            </h2>
            <p className="text-xs sm:text-[13px] text-muted leading-relaxed">
              <strong className="text-ink">What this chart shows &amp; why it matters:</strong> We asked the computer to rank every individual document in our 350-year library by similarity to the Book of Mormon (with King James quotes stripped).
              The top hits are dominated by <strong className="text-lab-emerald">{topDoc?.readable_title ?? 'early D&C revelations'}</strong>, an 18th-century Bible imitation, Parley P. Pratt&apos;s scripture-heavy <em className="text-ink">Voice of Warning</em>, and the Old Testament prophets — showing that <strong className="text-ink">scripture-like style</strong> clusters tightly together across centuries.
            </p>
          </div>
          <div className="flex flex-wrap gap-2 text-[10px] font-mono shrink-0">
            <span className="inline-flex items-center gap-1.5 text-muted"><span className="w-2.5 h-2.5 rounded-sm bg-lab-amber" />KJV Bible</span>
            <span className="inline-flex items-center gap-1.5 text-muted"><span className="w-2.5 h-2.5 rounded-sm bg-lab-violet" />Bible Imitation</span>
            <span className="inline-flex items-center gap-1.5 text-muted"><span className="w-2.5 h-2.5 rounded-sm bg-lab-emerald" />JS Corpus</span>
            <span className="inline-flex items-center gap-1.5 text-muted"><span className="w-2.5 h-2.5 rounded-sm bg-lab-cyan" />1500–1799 Archive</span>
            <span className="inline-flex items-center gap-1.5 text-muted"><span className="w-2.5 h-2.5 rounded-sm bg-lab-rose" />19c Candidate</span>
          </div>
        </div>

        <EChart option={nnOption} height={470} />

        {/* Era Champions Strip */}
        <div className="space-y-2 pt-2 border-t border-borderline">
          <div className="text-[11px] font-mono text-dim uppercase tracking-wider">Closest single document from each 50-year era</div>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-2.5">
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
        </div>
      </section>
    </div>
  );
}
