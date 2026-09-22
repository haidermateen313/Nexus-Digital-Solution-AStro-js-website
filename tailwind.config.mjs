/** @type {import('tailwindcss').Config} */
export default {
	content: ['./src/**/*.{astro,html,js,jsx,md,mdx,svelte,ts,tsx,vue}'],
	theme: {
		extend: {
			fontFamily: {
				sans: ['"Plus Jakarta Sans"', 'Inter', 'sans-serif'],
                handwriting: ['Caveat', 'cursive']
			},
			colors: {
                primary: '#a93800',
                'primary-container': '#ff5e14',
				brand: {
					50: '#fff7ed',
					100: '#ffedd5',
					500: '#f9570c',
					600: '#e04a04',
					orange: '#f9570c',
                    orangeDark: '#ea580c',
					'orange-hover': '#e04a04',
					'orange-light': '#FFF5F0',
					dark: '#0a0d14',
					card: '#111622',
                    cardBg: '#ffffff',
                    cardBorder: '#f1f5f9',
					border: '#1f2937',
                    gray: '#64748B',
                    surface: '#F8FAFC',
                    navy: '#0E1726',
                    accent: '#6366F1',
                    muted: '#64748B',
                    slateText: '#64748b'
				}
			},
            keyframes: {
                fadeInUp: {
                    '0%': { opacity: '0', transform: 'translateY(18px)' },
                    '100%': { opacity: '1', transform: 'translateY(0)' },
                },
                fadeInDown: {
                    '0%': { opacity: '0', transform: 'translateY(-12px)' },
                    '100%': { opacity: '1', transform: 'translateY(0)' },
                },
                fadeIn: {
                    '0%': { opacity: '0' },
                    '100%': { opacity: '1' },
                },
                floatSlow: {
                    '0%, 100%': { transform: 'translateY(0px) rotate(0deg)' },
                    '50%': { transform: 'translateY(-6px) rotate(0.4deg)' },
                },
                floatSlowReverse: {
                    '0%, 100%': { transform: 'translateY(0px)' },
                    '50%': { transform: 'translateY(5px)' },
                },
                pulseGlow: {
                    '0%, 100%': { opacity: '0.18', transform: 'scale(1)' },
                    '50%': { opacity: '0.28', transform: 'scale(1.08)' },
                },
                shimmerBadge: {
                    '0%, 100%': { transform: 'translateY(0)' },
                    '50%': { transform: 'translateY(-3px)' }
                }
            },
            animation: {
                'fade-in-up': 'fadeInUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) forwards',
                'fade-in-down': 'fadeInDown 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards',
                'fade-in': 'fadeIn 0.9s cubic-bezier(0.16, 1, 0.3, 1) forwards',
                'float-workstation': 'floatSlow 7.5s ease-in-out infinite',
                'float-subtle': 'floatSlowReverse 6s ease-in-out infinite',
                'glow-pulse': 'pulseGlow 6s ease-in-out infinite',
            }
		}
	},
	plugins: [],
}
