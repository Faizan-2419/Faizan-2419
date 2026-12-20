import { defineConfig } from 'vite';
import { cpSync } from 'node:fs';

export default defineConfig({
    base: './',

    build: {
        target: 'es2022'
    },

    plugins: [
        {
            name: 'copy-data-assets',
            closeBundle() {
                for (const dir of ['data', 'assets']) {
                    cpSync(dir, `dist/${dir}`, {
                        recursive: true
                    });
                }
            }
        }
    ]
});
