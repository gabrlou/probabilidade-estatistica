#!/usr/bin/env python3
"""
Compila qualquer arquivo .Rmd diretamente para .pdf usando o motor oficial
do RStudio (rmarkdown::render + knitr + pandoc + TinyTeX/pdflatex).

Uso (a partir da raiz do repositório):
    python3 docs/compilar_pdf.py                                  # compila o trabalho final
    python3 docs/compilar_pdf.py caminho/para/arquivo.Rmd         # compila qualquer .Rmd
"""
import os
import subprocess
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) > 1:
    RMD_PATH = os.path.abspath(sys.argv[1])
else:
    RMD_PATH = os.path.join(REPO_ROOT, "trabalho", "AT_Estatistica_Descritiva.Rmd")

r_cmd = (
    '.libPaths(c("~/Library/R/arm64/4.6/library", .libPaths())); '
    'Sys.setenv(PATH = paste(path.expand("~/Library/TinyTeX/bin/universal-darwin"), '
    'Sys.getenv("PATH"), sep = ":")); '
    f'rmarkdown::render({repr(RMD_PATH)}, quiet = FALSE)'
)

subprocess.run(["Rscript", "-e", r_cmd], check=True)
print(f"PDF gerado oficialmente via rmarkdown::render em: {os.path.splitext(RMD_PATH)[0]}.pdf")
