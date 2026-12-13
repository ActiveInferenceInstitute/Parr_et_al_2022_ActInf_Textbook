# Parr et al. 2022 — documentation

Index of the documentation for the Active Inference Institute Textbook Group's
materials for the open-access textbook:

> Parr, T., Pezzulo, G., & Friston, K. J. (2022). *Active Inference: The Free
> Energy Principle in Mind, Brain, and Behavior*. MIT Press.
> ISBN 978-0-262-36997-8 · open-access edition
> [doi:10.7551/mitpress/12441.001.0001](https://doi.org/10.7551/mitpress/12441.001.0001).

Start with [`documentation-index.md`](documentation-index.md) — the flat index of
every long-lived document, kept current by the `docs` gate.

| Document | Use it for |
| --- | --- |
| [Documentation index](documentation-index.md) | Every long-lived document, in one list. |
| [Validation](development/validation.md) | The `./run.sh` arms, what each proves, and the CI jobs that call them. |
| [Gate measurements](_generated/GATES.md) | Generated: per-arm wall time and gate facts (`./run.sh report`). |
| [Reading plan](guides/reading-plan.md) | Chapter objectives and suggested study order. |
| [Local plaintext extracts](guides/plaintext-content.md) | Optional cleaner for local files and its integrity check. |
| [Chapters](guides/chapters.md) | Computational notes, shared `vfe_model.jl`, regression boundaries and interactive acceptance. |

## Running the gates

```bash
./run.sh --list   # every arm and its exact command
./run.sh fast     # lint + tests + docs
COURSES_ROOT=/absolute/path/to/qualified/courses ./run.sh full
```

## Status

- Use the gate measurements for the latest recorded repository checks.
  [Generated gate report](_generated/GATES.md)
- Use the publisher's DOI to access the book. [MIT Press open-access edition](https://doi.org/10.7551/mitpress/12441.001.0001)
- Review the simulator controls and plots in Pluto. [Pluto setup](guides/chapters.md#open-the-pluto-notebook)
- The repository deliberately has **no documentation site** (see
  [`../TODO.md`](../TODO.md) J1). This `docs/` tree is plain Markdown.

## Related

- [Repository README](../README.md) — inventory, run commands, and provenance.
- [Agent guidance](../AGENTS.md) — ground rules for automated contributors.
- [Contributing](../CONTRIBUTING.md) — scope, licensing, and verification.
- [Citation metadata](../CITATION.cff) — machine-readable citation record.

## Documentation by topic

- [Guides](guides/README.md)
- [Development](development/README.md)
- [Manuscript source and render](manuscript/README.md)

## Can the binary update be checked without a notebook?

Use the [binary inference exercise](manuscript/02_binary_inference.md) to
multiply each prior mass by the likelihood of the observation. The sum is
the evidence. For positive evidence, divide each product by the sum. For
zero evidence the model returns no posterior. The
[verification notes](manuscript/03_verification.md) explain how to check
both cases in Julia without opening Pluto.
