/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'],
      },
      boxShadow: {
        glow: '0 0 45px rgba(20, 184, 166, 0.18)',
        panel: '0 24px 70px rgba(0, 0, 0, 0.28)',
      },
    },
  },
  plugins: [],
};
