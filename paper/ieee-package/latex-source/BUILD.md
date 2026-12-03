# Build

From the extracted source directory, run:

```sh
latexmk -pdf main.tex
latexmk -pdf supplement.tex
```

The supplement uses the main build's auxiliary file for cross-references. The build uses TeX Live with IEEEtran, BibTeX, TikZ and PGFPlots. The verification build used pdfTeX 1.40.25.

The build is cross-checked by page count and extracted text. PDF bytes may vary with the TeX toolchain and build timestamp. The release metadata records the hashes of the distributed PDFs.
