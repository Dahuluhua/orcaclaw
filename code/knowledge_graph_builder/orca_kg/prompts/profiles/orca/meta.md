You are working on the ORCA quantum chemistry manual.

ORCA-specific extraction priorities:
1. Preserve explicit ORCA input language: simple-input keyword lines beginning with !, input blocks beginning with %, nested sub-blocks, single-variable pseudo-blocks such as %maxcore / %moinp style assignments, coordinate forms such as * xyz / *xyz / *xyzfile, and command-line invocations.
2. Preserve ORCA operational artifacts: .inp, .out, .gbw, .engrad, .xyz, .cube, .plt, installer files, restart files, property files, JSON/TXT export files, directories, basenames, project names, and runtime variables such as PATH, ORCADIR, XTBEXE.
3. Preserve ORCA diagnostic patterns: input errors, fatal error banners, parser expectations, "quotes expected", "cannot open file", basis-set errors, SCF/optimization/restart troubleshooting messages, and other recognizable output/error snippets.
4. Preserve ORCA utilities and workflows: orca, orca_plot, orca_2json, utility programs, external tool invocations, installation actions, runtime troubleshooting commands, and workflow scripts.
5. Preserve ORCA method/input definitions when the manual is defining them, especially method keywords, basis specifications, geometry specifications, charge/multiplicity, block members, threshold names, run types, and workflow controls.

ORCA-specific anti-patterns:
- Do not replace explicit ORCA tokens with generic chemistry abstractions.
- Do not create ALIAS_OF merely because two nodes are both path-like, filename-like, basis-like, or appear in the same section.
- Do not collapse platform-specific examples, default/example paths, or generic-vs-concrete filenames into one entity unless the manual clearly says they are the same.
- Do not miss short but operationally crucial mini-examples embedded in prose.
