/** @type {import('tailwindcss').Config} */
export default {
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,svelte,ts,tsx,vue}'],
  theme: {
    extend: {
      fontFamily: {
        serif: ['Georgia', 'Cambria', '"Times New Roman"', 'Times', 'serif'],
        sans: ['Inter', 'system-ui', '-apple-system', 'Segoe UI', 'Roboto', 'sans-serif'],
        mono: ['ui-monospace', 'SFMono-Regular', 'Menlo', 'Monaco', 'Consolas', 'monospace'],
      },
      colors: {
        paper: '#FAF9F6',
        ink: '#14181F',
        muted: '#5A6472',
        rule: '#E4E2DC',
        accent: {
          indigo: '#3B4CCA',
          teal: '#0F766E',
          amber: '#B45309',
          crimson: '#9F1239',
        },
      },
    },
  },
  plugins: [],
};
