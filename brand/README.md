# Artwork for the recipes

The [soundtrack example](../recipes/loop-a-soundtrack.md) on the front page
uses the same video and audio sockets as the editor. Each recipe has a
[diagram](../recipes/maps/loop-a-soundtrack.svg) that follows the numbers
in its connection table. A long line can supply several steps. A gap at a
crossing means the wires pass each other. The open rings mark connections.

## Update the artwork

1. Start with the [Nanoodle brand kit](https://branding.nanoodle.com/downloads/).
   The current release is 1.2.0. Check the file hashes against its manifest.
2. Copy `assets/connector.svg`, `components/icons.json` and `tokens/tokens.json`
   into a new versioned folder here. Keep those three files unchanged. The
   [icon library](https://branding.nanoodle.com/icons/) shows the step shapes
   and the [noodle guide](https://branding.nanoodle.com/noodles/) explains the colors.
3. Update the folder in `scripts/wiring.mjs` and the path and hashes in
   `test/wiring.test.mjs`. Run `npm run recipes` and `npm test` from the project root.
4. Compare the [three-step example](../recipes/maps/loop-a-soundtrack.svg),
   [a step with five inputs](../recipes/maps/edit-with-references.svg) and
   [a long, branching example](../recipes/maps/edit-after-edit.svg) at phone
   and desktop widths. Check names, numbers, color contrast and intersections.

The SVGs include their own paths, titles and text descriptions. They use
Manrope where installed and fall back to a local sans serif. Opening a
diagram requires no network requests for fonts, images or scripts.
