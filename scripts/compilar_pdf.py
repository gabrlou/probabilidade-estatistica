#!/usr/bin/env python3
"""
Compila qualquer arquivo .Rmd diretamente para .pdf usando o motor oficial
do RStudio (rmarkdown::render + knitr + pandoc + TinyTeX/pdflatex).

Multiplataforma (Windows, macOS e Linux):
- Detecta Rscript, pandoc, pacotes R (rmarkdown, knitr, tinytex) e motor LaTeX.
- Instala automaticamente pacotes R faltantes e TinyTeX quando necessário.

Uso (a partir da raiz do repositório):
    python3 scripts/compilar_pdf.py                               # compila o trabalho final
    python3 scripts/compilar_pdf.py caminho/para/arquivo.Rmd      # compila qualquer .Rmd
"""
import glob
import os
import platform
import shutil
import subprocess
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RMD_PATH = (
    os.path.abspath(sys.argv[1])
    if len(sys.argv) > 1
    else os.path.join(REPO_ROOT, "trabalho", "AT_Estatistica_Descritiva.Rmd")
)

SYSTEM = platform.system()  # "Windows", "Darwin", "Linux"


def find_rscript():
    found = shutil.which("Rscript")
    if found:
        return found

    candidates = []
    if SYSTEM == "Windows":
        for base in [
            os.environ.get("ProgramFiles", r"C:\Program Files"),
            os.environ.get("LOCALAPPDATA", ""),
        ]:
            if base:
                candidates.extend(glob.glob(os.path.join(base, "R", "R-*", "bin", "x64", "Rscript.exe")))
                candidates.extend(glob.glob(os.path.join(base, "R", "R-*", "bin", "Rscript.exe")))
                candidates.extend(glob.glob(os.path.join(base, "Programs", "R", "R-*", "bin", "x64", "Rscript.exe")))
                candidates.extend(glob.glob(os.path.join(base, "Programs", "R", "R-*", "bin", "Rscript.exe")))
    elif SYSTEM == "Darwin":
        candidates.extend([
            "/Library/Frameworks/R.framework/Resources/bin/Rscript",
            "/opt/homebrew/bin/Rscript",
            "/usr/local/bin/Rscript",
        ])
    else:
        candidates.extend(["/usr/bin/Rscript", "/usr/local/bin/Rscript"])

    for path in sorted(candidates, reverse=True):
        if os.path.isfile(path):
            return path
    return None


def try_install_system_tool(name):
    if SYSTEM == "Windows" and shutil.which("winget"):
        pkg_id = {"Rscript": "RProject.R", "pandoc": "JohnMacFarlane.Pandoc"}.get(name)
        if pkg_id:
            print(f"[setup] Instalando {name} via winget ({pkg_id})...")
            subprocess.run(
                ["winget", "install", "-e", "--id", pkg_id, "--accept-package-agreements", "--accept-source-agreements"],
                check=False,
            )
    elif SYSTEM == "Darwin" and shutil.which("brew"):
        if name == "Rscript":
            print("[setup] Instalando R via Homebrew...")
            subprocess.run(["brew", "install", "--cask", "r"], check=False)
        elif name == "pandoc":
            print("[setup] Instalando pandoc via Homebrew...")
            subprocess.run(["brew", "install", "pandoc"], check=False)


def build_env():
    env = os.environ.copy()
    extra_bins = []

    if SYSTEM == "Windows":
        extra_bins.extend([
            os.path.join(os.environ.get("APPDATA", ""), "TinyTeX", "bin", "win32"),
            os.path.join(os.environ.get("APPDATA", ""), "TinyTeX", "bin", "windows"),
            r"C:\Program Files\RStudio\resources\app\bin\quarto\bin\tools",
            r"C:\Program Files\RStudio\bin\pandoc",
        ])
    elif SYSTEM == "Darwin":
        extra_bins.extend([
            os.path.expanduser("~/Library/TinyTeX/bin/universal-darwin"),
            "/Applications/RStudio.app/Contents/Resources/app/bin/quarto/bin/tools",
            "/opt/homebrew/bin",
            "/usr/local/bin",
        ])
    else:
        extra_bins.extend([
            os.path.expanduser("~/.TinyTeX/bin/x86_64-linux"),
            os.path.expanduser("~/.TinyTeX/bin/aarch64-linux"),
            "/usr/lib/rstudio/resources/app/bin/quarto/bin/tools",
        ])

    existing = [p for p in extra_bins if p and os.path.isdir(p)]
    if existing:
        env["PATH"] = os.pathsep.join(existing + [env.get("PATH", "")])
    return env


