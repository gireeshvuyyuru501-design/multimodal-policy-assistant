# Multimodal Policy Assistant

Raster-page text and row extraction, page citations, and abstention. Optional Tesseract integration.

## Run and verify

Use Python 3.10 or newer. From this folder run:

```powershell
python demo.py
```

The default run uses the Python standard library and synthetic data. It raises an error if a check fails.

## Verified demo output

```text
Mode: synthetic OCR transcript fixture
{'page': 1, 'approval': 'Supervisor', 'rule': 'Before submission'}
PASS: exact row, page citation, and missing-evidence control
```

## Scope

Default verification uses a synthetic OCR transcript. Optional --image invokes local Tesseract on a user-provided raster page. PDF rendering, field confidence, and general layout extraction are outside this demo.

## Publish

Follow [COPILOT_HANDOFF.md](COPILOT_HANDOFF.md).

## Verified OCR run

With Tesseract on PATH, run `python demo.py --image sample-policy-page.png`. The included synthetic raster page returned page 1, Supervisor, and Before submission.
