#!/usr/bin/env bash
# Executa a calculadora em Python.
# Uso: ./calculadora.sh

set -e

# Pasta onde este script está (permite rodar de qualquer diretório)
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Procura um interpretador Python 3 disponível
if command -v python3 >/dev/null 2>&1; then
    PYTHON=python3
elif command -v python >/dev/null 2>&1 && python -c 'import sys; sys.exit(sys.version_info[0] < 3)'; then
    PYTHON=python
else
    echo "Erro: Python 3 não encontrado. Instale em https://www.python.org/downloads/" >&2
    exit 1
fi

exec "$PYTHON" "$DIR/calculadora.py" "$@"
