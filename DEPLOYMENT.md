# Deployment

Hakooi is a static Astro website deployed with **Cloudflare Pages**.

## Cloudflare Pages build settings

Configure the Pages project with:

| Setting | Value |
|---|---|
| Framework preset | Astro |
| Production branch | \`main\` |
| Root directory | \`/\` |
| Build command | \`npm run build\` |
| Build output directory | \`dist\` |
| Node.js version | \`22.23.4\` (from \`.node-version\`) |

The repository root is the project root. Cloudflare Pages installs dependencies from \`package-lock.json\` and runs the build command.

## Preview deployments

Enable branch deployments in the Cloudflare Pages project. Pushes to non-production branches, including pull request branches, can then receive Cloudflare Pages preview URLs. The \`main\` branch remains the production branch.

## Response headers

Cloudflare Pages reads \`_headers\` from the published output directory. The source file is \`public/_headers\`; Astro copies it to \`dist/_headers\` during the build.

## Static output

This project uses Astro's static output. It does not require an Astro Cloudflare adapter, Pages Functions, or Wrangler for the current website.

## Vercel

Vercel-specific configuration has been removed from this repository. If Vercel continues to create deployments, disconnect \`omkz/hakooi\` from the Vercel project's Git integration or remove the repository's Vercel GitHub App access. That integration is managed outside the Git repository.
