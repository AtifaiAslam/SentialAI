# Troubleshooting

- If Redis is unavailable, cached responses degrade gracefully.
- If Postgres is unavailable, inference still works but analytics persistence is limited.
- If model downloads are blocked, the heuristic fallback remains active.