def ensure_pandoc(env):
    if shutil.which("pandoc", path=env.get("PATH")):
        return
    print("[setup] pandoc não encontrado. Tentando instalar...")
    try_install_system_tool("pandoc")
    if not shutil.which("pandoc", path=env.get("PATH")):
        print(
            "ERRO: 'pandoc' não encontrado.\n"
            "Instale o Pandoc (https://pandoc.org/installing.html) ou o RStudio e tente novamente.",
            file=sys.stderr,
        )
        sys.exit(1)


def extra_r_libs_expr():
    if SYSTEM == "Darwin":
        libs = glob.glob(os.path.expanduser("~/Library/R/*/*/library"))
        if libs:
            quoted = ", ".join(repr(p) for p in libs)
            return f".libPaths(unique(c({quoted}, .libPaths())));"
    return ""


def ensure_r_dependencies(rscript, env):
    lib_setup = extra_r_libs_expr()
    r_check_install = f"""
{lib_setup}
user_lib <- Sys.getenv("R_LIBS_USER")
if (nzchar(user_lib)) {{
  if (!dir.exists(user_lib)) dir.create(user_lib, recursive = TRUE, showWarnings = FALSE)
  .libPaths(unique(c(user_lib, .libPaths())))
}}
pkgs <- c("rmarkdown", "knitr", "tinytex")
missing <- pkgs[!vapply(pkgs, requireNamespace, logical(1), quietly = TRUE)]
if (length(missing) > 0) {{
  message("[setup] Instalando pacotes R: ", paste(missing, collapse = ", "))
  install.packages(missing, lib = .libPaths()[1], repos = "https://cloud.r-project.org")
}}
has_latex <- nzchar(Sys.which("pdflatex")) || nzchar(Sys.which("xelatex")) || tinytex::is_tinytex()
if (!has_latex) {{
  message("[setup] Motor LaTeX não encontrado. Instalando TinyTeX...")
  tinytex::install_tinytex()
}}
"""
    subprocess.run([rscript, "-e", r_check_install], env=env, check=True)


def main():
    if not os.path.isfile(RMD_PATH):
        print(f"ERRO: Arquivo não encontrado: {RMD_PATH}", file=sys.stderr)
        sys.exit(1)

    rscript = find_rscript()
    if not rscript:
        print("[setup] Rscript não encontrado. Tentando instalar R...")
        try_install_system_tool("Rscript")
        rscript = find_rscript()

    if not rscript:
        print(
            "ERRO: R / Rscript não encontrado no sistema.\n"
            "Instale o R (https://cran.r-project.org/) e execute novamente.",
            file=sys.stderr,
        )
        sys.exit(1)

    env = build_env()
    ensure_pandoc(env)
    ensure_r_dependencies(rscript, env)

    rmd_r_path = RMD_PATH.replace("\\", "/")
    lib_setup = extra_r_libs_expr()
    r_render = (
        f"{lib_setup} "
        'user_lib <- Sys.getenv("R_LIBS_USER"); '
        'if (nzchar(user_lib)) .libPaths(unique(c(user_lib, .libPaths()))); '
        f'rmarkdown::render("{rmd_r_path}", quiet = FALSE)'
    )
    subprocess.run([rscript, "-e", r_render], env=env, check=True)
    print(f"PDF gerado oficialmente via rmarkdown::render em: {os.path.splitext(RMD_PATH)[0]}.pdf")


if __name__ == "__main__":
    main()
