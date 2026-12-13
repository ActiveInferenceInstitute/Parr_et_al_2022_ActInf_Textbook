# Verification and reproducibility

`./run.sh --list` prints the actual gate registry. `./run.sh fast` exercises
Python and JSON linting, hermetic regressions, and local Markdown links. The
VFE arm uses Julia directly for headless model checks.
To inspect the interactive notebook, open `Chapters/VFE.jl` in Pluto using
its embedded dependency manifest. That is a distinct interactive check.

Cleaner regression cases address retained character order, wrap stability,
ambiguous lines and report-only byte preservation. The educational membership
arm requires an explicit qualified courses checkout and records the producer and
member roots. The GNN arm independently uses its pinned upstream parser. Those
external prerequisites are outside the hermetic fast gate.

The paper values script calls the same Julia model used by Pluto and writes
the joint weights, the complete free-energy grid, boundary cases and a
one-step sensor comparison. The independent Python calculation reconstructs
the observed curve using the posterior divergence and recomputes the future
terms from entropy identities. The figure manifest binds each image to the
input table and drawing code. The final check compares pixels in the PDF
with the source images and verifies their order and digests in the HTML reader.
