# L9 H1 hypothetical extension

Q30 treats the lifting instant and the next 86,400 seconds as inclusive. Release before lifting is forbidden. While lifting is absent, the unpublished duty remains outstanding. Missing the deadline violates the duty. Without an embargo only publication at zero satisfies it, regardless of lifting time. Lean distinguishes absent publication before comparing timestamps.

Edit and test elapsed 23 s (22:19:39–22:20:02 UTC, after reading and baseline). No existing proofs changed. One new proof repair and one retry replaced unavailable split_ifs with repeated split and omega. Model.lean compiled, Check.lean and Variants.lean passed. The two new theorems prove lifting independence and the exact window using only standard Lean axioms. Ten Q30 examples passed. The README smoke batch for Q1–29 matched its pre-edit output. Appending Q30 at lift + 86400 and + 86401 returned 3 and 4.

Explanation and measurement write-up took 8 s (22:20:02–22:20:10 UTC).
