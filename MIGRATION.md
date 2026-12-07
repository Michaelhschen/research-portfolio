# Consolidation record

On 7 December 2026, the public research projects were collected under this repository so readers can use one portfolio URL. Each project retains its own folder and research documentation. This is an organizational change, not a new research result or a new validation run.

## Source snapshots

| Source repository | Source commit | Destination |
| --- | --- | --- |
| `Michaelhschen/seniorhonorsthesis` | `28e1522f04c6378c81914825cea829f167828551` | `projects/senior-honors-thesis/` |
| `Michaelhschen/gdp-nowcast-evaluation` | `ba2fd46612108a28493065bfe14b0a83de7c16f1` | `projects/gdp-nowcast-evaluation/` |
| `Michaelhschen/ai-labor-frictions` | `fc28b03beaab8776c4578b2449539ce4c5bbc171` | `projects/ai-labor-frictions/` |
| `Michaelhschen/low-altitude-economy` | `7a8f0aaa0d8bcc678ad9a2b9f4c5ade031fe8fa8` | `projects/low-altitude-economy/` |

The portfolio index before consolidation was commit `431c1bf5bd76cc0cfb7f99a7ee3b236a968e4c63` in `Michaelhschen/research-portfolio`.

## What changed

- Selected project files were copied from the exact default-branch snapshots listed above, with file bytes checked against the source Git blob identifiers. Three legacy source workbooks with undocumented redistribution rights were omitted from this public snapshot; their source identifiers remain in the manifest.
- The root README now links to folders in this repository and states evidence and documentation standards.
- The labor project's run instruction now refers to its project directory.
- The aviation citation URLs now identify its folder in this repository. The archived paper PDF and review notes are unchanged.
- This file, a release checklist, a root ignore file, and a machine-readable migration manifest were added.

The import does not merge or rewrite the source repositories' Git histories. Source repository names and commit identifiers above record provenance. Historical documentation that refers to a "repository root" or its history refers to the original project; within this portfolio, use that project's folder as the working directory unless its own instructions say otherwise.

## Verification and limits

The [migration manifest](docs/migration-manifest.json) maps each imported file to its source path and commit, its Git blob identifier, its SHA-256 digest, and its destination. It records the small documentation changes explicitly. No research estimates were recalculated during consolidation.

The source trees contain no submodules, symlinks, or GitHub Actions workflows. A pattern-based credential review found three documented placeholder values and no apparent live credential. This is a limited review of the current files, not a guarantee about every historical commit or every third-party data right.

Three legacy source workbooks outside the V2.1 release were omitted because this collection does not establish permission to redistribute them. See the thesis [data-access note](projects/senior-honors-thesis/DATA_ACCESS.md) for the exact filenames and provider links. The V2.1 README and DATA_REQUIREMENTS describe the other intentionally omitted inputs needed for historical reproduction.

No blanket software or data license is added by this consolidation. Existing project attribution and third-party source notices remain applicable.
