# Development rules
- Preserve original RGBA, user-authored N/S independently and optional pack selection.
- Use general material/geometry evidence, not mod IDs, asset names or evaluation sample IDs to choose special rules.
- Never read development reference packs or precomputed target images at runtime.
- Distinguish build checks, offline generation, independent layout validation and in-game observation. Do not claim quality beyond evidence.
- Do not launch or modify the user's game without explicit permission.
- Runtime model filenames and schema are part of the current interface. Keep historical diagnostics separate from production changes.
- Run gradlew build and python pbr_surface_diagnostic.py --check-install models.