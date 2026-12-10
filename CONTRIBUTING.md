# Contributing

Thank you for improving the Active Inference Textbook repository.

## Scope

This repository holds the reading group's plan, study notebooks, and
reproducibility scripts. Ground contributions in the published book and
behavior that can be verified from the repository. [MIT Press edition](https://doi.org/10.7551/mitpress/12441.001.0001)

## Before opening a change

1. Read `README.md` and the relevant source file or notebook.
2. Keep the publisher PDF and full-text extracts outside the repository.
3. Do not add private material, credentials, or unrelated files.
4. For documentation or metadata changes, check relative links and paths.

## Verification

Run the checks relevant to your change:

```bash
./run.sh --list   # every arm and its exact command
./run.sh fast     # lint + tests + docs
COURSES_ROOT=/absolute/path/to/qualified/courses ./run.sh full
```

The education arm needs the actual qualified courses source and is excluded from
hermetic `fast`. CI does not yet deliver that producer; local bounded evidence
is not a green hosted workflow or full-gate result. See [validation](docs/development/validation.md).

The cleaner reports integrity checks on explicitly selected local files.
[Local plaintext workflow](docs/guides/plaintext-content.md)

The Julia suite uses the same `vfe_model.jl` as the notebook. It checks model
behavior headlessly. Open the notebook in Pluto to review its controls and plots.

For `Chapters/03_blanket.ipynb`, execute its three code cells in a Python 3
kernel and confirm that the assertions pass. The notebook uses only Python's
standard library.

## Pull requests

Describe what changed, why it is grounded in the repository, and which checks
were run. Keep commits focused; use a conventional prefix such as `docs:`,
`fix:`, or `test:` where practical.

## Licensing

By contributing original material, you agree to make it available under
[CC BY 4.0](LICENSE). Record the source and applicable permissions for any
third-party material you propose to add. [Textbook provenance and citation](README.md#provenance-and-citation)
