#!/usr/bin/env bash
# Restore MoneyPrinterTurbo (MIT, https://github.com/harry0703/MoneyPrinterTurbo) as an ASSEMBLY tool only.
# Usage: bash studio/setup_mpt.sh   (from the repo root; ~2 min; nothing is committed: vendor/ is git-ignored)
set -e
mkdir -p vendor
[ -d vendor/MoneyPrinterTurbo ] || git clone -q --depth 1 https://github.com/harry0703/MoneyPrinterTurbo.git vendor/MoneyPrinterTurbo
[ -d vendor/mpt-venv ] || python3 -m venv vendor/mpt-venv
vendor/mpt-venv/bin/pip install -q -r vendor/MoneyPrinterTurbo/requirements.txt
[ -f vendor/MoneyPrinterTurbo/config.toml ] || cp vendor/MoneyPrinterTurbo/config.example.toml vendor/MoneyPrinterTurbo/config.toml
# Gulp Lab rules: video_source must stay "local" (our own code-rendered clips); never stock/AI sources, edge-tts, bundled BGM or subtitles.
sed -i 's/^video_source = .*/video_source = "local"/' vendor/MoneyPrinterTurbo/config.toml
echo "MPT ready: vendor/mpt-venv/bin/python + vendor/MoneyPrinterTurbo (local source only)"
