# Hakooi

Guidance for coding agents working in this repository.

## Stack

- Astro 6 with static output.
- TypeScript.
- Tailwind CSS v4 through the \`@tailwindcss/vite\` Vite plugin.
- Native Three.js for one shared, fixed, procedural 3D environment on the homepage.
- Cloudflare Pages deployment.

Do not add React or a React renderer unless a requirement clearly justifies it.

## Routes and page composition

- \`src/pages/index.astro\`: homepage composed from \`Navbar → shared Jagad Raya scene → Hero → Services → Work → Process → About → Contact → Footer\`.
- \`src/pages/articles/index.astro\`: separate articles archive. Do not add an Articles preview section to the homepage.
- \`src/pages/services/\`: service pages and legacy redirects.

Preserve existing routes, contact destinations, canonical URLs, metadata, and navigation behavior.

## Visual direction — Beyond the Visible

The approved visual reference is the full-page **Hakooi — Beyond the Visible** mockup.

- Javanese cosmology / Jagad Raya as the cultural and visual foundation.
- Restrained Sogan palette: charcoal, warm stone, muted bronze, and ivory.
- Cormorant Garamond for display typography; Montserrat for interface and body text.
- Dark, restrained fantasy-cinema atmosphere inspired by ancient Javanese landscapes and architecture. Avoid neon, cyberpunk, excessive bloom, dense particle effects, or generic SaaS cards.
- Keep the approved section order and generous negative space.

## Scene architecture

- \`src/components/JagadRayaScene.astro\` owns the homepage's only WebGL renderer. It is fixed behind all homepage sections; do not mount another renderer inside Hero or any section.
- The scene is a real-time procedural 3D environment: a detailed Joglo-inspired pendopo with carved timber motifs and roof finial, layered Merapi-style mountain terrain, an original Blender-authored, skinned cross-legged character, foreground rocks and ferns, trees, lantern halos, valley fireflies, birds, moon/sun, stars, embers, and animated GLSL mist.
- A Catmull-Rom camera path is driven by full-page scroll progress; horizontal framing keeps the figure visible to the right on landscape screens and near center on portrait screens. The hero reserves its right-hand visual space and uses a gentler right-side gradient. The atmosphere transitions through dusk, night, ember, and dawn.
- Ambient animation includes a breathing seated figure, wind moving tree canopies and ferns, frame-rate independent camera damping, lantern flame flicker and glow, drifting fireflies and mist, flying birds, and rising embers.
- The original Hakooi seated character is authored in Blender and exported as `public/models/jagad-raya-figure.glb`; it has a three-joint rig and a `QuietBreathing` animation. `scripts/create_jagad_figure.py` regenerates it. The procedural silhouette remains as a fallback while loading or on model-load failure.
- Keep section surfaces dark and translucent enough to reveal the shared scene while maintaining text contrast. A static Blender-rendered still, `public/images/jagad-raya-fallback.webp`, is displayed while WebGL boots, when WebGL is unavailable, or when reduced motion is requested.
- Cap renderer DPR, pause while the document is hidden, respect \`prefers-reduced-motion\`, and avoid real-time shadows on mobile.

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
