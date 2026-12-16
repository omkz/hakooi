# Jagad Raya — Cinematic Homepage Storyboard

## Creative direction

A restrained dark-fantasy atmosphere grounded in Yogyakarta and Javanese architecture: Joglo timber, Merapi-like volcanic ridgelines, mist, moonlight, warm practical lanterns, and a quiet human presence. The reference is cinematic mood and pacing, not a reproduction of any existing show's locations, costumes, or imagery.

## One shared scene

\`src/components/JagadRayaScene.astro\` owns the only WebGL canvas on the homepage. It is fixed behind the HTML sections. The camera path and atmosphere respond to the full-page scroll position.

## Scroll sequence

| Progress | Beat | Camera and atmosphere |
|---|---|---|
| 0–20% | Dusk / establishing | The figure occupies the right-hand foreground against the open pendopo and volcanic ridges. On portrait screens, the camera frames it closer to center. |
| 20–45% | The approach | Camera advances toward the Joglo. Mountain depth and valley mist become clearer. |
| 45–65% | Night / arrival | Camera reaches the pavilion forecourt. Carved timber details, the roof finial, moonlight and lantern halos define the pendopo. |
| 65–82% | Ember | Warm lantern light and restrained rising embers briefly take over the palette. |
| 82–100% | Dawn | The atmosphere warms again; the camera settles closer to the Blender-authored cross-legged seated character and pavilion, keeping the full seated posture in frame. |

## Continuous motion

- GLSL mist drifts at multiple depths and speeds; low valley fireflies fade in during night and fade out toward dawn.
- Tree canopies and foreground ferns sway subtly; trunks and the pavilion remain stable.
- Lantern flames flicker, point lights respond, and soft sprite halos add a restrained practical glow.
- Birds cross the distant skyline.
- A seated character wears charcoal clothing, a Sogan-inspired patterned sarong and blangkon-inspired headwear. Its three-joint rig plays the subtle five-second `QuietBreathing` loop.
- A small number of embers rise during the ember phase.

## Motion and performance rules

- Camera movement is scroll-led; automatic idle movement is deliberately minimal.
- No constant object wobble, spinning architecture, fast particles, or aggressive bloom.
- One renderer only; lazy-load Three.js, cap DPR, disable real-time shadows on mobile, pause while the document is hidden, and respect \`prefers-reduced-motion\`.
- The original character GLB is loaded asynchronously; the existing procedural silhouette is retained during loading or if the model request fails. Both desktop and mobile use the same 289,136-byte asset. Rebuild with `blender -b --python scripts/create_jagad_figure.py -- public/models/jagad-raya-figure.glb`.
- Keep section backgrounds dark and translucent enough for the scene to read without compromising text contrast. The static fallback still represents the opening composition and is rendered from the original character and an approximation of the procedural landscape; source: `scripts/render_jagad_fallback.py`.
