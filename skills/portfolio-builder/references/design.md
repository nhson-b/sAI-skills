# Design and motion rules

The template follows Emil Kowalski's design-engineering principles (https://github.com/emilkowalski/skills, skill `emil-design-eng`, MIT). Keep them when changing the page.

## Look
- Quiet and crisp: toned white `#fafaf9` and near-black `#111113`, grey for secondary text, one blue accent for focus rings only. No glowing or gradient color in the hero.
- Geist for text, Geist Mono for small labels. One type scale; emphasis by weight, not new sizes.
- Green tag = AI, blue tag = Human. The same colors as the business-audit map.
- Light and dark mode through `light-dark()` colors; the round switch next to the main button sets `data-theme` and remembers the choice.

## Motion
- Custom curves: `--ease-out: cubic-bezier(0.23,1,0.32,1)` for entering and pressing, `--ease-in-out` for moving. Never `ease-in`.
- Buttons and tiles press to `scale(0.97)` (0.95 for small round buttons) in about 160ms.
- UI motion under 300ms. The video view opens in 300ms and closes faster (200ms).
- Enter from `scale(0.96)` plus opacity, never from `scale(0)`.
- Stagger lists 30 to 80ms apart; reveals on scroll fire once.
- Tabs: the active highlight is a clipped copy of the tab row (`clip-path` transition), so the color change is seamless.
- Content swaps use a short opacity and `blur(2px)` crossfade.
- Hover effects only under `@media (hover:hover) and (pointer:fine)`.
- Only animate `transform`, `opacity`, `filter`, `clip-path` and colors.
- `prefers-reduced-motion`: keep fades, drop movement.

## Testimonial reel
- Square tiles (190px, 150px on phones) that scroll sideways inside their card, with snap, round arrow buttons and arrow keys.
- Click opens a wide 16:9 view, almost the page width, not full screen; the square video sits inside without cropping. Close with X, Esc or a click outside; focus returns to the tile.

## Check before publishing
Desktop and 390px wide, light and dark, a tab click, the reel arrows, the video view open and close, the theme switch. No script errors in the console.
