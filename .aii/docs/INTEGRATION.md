# InstituteOS integration — Parr_et_al_2022_ActInf_Textbook

## Identity

| Field | Value |
| --- | --- |
| Repository | `ActiveInferenceInstitute/Parr_et_al_2022_ActInf_Textbook` |
| Affiliation | `institute` |
| Category | `education` |
| Status | `active` |
| Maturity | `released` |
| Steward | Active Inference Institute |
| Default branch | `main` |
| Current release | — |
| License | `CC-BY-4.0` |
| Citation | Active Inference Institute — Parr_et_al_2022_ActInf_Textbook. |

## Federation

| Setting | Value |
| --- | --- |
| Dashboard mode | `repos` |
| Analytics | `true` |
| Dashboard | `true` |
| Sync policy | `pull` |
| Registries | — |
| Tags | parr, 2022, actinf, textbook, julia |

## Ecosystem relations

| Repository | Relation | Note |
| --- | --- | --- |
| `ActiveInferenceInstitute/InstituteOS` | `referenced-by` | Federated via the InstituteOS .aii manifest. |
| `ActiveInferenceInstitute/Active_Inference_Ontology` | `references` | Uses Active Inference Ontology terms. |
| `ActiveInferenceInstitute/ActiveInferenceJournal` | `referenced-by` | Featured in Institute materials. |
| `ActiveInferenceInstitute/Generalized_Notation_Notation` | `references` | Related-resources signposting only; this repository declares no GNN document. |

## Key artifacts

| Path | Kind | Description |
| --- | --- | --- |
| `README.md` | `doc` | Repository overview. |
| `LICENSE` | `doc` | CC BY 4.0 license for original Institute contributions. |
| `docs/guides/reading-plan.md` | `doc` | Reading-group objectives and publisher link for the ten chapters. |
| `Chapters/VFE.jl` | `code` | Pluto.jl notebook - Variational Free Energy Simulator. |
| `Chapters/test_vfe.jl` | `test` | Julia regression tests for the VFE simulator. |
| `Chapters/03_blanket.ipynb` | `notebook` | Chapter 3 (Markov blankets) Jupyter notes. |
| `scripts/clean_plaintext.py` | `tool` | Optional cleaner for locally supplied extracts. |
| `run.sh` | `tool` | Single gate entry point; the CI workflow calls its arms. |
| `scripts/lint_sources.py` | `tool` | Lint arm - tracked Python compiles, tracked JSON/notebooks parse. |
| `scripts/check_docs.py` | `tool` | Docs arm - relative links resolve and docs/ pages are indexed. |
| `scripts/check_gnn_conformance.py` | `tool` | GNN arm - pinned parser conformance read from .github/gnn-pin.json. |
| `scripts/gate_report.py` | `tool` | Report arm - writes docs/_generated/GATES.md with measured wall times. |
| `docs` | `doc` | Documentation hub, flat index, and topic guides (plaintext content, chapters, validation). |
| `docs/documentation-index.md` | `doc` | Index of the long-lived documentation. |
| `docs/development/validation.md` | `doc` | Validation entry points and gate coverage. |
| `docs/guides/chapters.md` | `doc` | Computational notes and how to run them. |
| `docs/guides/plaintext-content.md` | `doc` | Textbook extract provenance, workflow, and integrity checks. |
| `docs/_generated/GATES.md` | `doc` | Generated measurements for the validation gates. |
| `docs/manuscript` | `doc` | Source edition of the textbook manuscript and render notes. |
| `specs/education/parr-2022.json` | `data` | Education bundle declaration for the courses producer. |
| `education-contract.json` | `metadata` | Education member contract consumed by the courses producer. |
| `skills` | `doc` | Portable agent skill bundle. |
| `.github/GNN.md` | `doc` | Pinned GNN conformance scope. |
| `.github/workflows/ci.yml` | `code` | CI workflow calling the ./run.sh arms (lint, tests, docs, vfe, gnn). |
| `CONTRIBUTING.md` | `doc` | Contribution scope, conventions, and verification commands. |
| `CITATION.cff` | `doc` | Machine-readable citation metadata for the textbook and this repository. |
| `TODO.md` | `doc` | Dated documentation backlog with open and deferred items. |
| `AGENTS.md` | `doc` | Agent guidance. |
| `REVIEW_LOG_2026-08-02.md` | `doc` | Repository artifact. |
| `REVIEW_LOG_2026-11-01.md` | `doc` | Repository artifact. |
| `REVIEW_LOG_2026-11-12.md` | `doc` | Repository artifact. |

## Portable tasks

| Task | Command | Working directory | Description |
| --- | --- | --- | --- |
| `inventory` | `git ls-files` | `.` | List tracked files. |

## Validation

```bash
python -m aii_platform.aii_sidecar.validate <repo> --completeness
python -m aii_platform.aii_sidecar docs <repo> --overwrite
python -m aii_platform.aii_sidecar.run <repo> --list
```

The sidecar is valid when `validate` prints `OK` and reports no missing artifact,
manifest, link, or declared-doc path. Completeness is a curation target, not a
runtime requirement.

## Data boundary

This sidecar carries metadata only. It does not grant execution permission, does not
replace the repository's own documentation, and must not be used to move private
content into a public repository. Task execution is limited to trusted checkouts.
