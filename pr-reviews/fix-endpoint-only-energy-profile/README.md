# Endpoint-only energy profiles

[Issue #1588](https://github.com/Ameyanagi/ReShiki/issues/1588)

The offscreen captures use the reported SN2 drawing and the two endpoint energies, 0.0 and −8.6 kcal/mol. Both revisions were rendered with hydrogen labels refreshed, on macOS arm64, in light and dark at 1280 × 820 and 1024 × 700.

- Before application commit `0079e695b099298cfabadc52a09339ff24c2a863`
- After application commit `893e337ae64623c2977c687bcc5976a79e787f78`
- Paired drag audit across five profile cases and 300 warm frames per revision. Peak frame time was 2.63 ms before and 2.45 ms after.
