#!/usr/bin/env python3
"""Extract page-marked text from scenario PDFs for matrix verification.

Read-only with respect to the PDFs. Writes one UTF-8 text file per PDF into the
requested output directory, which must sit inside the repository and should stay
outside the PDF ingestion directory.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from pypdf import PdfReader


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-dir", required=True, help="Directory containing scenario PDFs")
    parser.add_argument("--out-dir", required=True, help="Directory for page-marked text files")
    parser.add_argument("--repo-root", default=".", help="Repository root (default: current directory)")
    args = parser.parse_args(argv)

    repo = Path(args.repo_root).resolve()
    pdf_dir = (repo / args.pdf_dir).resolve()
    out_dir = (repo / args.out_dir).resolve()

    if not pdf_dir.is_dir():
        print("error: PDF directory not found: {}".format(pdf_dir), file=sys.stderr)
        return 2
    if not out_dir.is_relative_to(repo):
        print("error: output directory must be inside the repository: {}".format(repo), file=sys.stderr)
        return 2

    pdfs = sorted(pdf_dir.glob("*.pdf"))
    if not pdfs:
        print("error: no PDFs found in {}".format(pdf_dir), file=sys.stderr)
        return 2

    out_dir.mkdir(parents=True, exist_ok=True)
    documents = []
    for pdf in pdfs:
        reader = PdfReader(str(pdf))
        chunks = []
        characters = 0
        for number, page in enumerate(reader.pages, 1):
            text = page.extract_text() or ""
            characters += len(text)
            chunks.append("===== PAGE {} =====\n{}".format(number, text))
        target = out_dir / (pdf.stem + ".txt")
        target.write_text("\n\n".join(chunks).rstrip() + "\n", encoding="utf-8")
        documents.append(
            {
                "pdf": str(pdf.relative_to(repo)),
                "pages": len(reader.pages),
                "characters": characters,
                "text": str(target.relative_to(repo)),
            }
        )

    print(
        json.dumps(
            {
                "pdf_dir": str(pdf_dir.relative_to(repo)),
                "out_dir": str(out_dir.relative_to(repo)),
                "documents": documents,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
