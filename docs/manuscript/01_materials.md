# Materials and provenance

`ActInf_Textbook_2022.pdf` is the source publication. The checked-in text tree is
organized by chapter, with separate appendices and endnotes. It is generated and
should be regenerated through extraction and the cleaner. The Julia notebook, its
shared model, and the Jupyter chapter notes are reading-group authored derivations.
A reader should cite the textbook for its theoretical exposition and use the
repository revision when reporting results from these exercises.

The cleaner matches known publisher download lines and explicit positive-decimal
pagination lines before wrapping long text. It leaves standalone numbers, Roman
numerals and mixed scientific notation intact. Report-only execution compares the
observed non-whitespace count with the input count less the authorized removals.
When rewrapping could create a pathological standalone line, the cleaner retains
the original line so another cleaning pass cannot silently remove it.
