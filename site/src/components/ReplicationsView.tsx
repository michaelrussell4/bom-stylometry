import React, { useMemo, useState } from 'react';
import EChart from './EChart';
import PipelineToggle from './PipelineToggle';
import exp01 from '../data/exp01_jockers_vs_ensc.json';
import exp02 from '../data/exp02_personal_relatives.json';
import exp03 from '../data/exp03_mosiah_priority.json';

export default function ReplicationsView() {
  const [pipe, setPipe] = useState<'raw' | 'controlled'>('controlled');
  const [relMode, setRelMode] = useState<'strict_antecedents' | 'broad_antecedents'>('strict_antecedents');
  const [orderMode, setOrderMode] = useState<'dictation' | 'canonical'>('dictation');

  const jockersOption = useMemo(() => {
    const rep = exp01.primary_results.jockers_2008_stanford_nsc_replication;
    const pub = rep.published_jockers_2008_benchmark_shares as Record<string, number>;
    const ours = rep.bom_assigned_shares as Record<string, number>;
    const enscB = (exp01.primary_results.skousen_earliest_text_regimes as any)[pipe].B_with_js_holograph.open_ensc_shares as Record<string, number>;
    const keys = ['rigdon', 'isaiah_malachi', 'spalding', 'cowdery', 'pratt', 'longfellow', 'UNKNOWN'];
    return {
      tooltip: { trigger: 'axis' as const, axisPointer: { type: 'shadow' as const } },
      legend: { top: 0, textStyle: { fontSize: 11 } },
      grid: { left: 48, right: 20, top: 38, bottom: 38 },
      xAxis: { type: 'category' as const, data: keys.map((k) => k.replace('_', '/')) },
      yAxis: { type: 'value' as const, name: 'Share (%)', max: 100 },
      series: [
        {
          name: 'Published Jockers (2008) NSC',
          type: 'bar' as const,
          data: keys.map((k) => Math.round((pub[k] || 0) * 1000) / 10),
          itemStyle: { color: '#94A3B8' },
        },
        {
          name: 'Our Stanford Replication NSC',
          type: 'bar' as const,
          data: keys.map((k) => Math.round((ours[k] || 0) * 1000) / 10),
          itemStyle: { color: '#3B4CCA' },
        },
        {
          name: `Open-Set ENSC (Skousen ${pipe === 'raw' ? 'A' : 'B'})`,
          type: 'bar' as const,
          data: keys.map((k) => Math.round((enscB[k] || 0) * 1000) / 10),
          itemStyle: { color: '#0F766E' },
        },
      ],
    };
  }, [pipe]);

  const relOption = useMemo(() => {
    const data = (exp02.primary_results as any)[relMode] as Record<string, any>;
    const order = [
      'bom_earliest_ctrl',
      'bom_1830_ctrl',
      'kjv_1769',
      'tcp_1550_1599',
      'tcp_1600_1649',
      'tcp_1750_1799',
      'pseudo_biblical_all',
      'joseph_smith_dictated',
      'joseph_smith_holograph',
      'cowdery',
      'impostors_19c_prose',
    ].filter((k) => data[k]);
    const labels: Record<string, string> = {
      bom_earliest_ctrl: 'BoM Earliest (B)',
      bom_1830_ctrl: 'BoM 1830 (B)',
      kjv_1769: '1769 KJV',
      tcp_1550_1599: 'TCP 1550–1599',
      tcp_1600_1649: 'TCP 1600–1649',
      tcp_1750_1799: 'TCP 1750–1799',
      pseudo_biblical_all: 'Pseudo-Biblical',
      joseph_smith_dictated: 'JS Dictated',
      joseph_smith_holograph: 'JS Holograph',
      cowdery: 'Cowdery',
      impostors_19c_prose: '19th-c. Prose',
    };
    return {
      tooltip: { trigger: 'axis' as const, axisPointer: { type: 'shadow' as const } },
      legend: { top: 0, textStyle: { fontSize: 11 } },
      grid: { left: 135, right: 20, top: 34, bottom: 28 },
      xAxis: { type: 'value' as const, max: 100, name: '%' },
      yAxis: { type: 'category' as const, data: order.map((k) => labels[k] || k).reverse() },
      series: [
        { name: 'which', type: 'bar' as const, stack: 'tot', data: order.map((k) => data[k].which_pct).reverse(), itemStyle: { color: '#9F1239' } },
        { name: 'that', type: 'bar' as const, stack: 'tot', data: order.map((k) => data[k].that_pct).reverse(), itemStyle: { color: '#D97706' } },
        { name: 'who/whom/whose', type: 'bar' as const, stack: 'tot', data: order.map((k) => data[k].who_pct).reverse(), itemStyle: { color: '#3B4CCA' } },
      ],
    };
  }, [relMode]);

  const mosiahOption = useMemo(() => {
    const pData = (exp03.primary_results as any)[pipe];
    const obj = orderMode === 'dictation' ? pData.dictation_order_tests.therefore_vs_wherefore : pData.canonical_order_tests.therefore_vs_wherefore;
    const rows = obj.per_book as any[];
    return {
      tooltip: {
        trigger: 'axis' as const,
        formatter: (params: any) => {
          const idx = params[0].dataIndex;
          const r = rows[idx];
          return `<strong>${r.book}</strong><br/>therefore: ${r.therefore}<br/>wherefore: ${r.wherefore}<br/>therefore share: ${r.share_a != null ? (r.share_a * 100).toFixed(1) : 'n/a'}%`;
        },
      },
      grid: { left: 50, right: 20, top: 34, bottom: 68 },
      xAxis: { type: 'category' as const, data: rows.map((r) => r.book), axisLabel: { rotate: 35, fontSize: 10 } },
      yAxis: { type: 'value' as const, min: 0, max: 100, name: 'therefore %' },
      series: [
        {
          name: `therefore / (therefore + wherefore)`,
          type: 'line' as const,
          smooth: false,
          symbolSize: 8,
          data: rows.map((r) => (r.share_a != null ? Math.round(r.share_a * 1000) / 10 : null)),
          lineStyle: { color: orderMode === 'dictation' ? '#0F766E' : '#64748B', width: 2.5 },
          itemStyle: { color: orderMode === 'dictation' ? '#0F766E' : '#64748B' },
          areaStyle: { color: orderMode === 'dictation' ? 'rgba(15,118,110,0.08)' : 'rgba(100,116,139,0.08)' },
        },
      ],
    };
  }, [pipe, orderMode]);

  const negFail = (exp01.control_group_sanity_check as any)[pipe].closed_set_nsc_negative_control_failure;
  const mosiahStats = (exp03.primary_results as any)[pipe].large_vs_small_therefore_wherefore;
  const mosiahRho =
    orderMode === 'dictation'
      ? (exp03.primary_results as any)[pipe].dictation_order_tests.therefore_vs_wherefore.spearman_rho
      : (exp03.primary_results as any)[pipe].canonical_order_tests.therefore_vs_wherefore.spearman_rho;

  return (
    <div className="space-y-8">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-semibold">Phase 2: Baseline Replications</h1>
          <p className="text-sm text-muted mt-1">Independent reproductions of published stylometric benchmarks before running novel stress tests.</p>
        </div>
        <PipelineToggle pipeline={pipe} onChange={setPipe} />
      </div>

      <div className="card space-y-4">
        <div>
          <h2 className="text-xl font-semibold">1. Closed-Set NSC (Jockers 2008) vs. Open-Set ENSC (Schaalje 2011)</h2>
          <p className="text-xs text-muted mt-1">Closed-set NSC replicates published Jockers shares within ±5 percentage points — yet assigns <strong>100% of out-of-set negative controls</strong> (Dickens, Madison, Hawthorne, Melville) to 19th-century candidates at 83–91% mean probability. Open-set ENSC with an explicit <code>UNKNOWN</code> class rejects 100% of Skousen's <em>Earliest Text</em> in Regime B.</p>
        </div>
        <EChart option={jockersOption} height={340} />
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-3 pt-2">
          {Object.entries(negFail).map(([auth, info]: [string, any]) => {
            const top = Object.entries(info.forced_assignments)[0] as [string, number];
            return (
              <div key={auth} className="rounded-lg bg-paper border border-rule p-3 text-xs">
                <div className="font-semibold text-accent-crimson">{auth} (n={info.n_chunks})</div>
                <div className="text-muted mt-0.5">Forced to <strong className="text-ink">{top[0]}</strong> ({Math.round((top[1] / info.n_chunks) * 100)}%)</div>
                <div className="text-muted">Mean false prob: <strong>{(info.mean_max_false_prob * 100).toFixed(1)}%</strong></div>
              </div>
            );
          })}
        </div>
      </div>

      <div className="card space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h2 className="text-xl font-semibold">2. Personal Relative Pronouns (Carmack 2021 Benchmark)</h2>
            <p className="text-xs text-muted mt-1">Distribution of <em>which</em> / <em>that</em> / <em>who-whom-whose</em> following personal antecedents (strictly zero-punctuation extraction).</p>
          </div>
          <div className="inline-flex border border-rule rounded-lg p-1 text-xs bg-paper">
            <button onClick={() => setRelMode('strict_antecedents')} className={`px-2.5 py-1 rounded ${relMode === 'strict_antecedents' ? 'bg-ink text-white' : 'text-muted'}`}>Strict Human</button>
            <button onClick={() => setRelMode('broad_antecedents')} className={`px-2.5 py-1 rounded ${relMode === 'broad_antecedents' ? 'bg-ink text-white' : 'text-muted'}`}>Broad Personal</button>
          </div>
        </div>
        <EChart option={relOption} height={410} />
      </div>

      <div className="card space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h2 className="text-xl font-semibold">3. <em>Mosiah</em>-Priority Lexical Drift (Metcalfe 1993)</h2>
            <p className="text-xs text-muted mt-1">
              Large Plates <strong>{(mosiahStats.large_therefore_share * 100).toFixed(1)}%</strong> <em>therefore</em> vs. Small Plates <strong>{(mosiahStats.small_therefore_share * 100).toFixed(1)}%</strong> (OR = <strong>{mosiahStats.odds_ratio}</strong>, p = {mosiahStats.fisher_exact_p.toExponential(2)}). Spearman ρ = <strong>{mosiahRho}</strong>.
            </p>
          </div>
          <div className="inline-flex border border-rule rounded-lg p-1 text-xs bg-paper">
            <button onClick={() => setOrderMode('dictation')} className={`px-2.5 py-1 rounded ${orderMode === 'dictation' ? 'bg-accent-teal text-white' : 'text-muted'}`}>1829 Dictation Order</button>
            <button onClick={() => setOrderMode('canonical')} className={`px-2.5 py-1 rounded ${orderMode === 'canonical' ? 'bg-ink text-white' : 'text-muted'}`}>Canonical Order</button>
          </div>
        </div>
        <EChart option={mosiahOption} height={340} />
      </div>
    </div>
  );
}
