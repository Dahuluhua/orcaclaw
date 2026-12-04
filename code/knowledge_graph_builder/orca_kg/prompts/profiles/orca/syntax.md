For ORCA syntax extraction, explicitly look for and preserve:

A. ORCA input-language structure
- ! simple-input keywords and combinations
- % input blocks and nested sub-blocks
- single-variable pseudo-block assignments such as %maxcore, %moinp, %base-like forms
- block members such as method/basis/SCF/grid/plot/MD settings
- keyword/value forms with or without '='
- arrays, indices, quoted strings, aliases, block open/close with end
- coordinate input forms such as * xyz charge mult, *xyz, * xyzfile, external coordinate file forms

B. Command-line and utility syntax
- orca input.inp > output.out
- mpirun / MPI-related launch forms
- which orca / where orca / tail -f / utility invocations such as orca_plot my.gbw -i
- program-specific arguments (-i, -m, etc.) and interactive command menus when they behave like operational syntax

C. Formal file/path/parameter slots
- filenames and extensions when part of syntax or usage
- directories, full paths, basenames, project names, placeholders like <path>, <keyword>, <block_name>, <line_number>, <input_file>, <previous_keyword>
- numeric/value slots such as memory, process count, orbital number, charge, multiplicity, stride, threshold

D. Diagnostic syntax evidence
- parser expectations and malformed forms
- exact or near-exact error strings revealing expected tokens, missing end, missing quotes, unknown identifiers, unrecognized keywords, cannot-open-file diagnostics

Typing heuristics for ORCA:
- SyntaxCommand: !keywords, shell commands, utility executable names, command heads
- SyntaxBlock: %scf, %coords, %plots, %mdci, %basis, etc.
- SyntaxOption: named members/settings inside blocks or command flags
- SyntaxParameter: filenames, paths, placeholders, values, argument slots, thresholds, counters
- SyntaxPattern: full reusable line or multi-line structure, especially input mini-snippets and diagnostic message patterns

When a line is simultaneously an example and a syntax pattern, preserve the syntax structure rather than abstracting it away.
