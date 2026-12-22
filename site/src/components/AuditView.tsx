import React, { useMemo } from 'react';
import EChart from './EChart';
import exp07 from '../data/exp07_adversarial_audit.json';

export default function AuditView() {
  const res = exp07.primary_results as any;

  const editionOption = useMemo(() => {
    const sk = res.skousen_vs_1830_sensitivity.skousen_earliest as Record<string, number>;
    const e30 = res.skousen_vs_1830_sensitivity.ed_1830 as Record<string, number>;
    const keys = Object.keys(sk).sort((a, b) => sk[a] - sk[b]);
    return {
      tooltip: { trigger: 'axis' as const, axisPointer: { type: 'shadow' as const } },
      legend: { top: 0, textStyle: { fontSize: 11 } },
      grid: { left: 160, right: 24, top: 36, bottom: 28 },
      xAxis: { type: 'value' as const, name: 'Cosine Delta Distance to BoM' },
      yAxis: { type: 'category' as const, data: keys.slice().reverse(), axisLabel: { fontSize: 11 } },
      series: [
        { name: 'Skousen Earliest Text', type: 'bar' as const, data: keys.map((k) => sk[k]).reverse(), itemStyle: { color: '#3B4CCA' } },
        { name: '1830 First Edition', type: 'bar' as const, data: keys.map((k) => e30[k]).reverse(), itemStyle: { color: '#94A3B8' } },
      ],
    };
  }, [res]);

  const dictOption = useMemo(() => {
    const ds = res.dictation_shift_calibration as Record<string, number>;
    const entries = Object.entries(ds).sort((a, b) => a[1] - b[1]);
    return {
      tooltip: { trigger: 'axis' as const, axisPointer: { type: 'shadow' as const } },
      grid: { left: 210, right: 24, top: 16, bottom: 28 },
      xAxis: { type: 'value' as const, name: 'Centroid Cosine Delta Distance' },
      yAxis: { type: 'category' as const, data: entries.map(([k]) => k.replace(/_/g, ' ')).reverse(), axisLabel: { fontSize: 11 } },
      series: [
        {
          type: 'bar' as const,
          data: entries.map(([k, v]) => ({
            value: v,
            itemStyle: { color: k.includes('js_holo_to_js_dictated') ? '#9F1239' : k.includes('hamilton') ? '#64748B' : '#0F766E' },
          })).reverse(),
        },
      ],
    };
  }, [res]);

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-semibold">Phase 4: Adversarial Self-Audit</h1>
        <p className="text-sm text-muted mt-1">Stress-testing every headline result across chunk lengths, feature families, edition choice, feature ablation, dictation shift, and OCR error correlation.</p>
      </div>

      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="card">
          <div className="metric-label">1k vs. 5k Chunk Stability</div>
          <div className="metric-value mt-1">ρ = {res.chunk_1k_vs_5k_spearman.rho.toFixed(3)}</div>
          <div className="text-xs text-muted mt-1">p = {res.chunk_1k_vs_5k_spearman.p}</div>
        </div>
        <div className="card">
          <div className="metric-label">MFW-200 vs. Char-4</div>
          <div className="metric-value mt-1">ρ = {res.mfw200_vs_char4_spearman.rho.toFixed(3)}</div>
          <div className="text-xs text-muted mt-1">p = {res.mfw200_vs_char4_spearman.p}</div>
        </div>
        <div className="card">
          <div className="metric-label">Skousen vs. 1830 Ed.</div>
          <div className="metric-value mt-1">ρ = {res.skousen_vs_1830_sensitivity.spearman_rho.toFixed(3)}</div>
          <div className="text-xs text-muted mt-1">Max Δ = {res.skousen_vs_1830_sensitivity.max_abs_delta.toFixed(4)}</div>
        </div>
        <div className="card">
          <div className="metric-label">OCR Noise vs. Distance</div>
          <div className="metric-value mt-1">ρ = {res.ocr_noise_correlation.spearman_rho.toFixed(3)}</div>
          <div className="text-xs text-muted mt-1">p = {res.ocr_noise_correlation.spearman_p} (n={res.ocr_noise_correlation.n_candidate_docs})</div>
        </div>
      </div>

      <div className="grid lg:grid-cols-2 gap-6">
        <div className="card space-y-3">
          <h2 className="text-lg font-semibold">Edition Sensitivity: Skousen vs. 1830</h2>
          <p className="text-xs text-muted">Verifies whether John Gilbert's typesetting or early copying alters candidate distances.</p>
          <EChart option={editionOption} height={350} />
        </div>
        <div className="card space-y-3">
          <h2 className="text-lg font-semibold">Dictation Shift Calibration</h2>
          <p className="text-xs text-muted">Measures how far oral dictation + scribal mediation moves Joseph Smith (<em>holograph → dictated</em>) compared to distinct authors (<em>Hamilton → Madison</em>).</p>
          <EChart option={dictOption} height={350} />
        </div>
      </div>

      <div className="card space-y-3">
        <h2 className="text-lg font-semibold">Leave-One-Document-Out (LODO) Jackknife</h2>
        <p className="text-xs text-muted">Closest class across 35 jackknife iterations dropping one candidate document at a time:</p>
        <div className="flex flex-wrap gap-2 pt-1">
          {Object.entries(res.lodo_jackknife_closest_class_counts || {}).map(([cls, cnt]: [string, any]) => (
            <span key={cls} className="pill border-rule bg-paper text-ink text-xs py-1 px-3">
              <strong>{cls}</strong>: {cnt} / 35
            </span>
          ))}
        </div>
      </div>

      <div className="card space-y-3">
        <h2 className="text-lg font-semibold">Key Falsification Notes &amp; Confounders</h2>
        <ul className="list-disc pl-5 space-y-2 text-sm text-ink/90">
          {(exp07.falsification_and_confounders as string[]).map((line, i) => (
            <li key={i}>{line}</li>
          ))}
        </ul>
      </div>
    </div>
  );
}
