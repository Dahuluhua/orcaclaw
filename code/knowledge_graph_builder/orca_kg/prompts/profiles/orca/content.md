For ORCA content extraction, prioritize these semantic categories:
- software/runtime concepts: installation, path setup, environment variables, parallel execution, restart behavior, output generation, memory/disk usage, utility-program roles, property-file semantics, workflow automation
- calculation-definition concepts when the section explains them: run type, method family, basis set role, auxiliary basis, geometry specification, charge, multiplicity, SCF controls, solvation model, symmetry, fragment definition, initial guess, restart strategy
- troubleshooting concepts: failure mode, cause, warning, fix, recommendation, diagnostic step, workflow step
- tools/programs/modules: ORCA itself, helper programs, utility executables, external viewers/interfaces
- file and variable semantics: .inp/.out/.gbw/.engrad/.xyz/.cube/.plt/.json/.txt, PATH, ORCADIR, XTBEXE, project basename, installation directory

Be conservative about generic chemistry concepts unless the section is truly explanatory.
If the section is really about a concrete ORCA artifact (keyword, block, file, error, procedure), preserve that artifact rather than producing a vague scientific concept.

Good ORCA content nodes often include:
- Problem: "out of memory", "disk full", "orbitals not found", "incorrect input file syntax"
- Solution: "delete old outputs", "check PATH", "use a different basis", "assign basis via NewGTO"
- Warning: defaults may hide missing method/basis, AutoAux may cause linear dependence, single-reference methods may be unreliable, etc.
- WorkflowStep: verify geometry/charge/spin, inspect last lines of output, rename/copy GBW, rerun with changed input, generate plot, export JSON
