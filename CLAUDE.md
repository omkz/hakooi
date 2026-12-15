# Hakooi

Guidance for coding agents working in this repository.

## Stack

- Astro 6 with static output.
- TypeScript.
- Tailwind CSS v4 through the `@tailwindcss/vite` Vite plugin.
- Native Three.js for one lazy-loaded procedural 3D environment on the homepage hero.
- Cloudflare Pages deployment.

Do not add React or a React renderer unless a requirement clearly justifies it.

## Routes and page composition

- `src/pages/index.astro`: homepage composed from `Navbar → Hero → Services → Work → Process → About → Contact → Footer`.
- `src/pages/articles/index.astro`: separate articles archive. Do not add an Articles preview section to the homepage.
- `src/pages/services/`: service pages and legacy redirects.

Preserve existing routes, contact destinations, canonical URLs, metadata, and navigation behavior.

## Visual direction — Beyond the Visible

The approved visual reference is the full-page **Hakooi — Beyond the Visible** mockup.

- Javanese cosmology / Jagad Raya as the cultural and visual foundation.
- Restrained Sogan palette: charcoal, warm stone, muted bronze, and ivory.
- Cormorant Garamond for display typography; Montserrat for interface and body text.
- Cinematic, quiet, atmospheric composition. Avoid neon, cyberpunk, excessive bloom, dense particle effects, or generic SaaS cards.
- Keep the approved section order and generous negative space.

## Scene architecture

- `src/components/JagadRayaScene.astro` owns the hero's single lazy-loaded Three.js renderer.
- The scene uses procedural 3D geometry for a Joglo-inspired pendopo, timber columns and beams, layered mountain terrain, trees, lanterns, moon/sun, stars, embers, and animated ground mist.
- Scroll progress shifts the atmosphere through sunset, night, ember, and dawn color phases; pointer movement adds restrained camera parallax.
- The seated human silhouette in `Hero.astro` is still a 2D SVG overlay. Do not describe it as a 3D character. A true character can be integrated later as a Blender-authored GLB asset.
- Keep the renderer capped by DPR, pause it outside the viewport and when the document is hidden, use reduced-motion fallbacks, and disable real-time shadows on mobile.
- Do not add another WebGL renderer for individual sections.

## Styling

- Shared design tokens live in `src/styles/global.css`.
- Prefer scoped component styles for section-specific layout.
- Keep responsive behavior and reduced-motion fallbacks.
- Keep image sources and licensing notes in `public/IMAGE-CREDITS.md`.

## Commands

```bash
npm run dev
npm run build
npm run preview
npx astro check
```

## Cloudflare Pages

- Build command: `npm run build`
- Output directory: `dist`
- Production branch: `main`
- Static output; no adapter is required for the current site.
