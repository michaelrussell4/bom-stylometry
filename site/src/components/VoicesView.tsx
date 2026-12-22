import React, { useMemo, useState } from 'react';
import EChart, { LAB_THEME } from './EChart';
import PipelineToggle from './PipelineToggle';
import { CLASS_LABELS, fmtNum, fmtPct, fmtPval } from './labMeta';
import exp05 from '../data/exp05_orthogonal_segmentation.json';
import exp06 from '../data/exp06_diachronic_dating.json';
import exp08 from '../data/exp08_verdicts_voices_creative.json';

type Pipe = 'raw' | 'controlled';
type GenomeOrder = 'dictation' | 'canonical';
type GenomeMetric = 'therefore_balance' | 'kjv_pct' | 'dist_js_dictated' | 'dist_pseudo_biblical' | 'dist_spalding' | 'pc1';

const METRIC_META: Record<GenomeMetric, { label: string; desc: string; min?: number; max?: number; colors: string[] }> = {
  therefore_balance: {
    label: 'therefore vs. wherefore',
    desc: '0 = all wherefore (amber) · 1 = all therefore (cyan)',
    min: 0,
    max: 1,
    colors: ['#F59E0B', '#334155', '#22D3EE'],
  },
  kjv_pct: {
    label: 'KJV Quoted %',
    desc: 'Share of chapter words aligned to 1769 Blayney KJV',
    min: 0,
    max: 90,
    colors: ['#1E293B', '#A78BFA', '#F43F5E'],
  },
  dist_js_dictated: {
    label: 'Δ to JS Dictated',
    desc: 'Lower (emerald) = closer to clerk-dictated D&C',
    min: 0.25,
    max: 1.05,
    colors: ['#10B981', '#1E293B', '#F43F5E'],
  },
  dist_pseudo_biblical: {
    label: 'Δ to Pseudo-Biblical',
    desc: 'Lower (violet) = closer to 18c/19c biblical pastiche',
    min: 0.25,
    max: 1.05,
    colors: ['#A78BFA', '#1E293B', '#F59E0B'],
  },
  dist_spalding: {
    label: 'Δ to Spalding',
    desc: 'Lower = closer to Oberlin Manuscript (1812)',
    min: 0.5,
    max: 1.25,
    colors: ['#10B981', '#334155', '#F43F5E'],
  },
  pc1: {
    label: 'Stylistic PC1',
    desc: 'Primary MFW-150 variance axis across all 239 chapters',
    colors: ['#F59E0B', '#1E293B', '#22D3EE'],
  },
};

