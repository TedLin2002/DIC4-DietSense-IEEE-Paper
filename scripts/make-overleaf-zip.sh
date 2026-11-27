#!/usr/bin/env sh
# Package paper/ as a zip for Overleaf "New Project -> Upload Project" (free plan).
set -e
cd "$(dirname "$0")/../paper"
mkdir -p ../dist
rm -f ../dist/dietsense-ieee-overleaf.zip
python -c "import shutil; shutil.make_archive('../dist/dietsense-ieee-overleaf', 'zip', '.')"
echo "Created dist/dietsense-ieee-overleaf.zip (upload to Overleaf; main document: main.tex)"
