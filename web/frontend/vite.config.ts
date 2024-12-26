import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react-swc'
import path from 'path';

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  base: '/static/',
  resolve: {
    alias: {
      "@": path.resolve(__dirname, "./src"),
    },
  },
  build: {
    manifest: "manifest.json",
    outDir: path.resolve("./assets"),
    rollupOptions: {
      input: {
        main: './src/main.tsx'
      }
    }
  }
})
