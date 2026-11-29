# Hardin’s recurrences for constant-stress arrays

Build the note from `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`) or run `pdflatex note.tex` twice with Latin Modern and the packages named in the preamble. The bibliography is in the main file.

Run `python3 verify.py` to compare the rectangular formula against exact counts from the original block condition for alphabet maxima 3–8, heights 2–10 and widths 2–4. The script checks the diagonal and slice recurrences in finite ranges, evaluates Hankel determinants, and compares the first 40 coefficients of the width-two and width-three generating functions. The note gives the all-index written proofs and identifies the Lean declarations and their scopes.

The note is licensed CC BY 4.0.
