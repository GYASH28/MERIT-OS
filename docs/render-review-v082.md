# Render review environment — v0.8.2

Render reported the deployment `dep-dc66pu15efls73amviug` live at https://meritos-review.onrender.com. Free plan, Singapore region. Dedicated branch `render-review-v082`, gateway commit `a6a494a791b763bf9c2af0420e7a45ede83174c9`; manual deployment, automatic deploy disabled.

Only a generic read-only gateway is in the public branch. The exact synthetic HTML snapshot is supplied through service environment variables and checked against SHA-256 at startup. Access requires a dedicated review credential; it is not committed here. No writable API, employee data, local database, or signing keys are exposed. No production readiness claim.

Render build and service startup confirmed. Independent public HTTPS and authenticated end-to-end verification could not be completed from the development environment (DNS/network access unavailable). The user should open the preview in a browser; the existing remote verification script can be run from a network-enabled workstation. Free services may spin down. Production PostgreSQL, live integrations, enterprise authentication and formal accessibility validation remain separate gates.