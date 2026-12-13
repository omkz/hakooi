# CLAUDE.md

This file provides guidance to coding agents working in this repository.

## Commands

\`\`\`bash
npm run dev       # start the Astro dev server
npm run build     # create the static production site in dist/
npm run preview   # preview the production build locally
npx astro check   # run Astro and TypeScript diagnostics
\`\`\`

There is no configured automated test suite.

## Stack

- Astro 6 with static output.
- TypeScript.
- Tailwind CSS v4 through the \`@tailwindcss/vite\` Vite plugin.
- Native Three.js for the homepage's WebGL scene; no React runtime or React integration.
- Local Bebas Neue and Montserrat WOFF2 fonts in \`public/fonts/\`.

Astro is the site framework and Vite is its build tool. Do not add React or a React renderer unless a requirement clearly justifies it.

## Routes and page composition

- \`src/pages/index.astro\`: homepage, composed from \`ExperienceScene → Navbar → Hero → Services → Work → Process → Team → ArticlesPreview → Footer\`.
- \`src/pages/articles/index.astro\`: separate articles archive landing page.
- \`src/pages/services/product-engineering.astro\`: Product Engineering service page.
- \`src/pages/services/ai-engineering.astro\`: AI Engineering service page.
- Legacy service URLs under \`src/pages/services/\` redirect to the new service pages.

The homepage navigation links to sections using hash URLs. Articles live on their own route at \`/articles\`, not as a homepage content section.

## Visual and interaction architecture

- \`src/layouts/Layout.astro\` owns document metadata, canonical and social tags, Organization JSON-LD, local font preloads, global typography, and the lightweight \`IntersectionObserver\` reveal behavior.
- \`src/components/ExperienceScene.astro\` owns one fixed, shared WebGL canvas behind the homepage content. It lazy-loads a pinned Three.js ESM build, draws the procedural nebula and planet with GLSL shaders, and links camera/planet movement to page scroll.
- The scene has a CSS atmospheric fallback, reduced-motion handling, a capped device pixel ratio, and pauses rendering when the document is hidden.
- Keep page copy, navigation, cards, and other content in semantic HTML/Astro components. The canvas is decorative and must not contain essential information.
- Respect \`prefers-reduced-motion\`, keep mobile GPU cost low, and avoid adding additional WebGL renderers for individual sections.

## Styling conventions

- \`.font-heading\` uses Bebas Neue; \`.font-paragraph\` uses Montserrat. Both are defined globally in \`Layout.astro\`.
- The current visual direction uses deep navy, nebula blue, violet, cyan, and restrained warm highlights.
- Prefer the existing global utilities and component styles before adding another styling system.

## Cloudflare Pages deployment

Hakooi is deployed as a static Astro site on **Cloudflare Pages**.

| Setting | Value |
|---|---|
| Framework preset | Astro |
| Root directory | \`/\` (repository root) |
| Build command | \`npm run build\` |
| Build output directory | \`dist\` |
| Node.js | Pinned by \`.node-version\` |

- \`public/_headers\` is copied into the build output and defines Cloudflare Pages response headers.
- The Astro configuration uses static output; no Cloudflare adapter or Wrangler configuration is needed for this static site.
- Cloudflare Pages Git integration can create preview deployments for non-production branches when branch previews are enabled.
- The production branch is configured in the Cloudflare Pages dashboard (expected: \`main\`).

Vercel deployment configuration is not part of this repository. Removing Vercel-specific files does **not** disable a separately connected Vercel Git integration; that connection must be disabled in the Vercel project or GitHub app settings.
