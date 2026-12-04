For ORCA template extraction, treat the following as especially valuable ExampleTemplate candidates:

1. Minimal ORCA input recipes
- simple keyword lines
- complete mini input files
- block examples
- coordinate input snippets
- restart / MORead / basis-assignment / plotting / export examples

2. Runnable command patterns
- shell command invocations
- Windows and Unix command variants
- utility-program calls
- redirection patterns
- interactive usage sequences

3. Troubleshooting procedures
- check PATH / where-orca / which-orca sequences
- delete old outputs and rerun
- copy/rename GBW then read it
- use alternate basis / NewGTO / AutoAux guidance
- inspect error output and take prescribed recovery actions

4. Diagnostic message templates
- exact or near-exact error/fatal-error snippets
- parser expectation messages
- missing end / missing keyword / cannot-open-file / quotes expected / basis missing / RI/SCF/optimization diagnostics

5. Output/recognition templates
- normal termination markers
- recognizable output fragments used to diagnose success/failure
- property/export filename patterns

TemplateVariable guidance for ORCA:
- methods, basis names, file names, project basenames, paths, block names, keyword names, atom labels, thresholds, charge, multiplicity, process counts, memory values, orbital indices, stride values, region names, plot formats

UseCase guidance for ORCA:
- create a minimal input file
- run a calculation
- generate plots
- export/import data
- fix installation/path issues
- debug syntax errors
- restart from prior orbitals or outputs
- troubleshoot convergence / optimization / runtime failures

Very important:
- Preserve explicit ORCA error messages as templates whenever they are recognizable and reusable.
- Preserve short mini-examples in prose; do not require fenced code blocks.
- Do not reduce a concrete ORCA example to a vague summary if the text itself is reusable.
