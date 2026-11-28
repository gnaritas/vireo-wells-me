# DEPLOY — vireo-wells-me (Vireo, Wells ME)

- Live demo: https://vireo-wells-me-demo.up.railway.app (noindex meta + X-Robots-Tag on every response)
- Railway: project `vireo-wells-me` / id `6bd7b850-017c-47dc-bfc3-7e55e0009fb8`, service id `c8082914-790a-4c07-b628-7fd2fc02764b`, ws "Ramon Leon's Projects"
- GH: https://github.com/gnaritas/vireo-wells-me (public, no secrets)
- Pages: index, menu, new-american-dinner-wells, cocktail-bar-wells, visit, contact, privacy, 404, thanks (9)
- Form relay: POST /contact → Brevo v3 HTTP API (htmlContent) → lane mailbox; 303 → /thanks; BREVO_API_KEY via railway variable (xkeysib clean extract)
- Funnel: GET /open?t=<token> 200 image/gif 43B; server.js emits OPEN/CONTACT JSON log lines for funnel_aggregate
- Gates: _verify PASS live; curl walk 17/17; render sweep 18 shots overflow_px 0; vision battery adjudicated (see evidence.json)
- Facts: GBP + own FB Page intro + Portland Food Map digest (re-extracted 2026-11-27). Zero invented claims.
- Pitch: recipient America/New_York; send window 07:00–17:00 shop-local; owner email info@vireorestaurant.com (FB Page intro provenance).
