# faberlang.dev Implementer Notes

- This is a **public repository**. Never reference internal hostnames, private runner names, or private compiler internals in prose, scripts, commit messages, or PR descriptions.
- Keep `src/`, `static/`, `skills/`, and `dist/` in sync: after editing `src/en-US/`, `static/`, or `generator/`, run `bash generator/scripts/build-site.sh --faber "$FABER_BIN"` so `dist/` and `skills/` are rebuilt and all gates pass before committing.
- Verify Faber code blocks with `RADIX="$FABER_BIN" bash generator/scripts/validate-fences.sh <path>` and run generator unit tests with `python3 -m unittest discover -s generator/scripts -p '*_test.py'`.
- Do not edit `dist/` by hand; let `build-site.sh` render it.
- Keep `README.md` / `AGENTS.md` / prose accurate to what the compiler currently does (present tense; no speculative "will" claims).
- Live deploys trigger only on `vX.Y.Z` tag pushes; `main` is staging.
