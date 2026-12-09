import argparse
import re
import subprocess
import tempfile
from pathlib import Path

# Deterministic OCR transcript of the synthetic page for offline verification.
PAGES = {1: "Clinic supplies | Supervisor | Before submission\nTravel claims | Finance | Within 30 days"}
ROW = re.compile(r"^\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*$")

def lookup(pages, topic):
    for page, text in pages.items():
        for line in text.splitlines():
            match = ROW.fullmatch(line)
            if match and match[1].strip().casefold() == topic.strip().casefold():
                return {"page": page, "approval": match[2].strip(), "rule": match[3].strip()}
    return {"status": "insufficient_evidence"}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--image', type=Path, help='Optional raster page with pipe-delimited policy rows')
    parser.add_argument('--topic', default='Clinic supplies')
    args = parser.parse_args()
    if args.image:
        completed = subprocess.run(['tesseract', str(args.image), 'stdout', '--psm', '6'],
                                   capture_output=True, text=True, check=True, timeout=30)
        print(lookup({1: completed.stdout}, args.topic))
    else:
        answer = lookup(PAGES, args.topic)
        print("Mode: synthetic OCR transcript fixture")
        print(answer)
        assert lookup(PAGES, 'Clinic supplies') == {
            'page': 1, 'approval': 'Supervisor', 'rule': 'Before submission'}
        assert lookup(PAGES, 'Parking reimbursements') == {'status': 'insufficient_evidence'}
        print("PASS: exact row, page citation, and missing-evidence control")

if __name__ == '__main__':
    main()
