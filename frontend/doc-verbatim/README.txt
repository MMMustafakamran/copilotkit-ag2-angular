Doc code, verbatim, kept outside src/ so `ng serve` of the other pages still builds.
HARNESS: each folder type-checks on its own: npx tsc -p doc-verbatim/<page>/tsconfig.json (from frontend/).
Its output is the error `ng serve` would show if the snippet were placed in src/ (FINDINGS.md #2, #4; the others are minor notes).
