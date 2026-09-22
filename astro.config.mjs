import { defineConfig } from 'astro/config';
import tailwind from '@astrojs/tailwind';

// https://astro.build/config
export default defineConfig({
  site: 'https://nexusdigitalsolutions.com',
  image: {
    remotePatterns: [{ protocol: 'https' }],
  },
  integrations: [tailwind()]
});