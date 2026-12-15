# Hakooi

Guidance for coding agents working in this repository.

## Stack

- Astro 6 with static output.
- TypeScript.
- Tailwind CSS v4 through the \`@tailwindcss/vite\` Vite plugin.
- Native Three.js for a single decorative WebGL atmosphere layer on the homepage.
- Cloudflare Pages deployment.

Do not add React or a React renderer unless a requirement clearly justifies it.

## Routes and page composition

- \`src/pages/index.astro\`: homepage composed from \`Navbar → Hero → Services → Work → Process → About → Contact → Footer\`.
- \`src/pages/articles/index.astro\`: separate articles archive. Do not add an Articles preview section to the homepage.
- \`src/pages/services/\`: service pages and legacy redirects.

Preserve existing routes, contact destinations, canonical URLs, metadata, and navigation behavior.

## Visual direction — Beyond the Visible

The approved visual reference is the full-page **Hakooi — Beyond the Visible** mockup.

- Javanese cosmology / Jagad Raya as the cultural and visual foundation.
- Restrained Sogan palette: charcoal, warm stone, muted bronze, and ivory.
- Cormorant Garamond for display typography; Montserrat for interface and body text.
- Cinematic, quiet, atmospheric composition. Avoid neon, cyberpunk, excessive bloom, dense particle effects, or generic SaaS cards.
- Keep the approved section order and generous negative space.

## Scene architecture

- \`src/components/JagadRayaScene.astro\` owns the hero's single lazy-loaded Three.js renderer and a lightweight transparent procedural GLSL fog shader.
- The photographic scene layers are decorative; semantic content remains HTML.
- Keep the renderer capped by DPR, pause it outside the viewport and when the document is hidden, and respect \`prefers-reduced-motion\`.
- Do not add another WebGL renderer for individual sections.
- The current hero uses layered photographic backdrops and a flat silhouette. A true Blender-authored GLB character/pendopo scene can be introduced later as a separate asset integration; do not describe the current silhouette as a 3D model.

## Styling

- Shared design tokens live in \`src/styles/global.css\`.
- Prefer scoped component styles for section-specific layout.
- Keep responsive behavior and reduced-motion fallbacks.
- Keep image sources and licensing notes in \`public/IMAGE-CREDITS.md\`.

## Commands

\`\`\`bash
npm run dev
npm run build
npm run preview
npx astro check
\`\`\`

## Cloudflare Pages

- Build command: \`npm run build\`
- Output directory: \`dist\`
- Production branch: \`main\`
- Static output; no adapter is required for the current site.
