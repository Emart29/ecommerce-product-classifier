import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/predict': 'http://localhost:8000',
      '/health': 'http://localhost:8000',
      '/categories': 'http://localhost:8000',
      '/model': 'http://localhost:8000',
      '/monitoring': 'http://localhost:8000',
    },
  },
})