export default function VoicesView() {
  const [pipe, setPipe] = useState<Pipe>('controlled');
  const [order, setOrder] = useState<GenomeOrder>('dictation');
  const [metric, setMetric] = useState<GenomeMetric>('therefore_balance');
  const [selectedVoice, setSelectedVoice] = useState<string>('Nephi');
  const [passageId, setPassageId] = useState<string>('alma_54_61');

  const p8 = (exp08.primary_results as any)[pipe];
  const p5 = (exp05.primary_results as any)[pipe];
  const genomeRaw: any[] = p8?.genome_strip_239 ?? [];
  const vd = p8?.voice_distinctness ?? {};
  const voicesList: string[] = vd?.voices ?? [];
  const lobo = vd?.lobo_eval ?? {};
  const yardLobo = vd?.yardstick_lobo ?? {};
  const sigVoices = p8?.signature_words_voices ?? {};
  const passages: any[] = p8?.iconic_passages ?? [];
  const activePassage = passages.find((p) => p.id === passageId) ?? passages[0];

  // Sorted 239 chapters for Genome Strip
  const genomeSorted = useMemo(() => {
    const key = order === 'dictation' ? 'chapter_index_dictation' : 'chapter_index_canonical';
    return genomeRaw.slice().sort((a, b) => a[key] - b[key]);
  }, [genomeRaw, order]);

  // Flagship 239-Chapter Stylometric Genome Ribbon
  const genomeOption = useMemo(() => {
    const mm = METRIC_META[metric];
    const data = genomeSorted.map((c, idx) => [idx, 0, c[metric] ?? null]);
    const validVals = data.map((d) => d[2]).filter((v): v is number => v !== null);
    const vMin = mm.min ?? (validVals.length ? Math.min(...validVals) : 0);
    const vMax = mm.max ?? (validVals.length ? Math.max(...validVals) : 1);

    return {
      tooltip: {
        trigger: 'item',
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 11.5 },
        formatter: (params: any) => {
          const ch = genomeSorted[params.data[0]];
          if (!ch) return '';
          return [
            `<div style="font-weight:600;color:#22D3EE;margin-bottom:3px">${ch.label}</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:10px;color:#94A3B8">Narrator: ${ch.claimed_narrator} · Genre: ${ch.genre}</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:10px;color:#94A3B8">Window: ${ch.dictation_window}</div>`,
            `<div style="margin-top:4px;font-family:JetBrains Mono,monospace;font-size:10.5px;color:#EEF2F7">` +
              `therefore/(th+wh): ${ch.therefore_balance != null ? (ch.therefore_balance * 100).toFixed(0) + '%' : '—'} (${ch.therefore_count}/${ch.wherefore_count})<br/>` +
              `KJV %: ${ch.kjv_pct}% · Words: ${ch.raw_words.toLocaleString()}<br/>` +
              `Δ JS Dict: ${ch.dist_js_dictated} · Δ PB: ${ch.dist_pseudo_biblical} · Δ Spald: ${ch.dist_spalding}</div>`,
          ].join('');
        },
      },
      grid: { top: 14, right: 20, bottom: 52, left: 20 },
      xAxis: {
        type: 'category',
        data: genomeSorted.map((c) => c.label),
        axisLabel: {
          color: LAB_THEME.dim,
          fontSize: 9,
          fontFamily: 'JetBrains Mono',
          interval: 19,
          rotate: 22,
        },
        axisTick: { show: false },
        axisLine: { lineStyle: { color: LAB_THEME.border } },
      },
      yAxis: { type: 'category', data: [''], show: false },
      visualMap: {
        min: vMin,
        max: vMax,
        calculable: false,
        orient: 'horizontal',
        left: 'center',
        top: 68,
        itemWidth: 12,
        itemHeight: 160,
        show: false,
        inRange: { color: mm.colors },
      },
      series: [
        {
          type: 'heatmap',
          data,
          itemStyle: { borderWidth: 0 },
          emphasis: { itemStyle: { borderColor: '#EEF2F7', borderWidth: 1.5 } },
        },
      ],
    };
  }, [genomeSorted, metric]);

  // Companion Line Trend beneath Genome Strip for super clear visual reading!
  const genomeLineOption = useMemo(() => {
    const mm = METRIC_META[metric];
    // Find book transition markers
    const marks: any[] = [];
    let prevBook = '';
    genomeSorted.forEach((c, i) => {
      if (c.book !== prevBook) {
        if (i > 0) marks.push({ xAxis: i, name: c.book });
        prevBook = c.book;
      }
    });
    return {
      tooltip: {
        trigger: 'axis',
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 11 },
      },
      grid: { top: 20, right: 20, bottom: 24, left: 48 },
      xAxis: {
        type: 'category',
        data: genomeSorted.map((c) => c.label),
        axisLabel: { show: false },
        axisLine: { lineStyle: { color: LAB_THEME.border } },
        axisTick: { show: false },
      },
      yAxis: {
        type: 'value',
        scale: metric === 'pc1',
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 },
        splitLine: { lineStyle: { color: LAB_THEME.grid } },
      },
      series: [
        {
          name: mm.label,
          type: 'line',
          data: genomeSorted.map((c) => c[metric] ?? null),
          smooth: 0.25,
          showSymbol: false,
          lineStyle: { color: LAB_THEME.cyan, width: 1.7 },
          areaStyle: { color: 'rgba(34, 211, 238, 0.08)' },
          markLine: {
            silent: true,
            symbol: 'none',
            label: { show: false },
            lineStyle: { color: 'rgba(139, 153, 176, 0.22)', type: 'dashed', width: 1 },
            data: marks.map((m) => ({ xAxis: m.xAxis })),
          },
        },
      ],
    };
  }, [genomeSorted, metric]);

  // 6x6 Voice Distinctness Pairwise Heatmap (Cosine Delta)
  const distHeatmapOption = useMemo(() => {
    const mat: number[][] = vd?.pairwise_cosine_delta ?? [];
    const r2Mat: number[][] = vd?.pairwise_permanova_r2 ?? [];
    const pMat: number[][] = vd?.pairwise_permanova_p ?? [];
    const cells: any[] = [];
    mat.forEach((row, i) => {
      row.forEach((val, j) => {
        cells.push([j, i, val]);
      });
    });
    return {
      tooltip: {
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 11.5 },
        formatter: (params: any) => {
          const [j, i, val] = params.data;
          if (i === j) return `<b>${voicesList[i]}</b> (self)`;
          return [
            `<div style="font-weight:600;color:#22D3EE">${voicesList[i]} vs. ${voicesList[j]}</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px;margin-top:3px">Cosine Delta: ${val.toFixed(3)}</div>`,
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px">PERMANOVA R²: ${(r2Mat[i]?.[j] ?? 0).toFixed(3)} (p=${pMat[i]?.[j] ?? 1})</div>`,
          ].join('');
        },
      },
      grid: { top: 14, right: 20, bottom: 48, left: 72 },
      xAxis: { type: 'category', data: voicesList, axisLabel: { color: '#CBD5E1', fontSize: 11 } },
      yAxis: { type: 'category', data: voicesList, axisLabel: { color: '#CBD5E1', fontSize: 11 } },
      visualMap: {
        min: 0,
        max: 1.4,
        show: false,
        inRange: { color: ['#0F172A', '#1E3A5F', '#22D3EE', '#A78BFA', '#F43F5E'] },
      },
      series: [
        {
          type: 'heatmap',
          data: cells,
          label: {
            show: true,
            color: '#EEF2F7',
            fontFamily: 'JetBrains Mono',
            fontSize: 10,
            formatter: (params: any) => (params.data[0] === params.data[1] ? '—' : params.data[2].toFixed(2)),
          },
          itemStyle: { borderColor: '#0B0F17', borderWidth: 2 },
        },
      ],
    };
  }, [vd, voicesList]);

  // 6x6 LOBO Confusion Matrix
  const loboMatrixOption = useMemo(() => {
    const cm: number[][] = lobo?.confusion_matrix ?? [];
    const cls: string[] = lobo?.classes ?? [];
    const cells: any[] = [];
    cm.forEach((row, i) => {
      const rSum = row.reduce((a, b) => a + b, 0) || 1;
      row.forEach((cnt, j) => {
        cells.push([j, i, Number((cnt / rSum).toFixed(3)), cnt, rSum]);
      });
    });
    return {
      tooltip: {
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 11.5 },
        formatter: (params: any) => {
          const [j, i, pct, cnt, tot] = params.data;
          return `<div>True: <b>${cls[i]}</b> → Predicted: <b>${cls[j]}</b></div>` +
            `<div style="font-family:JetBrains Mono,monospace;font-size:11px;color:#10B981">${cnt}/${tot} blocks (${(pct * 100).toFixed(1)}%)</div>`;
        },
      },
      grid: { top: 14, right: 20, bottom: 48, left: 72 },
      xAxis: { type: 'category', data: cls, name: 'Predicted', nameLocation: 'middle', nameGap: 30, nameTextStyle: { color: LAB_THEME.dim, fontSize: 10 }, axisLabel: { color: '#CBD5E1', fontSize: 11 } },
      yAxis: { type: 'category', data: cls, name: 'True', nameLocation: 'middle', nameGap: 54, nameTextStyle: { color: LAB_THEME.dim, fontSize: 10 }, axisLabel: { color: '#CBD5E1', fontSize: 11 } },
      visualMap: { min: 0, max: 1, dimension: 2, show: false, inRange: { color: ['#121826', '#0E7490', '#10B981'] } },
      series: [
        {
          type: 'heatmap',
          data: cells,
          label: {
            show: true,
            color: '#EEF2F7',
            fontFamily: 'JetBrains Mono',
            fontSize: 10,
            formatter: (params: any) => (params.data[3] > 0 ? `${params.data[3]}` : ''),
          },
          itemStyle: { borderColor: '#0B0F17', borderWidth: 2 },
        },
      ],
    };
  }, [lobo]);

  // Calibration Yardstick Comparison
  const yardstickOption = useMemo(() => {
    const e5b = (exp05.control_group_sanity_check as any) ?? {};
    const rows = [
      { label: 'BoM 6 Voices', acc: lobo?.lobo_accuracy ?? 0, sil: vd?.silhouette ?? 0, color: LAB_THEME.cyan },
      { label: 'Federalist (3 Authors)', acc: yardLobo?.federalist_multi_author?.lobo_accuracy ?? 0, sil: e5b?.federalist_multi_author?.silhouette ?? 0, color: LAB_THEME.emerald },
      { label: 'Dickens Bleak House (1 Author, 2 Narr.)', acc: yardLobo?.bleak_house_single_author_multivoice?.lobo_accuracy ?? 0, sil: e5b?.bleak_house_single_author_multivoice?.silhouette ?? 0, color: LAB_THEME.amber },
      { label: 'Twain Archaic vs. Modern (1 Author)', acc: yardLobo?.twain_single_author_archaic_shift?.lobo_accuracy ?? 0, sil: e5b?.twain_single_author_archaic_shift?.silhouette ?? 0, color: LAB_THEME.violet },
    ];
    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 12 },
      },
      legend: { top: 0, textStyle: { color: LAB_THEME.muted, fontSize: 11 } },
      grid: { top: 34, right: 24, bottom: 38, left: 220 },
      xAxis: { type: 'value', min: 0, max: 1, axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 }, splitLine: { lineStyle: { color: LAB_THEME.grid } } },
      yAxis: { type: 'category', data: rows.map((r) => r.label), axisLabel: { color: '#CBD5E1', fontSize: 11 } },
      series: [
        { name: 'LOBO Accuracy', type: 'bar', data: rows.map((r) => r.acc), itemStyle: { color: LAB_THEME.cyan, borderRadius: [0, 4, 4, 0] }, barMaxWidth: 16 },
        { name: 'Silhouette Score', type: 'bar', data: rows.map((r) => r.sil), itemStyle: { color: LAB_THEME.violet, borderRadius: [0, 4, 4, 0] }, barMaxWidth: 16 },
      ],
    };
  }, [lobo, vd, yardLobo]);

  // Voice Signature Words Diverging Bar
  const voiceSigOption = useMemo(() => {
    const entry = sigVoices[selectedVoice] ?? { overused_in_a: [], underused_in_a: [] };
    const over: any[] = (entry.overused_in_a ?? []).slice(0, 7);
    const under: any[] = (entry.underused_in_a ?? []).slice(0, 7);
    const combined = [...under.slice().reverse(), ...over];
    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 11.5 },
      },
      grid: { top: 18, right: 28, bottom: 26, left: 100 },
      xAxis: {
        type: 'value',
        name: `← Rest of BoM   |   Monroe z   |   More ${selectedVoice} →`,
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
      },
      series: [
        {
          type: 'bar',
          data: combined.map((d) => ({
            value: d.z_score,
            itemStyle: { color: d.z_score > 0 ? LAB_THEME.emerald : '#475569', borderRadius: d.z_score > 0 ? [0, 4, 4, 0] : [4, 0, 0, 4] },
          })),
          barMaxWidth: 16,
        },
      ],
    };
  }, [sigVoices, selectedVoice]);

  // Diachronic LM Perplexity Curve (1500-1855)
  const pplOption = useMemo(() => {
    const curveObj: Record<string, any> = (exp06.primary_results as any)?.perplexity_curve ?? {};
    const bins = Object.keys(curveObj);
    const seriesMap: Record<string, { name: string; color: string; dashed?: boolean }> = {
      bom_earliest_ctrl: { name: 'BoM (KJV Masked)', color: LAB_THEME.cyan },
      kjv_1769_control: { name: '1769 Blayney KJV', color: LAB_THEME.amber },
      pseudo_biblical_sample: { name: 'Pseudo-Biblical Controls', color: LAB_THEME.violet, dashed: true },
      js_holograph: { name: 'JS Holographs', color: LAB_THEME.emerald, dashed: true },
      prose_19c_control: { name: '19c Novelists/Prose', color: LAB_THEME.rose, dashed: true },
    };
    const series = Object.entries(seriesMap).map(([k, meta]) => ({
      name: meta.name,
      type: 'line',
      data: bins.map((b) => curveObj[b]?.perplexities?.[k]?.mean ?? null),
      smooth: 0.25,
      symbolSize: 5,
      lineStyle: { color: meta.color, width: 2, type: meta.dashed ? 'dashed' : 'solid' },
      itemStyle: { color: meta.color },
    }));
    const fmtBin = (b: string) =>
      b === 'pseudo_biblical_1740_1863'
        ? 'Pseudo-Bib'
        : b === '1800_1855_prose'
          ? '1800–55 Prose'
          : b.replace('_', '–');
    return {
      tooltip: {
        trigger: 'axis',
        backgroundColor: '#0F172A',
        borderColor: '#334155',
        textStyle: { color: '#EEF2F7', fontSize: 11.5 },
      },
      legend: { top: 0, textStyle: { color: LAB_THEME.muted, fontSize: 11 } },
      grid: { top: 38, right: 24, bottom: 56, left: 56 },
      xAxis: {
        type: 'category',
        data: bins.map(fmtBin),
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 9.5, rotate: 30 },
      },
      yAxis: {
        type: 'log',
        name: 'Perplexity (log, lower = better fit)',
        nameTextStyle: { color: LAB_THEME.dim, fontSize: 10, fontFamily: 'JetBrains Mono' },
        axisLabel: { color: LAB_THEME.muted, fontFamily: 'JetBrains Mono', fontSize: 10 },
        splitLine: { lineStyle: { color: LAB_THEME.grid } },
      },
      series,
    };
  }, []);

  const uniqueR2 = p5?.unique_partial_r2_mfw150 ?? {};
  const mormonDrift = p5?.within_mormon_dictation_drift ?? {};

  return (
    <div className="space-y-8">
      <header className="flex flex-col lg:flex-row lg:items-end lg:justify-between gap-4 border-b border-borderline pb-6">
        <div className="space-y-2 max-w-3xl">
          <div className="eyebrow">03 · Inside the Text</div>
          <h1 className="text-3xl sm:text-4xl font-bold text-ink">One Author or Many? — Voices Inside the Book</h1>
          <p className="text-sm text-muted leading-relaxed">
            Do Nephi, Jacob, Alma, Mormon, Moroni, and God actually write differently — and does the style shift with the story&apos;s <strong className="text-ink">claimed narrator</strong> or with <strong className="text-ink">when Joseph Smith dictated it in 1829</strong>?
          </p>
        </div>
        <PipelineToggle pipeline={pipe} onChange={setPipe} />
      </header>

      {/* Flagship 239-Chapter Stylometric Genome Strip */}
      <section className="panel space-y-4">
        <div className="flex flex-col xl:flex-row xl:items-center justify-between gap-3">
          <div>
            <div className="eyebrow">Flagship Visualization · All 239 Chapters Side by Side</div>
            <h2 className="text-xl sm:text-2xl font-semibold text-ink mt-0.5">
              Stylometric Genome Strip
            </h2>
            <p className="text-xs text-muted mt-1 leading-relaxed max-w-3xl">
              <strong className="text-ink">What to look for:</strong> Every vertical stripe is one chapter. Keep <strong>therefore vs. wherefore</strong> selected and switch between <strong>1829 Dictation Order</strong> (starting at Mosiah) and <strong>Canonical Order</strong> (starting at 1 Nephi).
              Watch the sudden jump from <span className="text-lab-cyan font-medium">cyan (therefore)</span> to <span className="text-lab-amber font-medium">amber (wherefore)</span> right where the Small Plates begin — a break that matches <em>both</em> the 1829 dictation sequence and the book&apos;s claimed change in ancient plates.
            </p>
          </div>
          <div className="flex flex-wrap gap-2">
            <div className="inline-flex bg-inset border border-borderline rounded-xl p-1 text-[11px] font-mono">
              <button
                type="button"
                onClick={() => setOrder('dictation')}
                className={`px-2.5 py-1 rounded-lg transition-colors ${order === 'dictation' ? 'bg-lab-cyan/15 text-lab-cyan border border-lab-cyan/40' : 'text-muted hover:text-ink border border-transparent'}`}
              >
                1829 Dictation Order
              </button>
              <button
                type="button"
                onClick={() => setOrder('canonical')}
                className={`px-2.5 py-1 rounded-lg transition-colors ${order === 'canonical' ? 'bg-lab-violet/15 text-lab-violet border border-lab-violet/40' : 'text-muted hover:text-ink border border-transparent'}`}
              >
                Canonical Order
              </button>
            </div>
          </div>
        </div>

        <div className="flex flex-wrap gap-1.5">
          {(Object.keys(METRIC_META) as GenomeMetric[]).map((m) => (
            <button
              key={m}
              type="button"
              onClick={() => setMetric(m)}
              className={`px-2.5 py-1 rounded-lg text-[11px] font-mono border transition-colors ${
                metric === m
                  ? 'bg-lab-cyan/15 border-lab-cyan/40 text-lab-cyan'
                  : 'bg-inset/70 border-borderline text-muted hover:text-ink'
              }`}
            >
              {METRIC_META[m].label}
            </button>
          ))}
        </div>

        <div className="space-y-1">
          <EChart option={genomeOption} height={115} />
          <EChart option={genomeLineOption} height={160} />
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-2 border-t border-borderline">
          <div className="panel-inset p-3">
            <div className="kpi-label">Narrator Partial R²</div>
            <div className="font-mono text-lg font-semibold text-lab-cyan">{fmtNum(uniqueR2.narrator_given_window_and_genre, 3)}</div>
            <div className="text-[10px] text-dim">Controlling window &amp; genre</div>
          </div>
          <div className="panel-inset p-3">
            <div className="kpi-label">Dictation Window R²</div>
            <div className="font-mono text-lg font-semibold text-lab-amber">{fmtNum(uniqueR2.window_given_narrator_and_genre, 3)}</div>
            <div className="text-[10px] text-dim">Controlling narrator &amp; genre</div>
          </div>
          <div className="panel-inset p-3">
            <div className="kpi-label">Genre Partial R²</div>
            <div className="font-mono text-lg font-semibold text-lab-violet">{fmtNum(uniqueR2.genre_given_narrator_and_window, 3)}</div>
            <div className="text-[10px] text-dim">Controlling narrator &amp; window</div>
          </div>
          <div className="panel-inset p-3">
            <div className="kpi-label">Within-Mormon Drift</div>
            <div className="font-mono text-lg font-semibold text-lab-rose">{fmtNum(mormonDrift.r2, 3)}</div>
            <div className="text-[10px] text-dim">Across W1–W4 (p={fmtPval(mormonDrift.p)})</div>
          </div>
        </div>
      </section>

      {/* 6x6 Voice Distinctness Matrix & LOBO Confusion Matrix */}
      <section className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="panel space-y-3">
          <div>
            <div className="eyebrow">Pairwise Comparison</div>
            <h3 className="text-lg font-semibold text-ink mt-0.5">6×6 Voice Distinctness Matrix</h3>
            <p className="text-xs text-muted mt-1 leading-relaxed">
              <strong className="text-ink">What this shows:</strong> Darker cells mean two voices sound alike; bright violet/rose cells mean they use noticeably different word habits. Hover any cell for exact statistics.
            </p>
          </div>
          <EChart option={distHeatmapOption} height={350} />
        </div>

        <div className="panel space-y-3">
          <div>
            <div className="eyebrow">Blind Guessing Test (Leave-One-Block-Out)</div>
            <h3 className="text-lg font-semibold text-ink mt-0.5">
              Can a Computer Tell the Voices Apart? · {fmtPct(lobo.lobo_accuracy)} Right
            </h3>
            <p className="text-xs text-muted mt-1 leading-relaxed">
              <strong className="text-ink">What this shows:</strong> We hid one ~1,600-word passage at a time and asked the model who spoke it. Bright squares along the diagonal mean correct guesses — beating random majority-class guessing (<span className="font-mono text-ink">{fmtPct(lobo.majority_chance_baseline)}</span>) by roughly 2× across {lobo.n_blocks} blocks.
            </p>
          </div>
          <EChart option={loboMatrixOption} height={350} />
        </div>
      </section>

      {/* Calibration Yardstick + Voice Signature Words Duel */}
      <section className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="panel space-y-3">
          <div>
            <div className="eyebrow">Crucial Reality Check</div>
            <h3 className="text-lg font-semibold text-ink mt-0.5">Why Separate Voices Don&apos;t Automatically Prove Multiple Authors</h3>
            <p className="text-xs text-muted mt-1 leading-relaxed">
              <strong className="text-ink">What this shows:</strong> Before drawing conclusions, we ran the exact same test on books where we <em>know</em> the answer. One author switching narrators (Dickens&apos;s <em className="text-ink">Bleak House</em>) scores <strong className="text-lab-cyan">even higher</strong> than the Book of Mormon — so distinct voices are consistent with multiple authors <em>or</em> a single writer shifting style/genre.
            </p>
          </div>
          <EChart option={yardstickOption} height={300} />
        </div>

        <div className="panel space-y-3">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <div>
              <div className="eyebrow">Favorite Words by Narrator</div>
              <h3 className="text-lg font-semibold text-ink mt-0.5">What words define {selectedVoice}&apos;s voice?</h3>
            </div>
            <div className="flex flex-wrap gap-1">
              {voicesList.map((vn) => (
                <button
                  key={vn}
                  type="button"
                  onClick={() => setSelectedVoice(vn)}
                  className={`px-2 py-1 rounded-md text-[11px] font-mono border transition-colors ${
                    selectedVoice === vn
                      ? 'bg-lab-emerald/15 border-lab-emerald/40 text-lab-emerald'
                      : 'bg-inset border-borderline text-muted hover:text-ink'
                  }`}
                >
                  {vn}
                </button>
              ))}
            </div>
          </div>
          <EChart option={voiceSigOption} height={290} />
        </div>
      </section>

      {/* Iconic Passages Deep-Dive */}
      <section className="panel space-y-4">
        <div>
          <div className="eyebrow">Famous Sections · Spot Check</div>
          <h2 className="text-xl sm:text-2xl font-semibold text-ink mt-0.5">Iconic Passages Explorer</h2>
          <p className="text-xs text-muted mt-1 leading-relaxed max-w-3xl">
            Click a famous section to see how much King James Bible text it quotes, how often it uses the old-fashioned personal <code>which</code>, whether it favors <code>therefore</code> or <code>wherefore</code>, and which outside text it most resembles.
          </p>
        </div>

        <div className="flex flex-wrap gap-2">
          {passages.map((p) => (
            <button
              key={p.id}
              type="button"
              onClick={() => setPassageId(p.id)}
              className={`px-3 py-1.5 rounded-xl text-xs border transition-colors ${
                passageId === p.id
                  ? 'bg-lab-cyan/15 border-lab-cyan/45 text-ink font-medium'
                  : 'bg-inset/70 border-borderline text-muted hover:text-ink'
              }`}
            >
              {p.label.split(' (')[0]}
            </button>
          ))}
        </div>

        {activePassage && (
          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
            <div className="panel-inset p-3 col-span-2 sm:col-span-3 lg:col-span-2">
              <div className="kpi-label">Selected Passage</div>
              <div className="text-base font-semibold text-ink mt-1">{activePassage.label}</div>
              <div className="text-[11px] font-mono text-dim mt-1">
                {activePassage.raw_words.toLocaleString()} raw w · {activePassage.controlled_words.toLocaleString()} controlled w
              </div>
              <div className="mt-2">
                <span className={`badge ${activePassage.ensc_is_unknown ? 'badge-violet' : 'badge-amber'}`}>
                  ENSC: {activePassage.ensc_is_unknown ? 'UNKNOWN (Out-of-Set)' : CLASS_LABELS[activePassage.ensc_status] ?? activePassage.ensc_status}
                </span>
              </div>
            </div>
            <div className="panel-inset p-3">
              <div className="kpi-label">KJV Quoted</div>
              <div className="font-mono text-xl font-semibold text-lab-amber mt-1">{activePassage.kjv_pct}%</div>
              <div className="text-[10px] text-dim">1769 Blayney aligned</div>
            </div>
            <div className="panel-inset p-3">
              <div className="kpi-label">Pers. which</div>
              <div className="font-mono text-xl font-semibold text-lab-cyan mt-1">
                {activePassage.personal_which_pct != null ? `${activePassage.personal_which_pct}%` : '—'}
              </div>
              <div className="text-[10px] text-dim">n = {activePassage.personal_which_n} strict</div>
            </div>
            <div className="panel-inset p-3">
              <div className="kpi-label">Therefore %</div>
              <div className="font-mono text-xl font-semibold text-ink mt-1">
                {activePassage.therefore_pct != null ? `${activePassage.therefore_pct}%` : '—'}
              </div>
              <div className="text-[10px] text-dim">{activePassage.therefore_count} th / {activePassage.wherefore_count} wh</div>
            </div>
            <div className="panel-inset p-3">
              <div className="kpi-label">Closest Ext.</div>
              <div className="text-xs font-semibold text-ink mt-1.5 leading-snug">
                {CLASS_LABELS[activePassage.closest_external_class] ?? activePassage.closest_external_class}
              </div>
              <div className="text-[10px] font-mono text-lab-emerald mt-0.5">Δ = {activePassage.closest_external_dist}</div>
            </div>
          </div>
        )}
      </section>

      {/* Diachronic EME Perplexity Curve */}
      <section id="diachronic" className="panel space-y-3 scroll-mt-6">
        <div>
          <div className="eyebrow">Historical Era Check · 1500–1855</div>
          <h2 className="text-xl sm:text-2xl font-semibold text-ink mt-0.5">What era of English does the Book of Mormon sound like?</h2>
          <p className="text-xs text-muted mt-1 leading-relaxed max-w-3xl">
            <strong className="text-ink">How to read this chart:</strong> We trained a simple 3-word language model on each 20-year slice of English (<span className="font-mono text-ink">160,000</span> words each, 3 random samples) and measured how &ldquo;surprised&rdquo; it was by each book. <strong className="text-ink">Lower lines mean a better match.</strong> Notice that the Book of Mormon (cyan) and the King James Bible (amber) dip together around <span className="font-mono text-ink">1700–1719</span> — and <em>both</em> score even lower on 1740–1863 Bible-style imitations on the far right, showing how strongly scripture style drives the curve.
          </p>
        </div>
        <EChart option={pplOption} height={350} />
      </section>
    </div>
  );
}
