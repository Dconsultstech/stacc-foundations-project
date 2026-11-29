#!/bin/bash

set -e

echo "========================================"
echo "STACC FOUNDATIONS PROJECT"
echo "========================================"

# Use the project's virtual environment when available
if [ -f ".stacc_env/Scripts/python.exe" ]; then
    PYTHON=".stacc_env/Scripts/python.exe"
    PYTEST=".stacc_env/Scripts/pytest.exe"
else
    PYTHON="python"
    PYTEST="pytest"
fi

echo ""
echo "Step 1: Ingesting World Bank data..."
"$PYTHON" src/ingest.py

echo ""
echo "Step 2: Cleaning data..."
"$PYTHON" src/clean.py

echo ""
echo "Step 3: Running DuckDB SQL analysis..."
"$PYTHON" src/run_analysis.py

echo ""
echo "Step 4: Running automated tests..."
"$PYTEST"

echo ""
echo "========================================"
echo "PROJECT PIPELINE COMPLETED SUCCESSFULLY"
echo "========================================"