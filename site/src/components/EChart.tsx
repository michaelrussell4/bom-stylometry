import React, { useEffect, useRef } from 'react';
import * as echarts from 'echarts';

interface Props {
  option: echarts.EChartsOption;
  height?: number | string;
  className?: string;
}

export const LAB_THEME = {
  text: '#EEF2F7',
  muted: '#8B99B0',
  dim: '#5E6B82',
  grid: '#1E293B',
  surface: '#121826',
  border: '#222B3D',
  cyan: '#22D3EE',
  emerald: '#10B981',
  amber: '#F59E0B',
  rose: '#F43F5E',
  violet: '#A78BFA',
  slate: '#64748B',
};

export default function EChart({ option, height = 360, className = '' }: Props) {
  const ref = useRef<HTMLDivElement>(null);
  const inst = useRef<echarts.ECharts | null>(null);

  useEffect(() => {
    if (!ref.current) return;
    const chart = echarts.init(ref.current, undefined, { renderer: 'canvas' });
    inst.current = chart;
    const ro = new ResizeObserver(() => chart.resize());
    ro.observe(ref.current);
    return () => {
      ro.disconnect();
      chart.dispose();
      inst.current = null;
    };
  }, []);

  useEffect(() => {
    if (inst.current) {
      inst.current.setOption(
        {
          backgroundColor: 'transparent',
          textStyle: { fontFamily: 'Inter, system-ui, sans-serif', color: LAB_THEME.muted },
          ...option,
        },
        { notMerge: true },
      );
    }
  }, [option]);

  return (
    <div
      ref={ref}
      style={{ height: typeof height === 'number' ? `${height}px` : height, width: '100%' }}
      className={className}
    />
  );
}
