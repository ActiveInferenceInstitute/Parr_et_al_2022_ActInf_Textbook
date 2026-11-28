# Verification and reproducibility

`./run.sh --list` prints the actual gate registry. `./run.sh fast` exercises
Python and JSON linting, hermetic regressions, report-only corpus checks and local
Markdown links. The VFE arm uses Julia directly and does not require Pluto.
To inspect the interactive notebook, open `Chapters/VFE.jl` in Pluto using
its embedded dependency manifest. That is a distinct interactive check.

Cleaner regression cases address retained character order, wrap stability,
ambiguous lines and report-only byte preservation. The educational membership
arm requires an explicit qualified courses checkout and records the producer and
member roots. The GNN arm independently uses its pinned upstream parser. Those
external prerequisites are outside the hermetic fast gate.
