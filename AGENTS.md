# tplink-deco-api agent instructions

This is a reusable Python SDK for TP-Link Deco's internal API, not the record of
Jeremy's household network. Read `CODE_STYLE.md` completely before creating,
renaming, or restructuring code. `CLAUDE.md` contains the concise project
workflow and downstream compatibility warning.

- Keep site-specific experiments, topology, credentials, captures, and router
  operations in the sibling `home-network` repository. Changes here must model
  generic Deco behavior and remain suitable for upstream use.
- Preserve the public API re-exported by `tplink_deco_api/__init__.py`. Coordinate
  breaking changes and version bumps with the downstream `ha-tplink-deco`
  integration described in `CLAUDE.md`.
- Never log or commit passwords, session material, decrypted private payloads,
  `.env`, or captured responses containing household data.
- Unit tests must remain network-free. Access to a real router is opt-in through
  the documented integration-test flags and requires explicit task scope before
  making live configuration changes.
- After code changes, run formatting/lint/type checks and then tests:

  ```sh
  uv run ruff format . && uv run ruff check . --fix && uv run mypy src
  uv run pytest
  ```

- Follow Conventional Commits when committing. Do not manually change the
  package version; release-please owns releases and `CHANGELOG.md` updates.
