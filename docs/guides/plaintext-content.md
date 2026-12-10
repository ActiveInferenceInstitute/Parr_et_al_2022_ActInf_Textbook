# Work with local textbook extracts

Read the textbook from the publisher and keep any full-text extracts you are
permitted to create in a local directory outside the repository.
[MIT Press open-access edition](https://doi.org/10.7551/mitpress/12441.001.0001)

## Inspect and clean UTF-8 files

Point the optional cleaner at the directory containing your `.txt` files.
The first command reports what it would change. Review the report before
using `--apply`, which overwrites the selected files.

```bash
python3 scripts/clean_plaintext.py /path/to/extracts
python3 scripts/clean_plaintext.py /path/to/extracts --apply
./run.sh plaintext
```

The cleaner removes recognized MIT Press download footers and explicit positive
decimal page labels such as `Page 4` and `Page 4 of 9`. It retains bare integers,
Roman numerals, mixed notation, and inline page references. If wrapping could
turn part of a prose line into a standalone footer or page label, it leaves the
line intact.

The report checks that the non-whitespace character count changes only by the
characters in recognized removals. Compare the text with the publisher edition
when mathematical notation or layout matters. The `plaintext` arm exercises
the cleaner on synthetic fixtures. [Validation](../development/validation.md)
