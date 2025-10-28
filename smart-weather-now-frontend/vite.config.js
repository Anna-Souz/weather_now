import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
    plugins: [react()],
    server: {
        port: 3000,
        open: true,
        // Allow requests to your backend host
        allowedHosts: [
            'localhost',
            'weather-now-2-sax2.onrender.com'
        ]
    },
    build: {
        outDir: 'dist'
    }
});
