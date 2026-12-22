import React from 'react';

interface Props {
  pipeline: 'raw' | 'controlled';
  onChange: (p: 'raw' | 'controlled') => void;
  label?: string;
}

export default function PipelineToggle({ pipeline, onChange, label = 'Pipeline' }: Props) {
  return (
    <div className="inline-flex items-center gap-2 bg-white border border-rule rounded-lg p-1 text-xs">
      <span className="pl-2 pr-1 text-muted font-medium uppercase tracking-wider text-[10px]">{label}</span>
      <button
        type="button"
        onClick={() => onChange('raw')}
        className={`px-2.5 py-1 rounded-md transition-colors ${
          pipeline === 'raw' ? 'bg-ink text-white font-medium' : 'text-muted hover:text-ink'
        }`}
      >
        A: Raw
      </button>
      <button
        type="button"
        onClick={() => onChange('controlled')}
        className={`px-2.5 py-1 rounded-md transition-colors ${
          pipeline === 'controlled' ? 'bg-accent-teal text-white font-medium' : 'text-muted hover:text-ink'
        }`}
      >
        B: KJV + Formula Masked
      </button>
    </div>
  );
}
