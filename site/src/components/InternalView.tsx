import React, { useMemo, useState } from 'react';
import EChart from './EChart';
import PipelineToggle from './PipelineToggle';
import exp05 from '../data/exp05_orthogonal_segmentation.json';

export default function InternalView() {
  const [pipe, setPipe] = useState<'raw' | 'controlled'>('controlled');
  const pData = (exp05.primary_results as any)[pipe];
  const bench = exp05.control_group_sanity_check as Record<string, any>;

  const partialOption = useMemo(() => {
    const mfw = pData.unique_partial_r2_mfw150;
    const c4 = pData.unique_partial_r2_char4;
    const cats = ['Narrator\n(given Window + Genre)', 'Dictation Window\n(given Narrator + Genre)', 'Genre\n(given Narrator + Window)'];
    return {
      tooltip: { trigger: 'axis' as const, axisPointer: { type: 'shadow' as const } },
      legend: { top: 0, textStyle: { fontSize: 11 } },
      grid: { left: 55, right: 24, top: 38, bottom: 52 },
      xAxis: { type: 'category' as const, data: cats },
      yAxis: { type: 'value' as const, name: 'Unique Partial R²' },
      series: [
        {
          name: 'MFW-150 (Cosine Delta)',
          type: 'bar' as const,
          data: [mfw.narrator_given_window_and_genre, mfw.window_given_narrator_and_genre, mfw.genre_given_narrator_and_window],
          itemStyle: { color: '#3B4CCA' },
        },
        {
          name: 'Char 4-grams (Cosine Delta)',
          type: 'bar' as const,
          data: [c4.narrator_given_window_and_genre, c4.window_given_narrator_and_genre, c4.genre_given_narrator_and_window],
          itemStyle: { color: '#0F766E' },
        },
      ],
    };
  }, [pData]);

  const benchOption = useMemo(() => {
    const rows = [
      { label: 'Federalist Papers\n(True multi-author)', r2: bench.federalist_multi_author?.r2 || 0, sil: bench.federalist_multi_author?.silhouette || 0 },
      { label: 'Bleak House\n(1 author, 2 narrators)', r2: bench.bleak_house_single_author_multivoice?.r2 || 0, sil: bench.bleak_house_single_author_multivoice?.silhouette || 0 },
      { label: 'Twain Pastiche\n(1 author, archaic shift)', r2: bench.twain_single_author_archaic_shift?.r2 || 0, sil: bench.twain_single_author_archaic_shift?.silhouette || 0 },
      { label: `BoM Narrators\n(${pipe === 'raw' ? 'Pipeline A' : 'Pipeline B'})`, r2: pData.marginal_permanova_mfw150.claimed_narrator.r2, sil: pData.marginal_permanova_mfw150.claimed_narrator.silhouette },
      { label: `BoM Dictation Win.\n(${pipe === 'raw' ? 'Pipeline A' : 'Pipeline B'})`, r2: pData.marginal_permanova_mfw150.dictation_window.r2, sil: pData.marginal_permanova_mfw150.dictation_window.silhouette },
    ];
    return {
      tooltip: { trigger: 'axis' as const, axisPointer: { type: 'shadow' as const } },
      legend: { top: 0, textStyle: { fontSize: 11 } },
      grid: { left: 55, right: 24, top: 38, bottom: 56 },
      xAxis: { type: 'category' as const, data: rows.map((r) => r.label), axisLabel: { fontSize: 10 } },
      yAxis: { type: 'value' as const, name: 'Score' },
      series: [
        { name: 'PERMANOVA R²', type: 'bar' as const, data: rows.map((r) => r.r2), itemStyle: { color: '#3B4CCA' } },
        { name: 'Silhouette Score', type: 'bar' as const, data: rows.map((r) => r.sil), itemStyle: { color: '#D97706' } },
      ],
    };
  }, [bench, pData, pipe]);

  return (
    <div className="space-y-8">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-semibold">Orthogonal Internal Segmentation</h1>
          <p className="text-sm text-muted mt-1">Claimed internal narrators vs. 1829 <em>Mosiah</em>-priority dictation windows vs. genre — calibrated against known-truth multi-author and single-author controls.</p>
        </div>
        <PipelineToggle pipeline={pipe} onChange={setPipe} />
      </div>

      <div className="grid lg:grid-cols-2 gap-6">
        <div className="card space-y-3">
          <h2 className="text-lg font-semibold">Unique Variance Explained (Partial R²)</h2>
          <p className="text-xs text-muted">Gower-centered residual variance explained by each axis <em>after controlling for the other two axes</em> ({pData.n_blocks} pure-metadata blocks).</p>
          <EChart option={partialOption} height={350} />
        </div>
        <div className="card space-y-3">
          <h2 className="text-lg font-semibold">Known-Truth Structural Benchmarks</h2>
          <p className="text-xs text-muted">A single author switching narrators (<em>Bleak House</em>) or adopting archaic pastiche (<em>Prince &amp; Pauper</em>) can yield high R² — calibration is mandatory.</p>
          <EChart option={benchOption} height={350} />
        </div>
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        <div className="card space-y-3">
          <h2 className="text-lg font-semibold">Within-Mormon Dictation Drift</h2>
          <p className="text-xs text-muted">Does Mormon's own attributed narration shift across dictation windows W1 → W4?</p>
          {pData.within_mormon_dictation_drift?.r2 != null ? (
            <div className="grid grid-cols-3 gap-3 text-center pt-2">
              <div className="bg-paper border border-rule rounded-lg p-3">
                <div className="metric-label">R²</div>
                <div className="font-serif text-xl font-semibold mt-1">{pData.within_mormon_dictation_drift.r2.toFixed(3)}</div>
              </div>
              <div className="bg-paper border border-rule rounded-lg p-3">
                <div className="metric-label">Pseudo-F</div>
                <div className="font-serif text-xl font-semibold mt-1">{pData.within_mormon_dictation_drift.pseudo_f.toFixed(2)}</div>
              </div>
              <div className="bg-paper border border-rule rounded-lg p-3">
                <div className="metric-label">p-value</div>
                <div className="font-serif text-xl font-semibold mt-1">{pData.within_mormon_dictation_drift.p.toFixed(4)}</div>
              </div>
            </div>
          ) : (
            <p className="text-xs text-muted">Insufficient blocks.</p>
          )}
        </div>

        <div className="card space-y-3">
          <h2 className="text-lg font-semibold">Within-Window Narrator Separation</h2>
          <p className="text-xs text-muted">Testing distinct claimed voices <em>inside the exact same 1829 dictation window</em>.</p>
          <div className="space-y-2 pt-1">
            {Object.entries(pData.within_window_narrator_separation || {}).map(([win, st]: [string, any]) => (
              <div key={win} className="flex items-center justify-between bg-paper border border-rule rounded-lg px-3 py-2 text-xs">
                <div>
                  <div className="font-semibold">{win}: {st.pair.join(' vs. ')}</div>
                  <div className="text-muted">n = {st.n_blocks} blocks</div>
                </div>
                <div className="text-right font-mono">
                  <div>R² = <strong>{st.r2.toFixed(3)}</strong></div>
                  <div className="text-muted">p = {st.p.toFixed(4)}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
