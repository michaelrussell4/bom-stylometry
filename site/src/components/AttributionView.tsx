import React, { useMemo, useState } from 'react';
import EChart from './EChart';
import PipelineToggle from './PipelineToggle';
import exp04 from '../data/exp04_open_set_attribution.json';

const GROUP_COLORS: Record<string, string> = {
  bom_skousen_earliest: '#3B4CCA',
  kjv_1769: '#B45309',
  pseudo_biblical: '#0F766E',
  joseph_smith_holograph: '#9F1239',
  joseph_smith_dictated: '#E11D48',
  rigdon_early: '#7C3AED',
  spalding: '#2563EB',
  cowdery: '#0284C7',
  pratt: '#0891B2',
  phelps: '#65A30D',
  ethan_smith: '#CA8A04',
  impostors_19c: '#94A3B8',
};

export default function AttributionView() {
  const [pipe, setPipe] = useState<'raw' | 'controlled'>('controlled');
  const [includePb, setIncludePb] = useState(true);
  const [priorIdx, setPriorIdx] = useState(3); // 0.50 default

  const pData = (exp04.primary_results as any)[pipe];
  const sweep = pData.bayesian_prior_sensitivity as any[];
  const selectedSweep = sweep[priorIdx] || sweep[0];

  const pcaOption = useMemo(() => {
    const pts = pData.pca_2d.points as any[];
    const ev = pData.pca_2d.explained_variance_ratio as number[];
    const byGrp: Record<string, number[][]> = {};
    for (const pt of pts) {
      if (!includePb && pt.plot_group === 'pseudo_biblical') continue;
      (byGrp[pt.plot_group] ||= []).push([pt.pc1, pt.pc2]);
    }
    return {
      tooltip: { trigger: 'item' as const, formatter: (p: any) => `<strong>${p.seriesName}</strong><br/>PC1: ${p.value[0]}<br/>PC2: ${p.value[1]}` },
      legend: { type: 'scroll' as const, top: 0, textStyle: { fontSize: 10 } },
      grid: { left: 48, right: 20, top: 44, bottom: 38 },
      xAxis: { type: 'value' as const, name: `PC1 (${(ev[0] * 100).toFixed(1)}%)`, nameLocation: 'middle' as const, nameGap: 24 },
      yAxis: { type: 'value' as const, name: `PC2 (${(ev[1] * 100).toFixed(1)}%)` },
      series: Object.entries(byGrp).map(([g, coords]) => ({
        name: g,
        type: 'scatter' as const,
        symbolSize: g === 'bom_skousen_earliest' || g === 'joseph_smith_holograph' ? 9 : 6,
        data: coords,
        itemStyle: { color: GROUP_COLORS[g] || '#64748B', opacity: g === 'impostors_19c' ? 0.5 : 0.82 },
      })),
    };
  }, [pData, includePb]);

  const cdOption = useMemo(() => {
    const src = includePb ? pData.cosine_delta_with_pb_and_kjv : pData.cosine_delta_without_pb;
    const entries = Object.entries(src.mean_distance_to_bom as Record<string, number>).sort((a, b) => a[1] - b[1]);
    return {
      tooltip: { trigger: 'axis' as const, axisPointer: { type: 'shadow' as const } },
      grid: { left: 165, right: 28, top: 20, bottom: 28 },
      xAxis: { type: 'value' as const, name: 'Mean Cosine Delta Distance (lower = closer)', nameLocation: 'middle' as const, nameGap: 20 },
      yAxis: { type: 'category' as const, data: entries.map(([k]) => k).reverse(), axisLabel: { fontSize: 11 } },
      series: [
        {
          type: 'bar' as const,
          data: entries
            .map(([k, v]) => ({
              value: v,
              itemStyle: {
                color: k === 'pseudo_biblical' ? '#0F766E' : k === 'kjv_1769' ? '#B45309' : k.includes('joseph_smith') ? '#9F1239' : '#3B4CCA',
              },
            }))
            .reverse(),
          markLine: {
            symbol: 'none',
            label: { formatter: `OOS cutoff (${src.cutoff.toFixed(2)})`, fontSize: 10 },
            lineStyle: { color: '#9F1239', type: 'dashed' as const },
            data: [{ xAxis: src.cutoff }],
          },
        },
      ],
    };
  }, [pData, includePb]);

  const giOption = useMemo(() => {
    const src = (includePb ? pData.general_impostors_with_pb_and_kjv : pData.general_impostors_without_pb) as Record<string, any>;
    const entries = Object.entries(src).sort((a, b) => b[1].mean - a[1].mean);
    return {
      tooltip: { trigger: 'axis' as const, axisPointer: { type: 'shadow' as const } },
      grid: { left: 165, right: 24, top: 20, bottom: 28 },
      xAxis: { type: 'value' as const, min: 0, max: 1, name: 'Mean General Impostors Score (0–1)', nameLocation: 'middle' as const, nameGap: 20 },
      yAxis: { type: 'category' as const, data: entries.map(([k]) => k).reverse(), axisLabel: { fontSize: 11 } },
      series: [
        {
          type: 'bar' as const,
          data: entries
            .map(([k, v]) => ({
              value: v.mean,
              itemStyle: { color: k === 'pseudo_biblical' ? '#0F766E' : k === 'kjv_1769' ? '#B45309' : '#3B4CCA' },
            }))
            .reverse(),
          markLine: {
            symbol: 'none',
            label: { formatter: '0.60 verify threshold', fontSize: 10 },
            lineStyle: { color: '#9F1239', type: 'dashed' as const },
            data: [{ xAxis: 0.6 }],
          },
        },
      ],
    };
  }, [pData, includePb]);

  const bayesOption = useMemo(() => {
    const post = selectedSweep.mean_posterior as Record<string, number>;
    const entries = Object.entries(post).sort((a, b) => b[1] - a[1]);
    return {
      tooltip: { trigger: 'axis' as const, axisPointer: { type: 'shadow' as const } },
      grid: { left: 165, right: 20, top: 16, bottom: 28 },
      xAxis: { type: 'value' as const, min: 0, max: 100, name: 'Mean Posterior %' },
      yAxis: { type: 'category' as const, data: entries.map(([k]) => k).reverse(), axisLabel: { fontSize: 11 } },
      series: [
        {
          type: 'bar' as const,
          data: entries
            .map(([k, v]) => ({
              value: Math.round(v * 1000) / 10,
              itemStyle: { color: k === 'UNKNOWN' ? '#0F766E' : '#3B4CCA' },
            }))
            .reverse(),
        },
      ],
    };
  }, [selectedSweep]);

  const reuseEntries = useMemo(() => {
    const byClass = pData.rare_4gram_reuse?.by_class || {};
    return Object.entries(byClass).slice(0, 12) as [string, any][];
  }, [pData]);

  return (
    <div className="space-y-8">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-semibold">Open-Set Attribution &amp; Stylistic Space</h1>
          <p className="text-sm text-muted mt-1">All models are open-set. Toggle pseudo-biblical register controls to test authorship vs. biblical pastiche.</p>
        </div>
        <div className="flex flex-wrap items-center gap-3">
          <label className="inline-flex items-center gap-2 text-xs bg-white border border-rule rounded-lg px-3 py-1.5 cursor-pointer">
            <input type="checkbox" checked={includePb} onChange={(e) => setIncludePb(e.target.checked)} className="accent-accent-teal" />
            Include Pseudo-Biblical &amp; KJV Controls
          </label>
          <PipelineToggle pipeline={pipe} onChange={setPipe} />
        </div>
      </div>

      <div className="card space-y-3">
        <h2 className="text-xl font-semibold">2D PCA Stylistic Space (MFW-200, 2,000-word Chunks)</h2>
        <p className="text-xs text-muted">Click legend items to isolate or compare specific groups (e.g., BoM vs. Pseudo-Biblical vs. KJV vs. JS Holographs).</p>
        <EChart option={pcaOption} height={460} />
      </div>

      <div className="grid lg:grid-cols-2 gap-6">
        <div className="card space-y-3">
          <h2 className="text-lg font-semibold">Burrows' Cosine Delta Distance to BoM</h2>
          <p className="text-xs text-muted">Values right of the dashed line exceed the empirical 95th-percentile intra-author cutoff (out-of-set).</p>
          <EChart option={cdOption} height={340} />
        </div>
        <div className="card space-y-3">
          <h2 className="text-lg font-semibold">General Impostors (GI) Scores</h2>
          <p className="text-xs text-muted">Fraction of random 50% feature subspaces where candidate beats all sampled 19th-c. impostors (80 iterations × 40 BoM chunks).</p>
          <EChart option={giOption} height={340} />
        </div>
      </div>

      <div className="grid lg:grid-cols-2 gap-6">
        <div className="card space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div>
              <h2 className="text-lg font-semibold">Bayesian Prior Sensitivity</h2>
              <p className="text-xs text-muted">Explicit prior <code>P(UNKNOWN) = {selectedSweep.prior_unknown.toFixed(2)}</code></p>
            </div>
            <input
              type="range"
              min={0}
              max={sweep.length - 1}
              value={priorIdx}
              onChange={(e) => setPriorIdx(Number(e.target.value))}
              className="w-40 accent-accent-teal"
            />
          </div>
          <EChart option={bayesOption} height={300} />
        </div>

        <div className="card space-y-3">
          <h2 className="text-lg font-semibold">Rare Word 4-Gram Text Reuse (per 10k Words)</h2>
          <p className="text-xs text-muted">Shared rare 4-grams (corpus document frequency 2–5) normalized by target text length.</p>
          <div className="overflow-x-auto max-h-[300px] border border-rule rounded-lg">
            <table className="w-full text-xs text-left">
              <thead className="bg-paper sticky top-0 border-b border-rule text-muted uppercase text-[10px]">
                <tr>
                  <th className="py-2 px-3">Class</th>
                  <th className="py-2 px-3 text-right">Shared</th>
                  <th className="py-2 px-3 text-right">Per 10k words</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-rule/70">
                {reuseEntries.map(([cls, info]) => (
                  <tr key={cls}>
                    <td className="py-1.5 px-3 font-medium">{cls}</td>
                    <td className="py-1.5 px-3 text-right tabular-nums">{info.shared_rare_4grams.toLocaleString()}</td>
                    <td className="py-1.5 px-3 text-right tabular-nums font-mono">{info.shared_per_10k_words.toFixed(2)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}
