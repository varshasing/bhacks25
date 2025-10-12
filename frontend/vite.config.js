// vite.config.js

import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueDevTools from 'vite-plugin-vue-devtools'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [
    vue(),
    vueDevTools(),
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    },
  },
  server: {
    // ⚠️ Remove or set cors: true. It doesn't solve your API CORS issue.
    // cors: false,

    // ✅ ADD the proxy configuration here:
    proxy: {
      // 1. When your Vue app makes a request to /api/...
      '/api': {
        // 2. Vite will forward the request to this target address
        target: 'http://localhost:8000', // Replace with your backend server address

        // 3. This option tells the proxy to rewrite the host header to match the target
        changeOrigin: true,

        // OPTIONAL: If your backend endpoint doesn't include /api, you can rewrite the path:
        // rewrite: (path) => path.replace(/^\/api/, ''),
      },
    },
  },
})