module.exports = {
  content: [
    '../templates/**/*.html',
    '../../templates/**/*.html',
    './templates/**/*.html',
  ],
  theme: {
    extend: {
      colors: {
        primary: '#4B0082',
        secondary: '#7A1FA2',
        dark: '#121212',
        light: '#FFFFFF',
        graylight: '#EDEDED',
      },
      fontFamily: {
        futuristic: ['Orbitron', 'Poppins', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
