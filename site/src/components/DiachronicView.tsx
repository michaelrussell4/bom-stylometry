import React, { useMemo, useState } from 'react';
import EChart from './EChart';
import PipelineToggle from './PipelineToggle';
import exp06 from '../data/exp06_diachronic_dating.json';

export default function DiachronicView() {
  const [pipe, setPipe] = useState<'raw' | 'controlled'>('controlled');
  const curve = exp06.primary_results.perplexity_curve as Record<string, any>;
  const eme = exp06.primary_results.eme_syntax_profiles as Record<string, any>;
  const bins = useMemo(() => Object.keys(curve).sort(), [curve]);

  const pplOption = useMemo(() => {
    const bomKey = pipe === 'raw' ? 'bom_earliest_raw' : 'bom_earliest_ctrl';
    const seriesSpec = [
      { key: bomKey, name: `BoM Earliest (${pipe === 'raw' ? 'A' : 'B'})`, color: '#3B4CCA', width: 3 },
      { key: 'kjv_1769_control', name: '1769 KJV (positive control)', color: '#B45309', width: 2.2 },
      { key: 'pseudo_biblical_sample', name: 'Pseudo-Biblical Sample', color: '#0F766E', width: 2 },
      { key: 'prose_19c_control', name: '19th-c. Prose (positive control)', color: '#64748B', width: 2 },
      { key: 'js_holograph', name: 'JS Holographs', color: '#9F1239', width: 1.8 },
    ].filter((s) => bins.some((b) => curve[b]?.perplexities?.[s.key]));

    return {
      tooltip: { trigger: 'axis' as const },
      legend: { top: 0, textStyle: { fontSize: 11 } },
      grid: { left: 56, right: 20, top: 42, bottom: 72 },
      xAxis: { type: 'category' as const, data: bins.map((b) => b.replace(/_/g, '–')), axisLabel: { rotate: 38, fontSize: 10 } },
      yAxis: { type: 'value' as const, name: 'Perplexity (lower = better fit)', scale: true },
      series: seriesSpec.map((s) => ({
        name: s.name,
        type: 'line' as const,
        smooth: true,
        symbolSize: 6,
        data: bins.map((b) => curve[b]?.perplexities?.[s.key]?.mean ?? null),
        lineStyle: { color: s.color, width: s.width },
        itemStyle: { color: s.color },
      })),
    };
  }, [bins, curve, pipe]);

  const emeOption = useMemo(() => {
    const bomKey = pipe === 'raw' ? 'bom_earliest_raw' : 'bom_earliest_ctrl';
    const order = [
      'tcp_1540_1559', 'tcp_1600_1619', 'tcp_1640_1659', 'tcp_1700_1719', 'tcp_1760_1779',
      'kjv_1769', bomKey, 'pseudo_biblical_all', 'js_holograph', 'prose_19c_all',
    ].filter((k) => eme[k]);
    return {
      tooltip: { trigger: 'axis' as const, axisPointer: { type: 'shadow' as const } },
      legend: { top: 0, textStyle: { fontSize: 11 } },
      grid: { left: 56, right: 20, top: 38, bottom: 72 },
      xAxis: { type: 'category' as const, data: order.map((k) => k.replace('tcp_', '').replace(/_/g, ' ')), axisLabel: { rotate: 35, fontSize: 10 } },
      yAxis: { type: 'value' as const, name: 'Rate per 10,000 words' },
      series: [
        { name: 'Periphrastic did + V', type: 'bar' as const, data: order.map((k) => eme[k].did_periphrastic_per10k), itemStyle: { color: '#3B4CCA' } },
        { name: '-eth verbs', type: 'bar' as const, data: order.map((k) => eme[k].eth_verbs_per10k), itemStyle: { color: '#B45309' } },
        { name: 'hath/doth/saith/spake', type: 'bar' as const, data: order.map((k) => eme[k].archaic_aux_per10k), itemStyle: { color: '#0F766E' } },
      ],
    };
  }, [eme, pipe]);

  const bestBins = exp06.primary_results.best_tcp_bin_summary as Record<string, any>;

  return (
    <div className="space-y-8">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-semibold">Diachronic Early Modern English Dating</h1>
          <p className="text-sm text-muted mt-1">Matched-budget Witten-Bell word 3-gram LM perplexity across 15 EEBO/ECCO/Evans-TCP twenty-year bins (1500–1799), 1800–1855 prose, and pseudo-biblical controls.</p>
        </div>
        <PipelineToggle pipeline={pipe} onChange={setPipe} />
      </div>

      <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {['bom_earliest_ctrl', 'kjv_1769_control', 'prose_19c_control', 'js_holograph'].filter((k) => bestBins[k]).map((k) => (
          <div key={k} className="card">
            <div className="metric-label">Best TCP Bin: {k.replace(/_/g, ' ')}</div>
            <div className="metric-value mt-1 text-xl">{bestBins[k].best_bin.replace('_', '–')}</div>
            <div className="text-xs text-muted mt-1">Min perplexity: {bestBins[k].min_ppl}</div>
          </div>
        ))}
      </div>

      <div className="card space-y-3">
        <h2 className="text-xl font-semibold">Matched-Budget Word 3-Gram Perplexity Curve (1500–1855)</h2>
        <p className="text-xs text-muted">Every historical bin trains on the exact same word budget across 3 bootstrap seeds. Lower perplexity indicates closer syntactic &amp; lexical fit.</p>
        <EChart option={pplOption} height={410} />
      </div>

      <div className="card space-y-3">
        <h2 className="text-xl font-semibold">Targeted EME Syntactic Diagnostics (per 10,000 words)</h2>
        <p className="text-xs text-muted">Compares periphrastic affirmative <em>did + V</em>, verbal <em>-eth</em>, and archaic auxiliaries across historical bins, KJV, BoM, pseudo-biblical controls, and 19th-c. prose.</p>
        <EChart option={emeOption} height={370} />
      </div>
    </div>
  );
}
