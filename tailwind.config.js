/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'sf-blue': {
          50: '#f0f8ff',
          100: '#e0f2fe',
          200: '#bae6fd',
          300: '#7dd3fc',
          400: '#38bdf8',
          500: '#0ea5e9',
          600: '#0176d3',
          700: '#014486',
          800: '#1e40af',
          900: '#1e3a8a',
        }
      },
      fontFamily: {
        'sf': ['Salesforce Sans', 'Arial', 'sans-serif']
      }
    },
  },
  plugins: [],
}