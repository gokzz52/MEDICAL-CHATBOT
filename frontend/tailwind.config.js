/** @type {import('tailwindcss').Config} */
export default {
  darkMode: "class",
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        medical: {
          50: "#effbff",
          500: "#0ea5c6",
          600: "#087fa0",
          900: "#12343f"
        }
      },
      boxShadow: {
        soft: "0 20px 80px rgba(15, 23, 42, 0.12)"
      }
    }
  },
  plugins: []
};

