## Code Review Rules

- Flag broken links, disappearing legacy Diplo routes or heading IDs, and missing Korean search or PDF output for published pages. The PowerFlex pages are retired and should stay out of the Diplo catalog, search results and build.
- Flag any deployment path from a pull request or fork into the production runner. Production must use the verified upstream master build and preserve the archived Allo, Bronto and Cerato directories.
- Flag credentials, internal environment identifiers and customer data in a new screenshot or its metadata. Use the capture review process documented in docusaurus/README.md.
