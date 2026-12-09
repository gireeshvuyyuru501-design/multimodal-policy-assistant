# Multimodal Policy Assistant

A local demonstration of extracting a policy row from page text, citing its page, and abstaining when the requested evidence is missing.

## Tech stack

- Python 3.10+
- Python standard library: `argparse`, `re`, and `subprocess`
- Optional local Tesseract OCR integration for image input

## Run

From this project folder:

```powershell
python demo.py
```

## Verified result

The transcript-based demo passed: it returned page 1, Supervisor approval, and the rule Before submission, and confirmed the missing-evidence control. `python -m compileall -q demo.py` also passed.

Actual captured terminal output: [demo/demo-output.txt](demo/demo-output.txt).

## Scope

The passing default run uses a deterministic synthetic OCR transcript, not live image OCR. The optional image OCR check is pending because Tesseract is not available on `PATH` in this environment. If installed, run `python demo.py --image sample-policy-page.png`. PDF rendering, confidence estimates, and general layout extraction are outside this demo.
