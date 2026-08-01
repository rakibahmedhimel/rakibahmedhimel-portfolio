# Frontend

React/Vite/TypeScript portfolio. The bundled snapshot renders immediately, while TanStack Query refreshes content and caches the last successful API response.

```powershell
Set-Location frontend
npm install
npm run dev
npm run build
npm run test
```

Set `VITE_API_URL` for a separately hosted API. Expensive route bundles are lazy-loaded; animation honors reduced-motion.
