import React from 'react';

interface Props {
  pipeline: 'raw' | 'controlled';
  onChange: (p: 'raw' | 'controlled') => void;
  label?: string;
}

export default function PipelineToggle({ pipeline, onChange, label = 'Pipeline' }: Props) {
  return (
    <div className="inline-flex items-center gap-1.5 bg-inset border border-borderline rounded-xl p-1 text-xs">
      <span className="pl-2 pr-1 text-dim font-mono uppercase tracking-wider text-[10px]">{label}</span>
      <button
        type="button"
        onClick={() => onChange('raw')}
        className={`px-2.5 py-1 rounded-lg font-mono text-[11px] transition-all ${
          pipeline === 'raw'
            ? 'bg-slate-600/40 text-ink border border-slate-400/40'
            : 'text-muted hover:text-ink border border-transparent'
        }`}
      >
        A · Raw
      </button>
      <button
        type="button"
        onClick={() => onChange('controlled')}
        className={`px-2.5 py-1 rounded-lg font-mono text-[11px] transition-all ${
          pipeline === 'controlled'
            ? 'bg-lab-cyan/15 text-lab-cyan border border-lab-cyan/40 font-medium'
            : 'text-muted hover:text-ink border border-transparent'
        }`}
      >
        B · KJV Masked
      </button>
    </div>
  );
}
