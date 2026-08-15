/** @type {import('tailwindcss').Config} */
module.exports = {
    content: [
        "./templates/**/*.html",
        "./apps/**/*.html",
        "./apps/**/*.py",
    ],

    theme: {
        extend: {
            fontFamily: {
                sans: ['Inter', 'Estedad', 'sans-serif'],
            },
        },
    },

    plugins: [],
}