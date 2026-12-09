import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Dev: /api/* is forwarded to FastAPI (e.g. /api/collection/ -> http://localhost:8000/collection/)
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: { "/api": { target: "http://localhost:8000", rewrite: (p) => p.replace(/^\/api/, "") } },
  },
});
