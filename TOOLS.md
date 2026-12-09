# Tools

- Python 3: runs the transcript-based demo and compile check.
- Python standard-library `argparse` and `re`: handle command-line options and parse policy rows.
- PowerShell: captures the actual demo output and checks whether Tesseract is available on `PATH`.
- Git: tracks the project changes and publishes the commit.
- GitHub CLI (`gh`): manages repository metadata and verifies the public repository.
- Tesseract: optional image OCR dependency; it was not available on `PATH` and was not used for this run.
