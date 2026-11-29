#!/bin/bash
set -e

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
TARGET_FILE="$ROOT_DIR/trabalho/AT_Estatistica_Descritiva.Rmd"

# Paleta CLI (ativo por padrão, respeita NO_COLOR)
if [ -z "$NO_COLOR" ]; then
    BG_MAGENTA='\033[45;37;1m'
    GREEN='\033[32m'
    CYAN='\033[36m'
    DIM='\033[2m'
    BOLD='\033[1m'
    RESET='\033[0m'
else
    BG_MAGENTA=''
    GREEN=''
    CYAN=''
    DIM=''
    BOLD=''
    RESET=''
fi

printf " ${BG_MAGENTA} ASSEMBLE ${RESET} ${CYAN}trabalho/questoes/${RESET} -> ${BOLD}trabalho/AT_Estatistica_Descritiva.Rmd${RESET}\n"

: > "$TARGET_FILE"

FIRST=1
for file in "$ROOT_DIR"/trabalho/questoes/[0-9][0-9]-*.Rmd; do
    if [ -f "$file" ]; then
        filename=$(basename "$file")
        printf "  ${DIM}+${RESET} %s\n" "trabalho/questoes/$filename"
        if [ $FIRST -eq 0 ]; then
            printf "\n" >> "$TARGET_FILE"
        fi
        cat "$file" >> "$TARGET_FILE"
        FIRST=0
    fi
done

LINES=$(wc -l < "$TARGET_FILE" | tr -d ' ')
printf "  ${GREEN}✓${RESET} ${BOLD}trabalho/AT_Estatistica_Descritiva.Rmd${RESET} ${DIM}(%s lines)${RESET}\n" "$LINES"
