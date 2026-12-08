#!/usr/bin/env bash
# İkinci Beyin — Otomatik GitHub Yedekleme Scripti (macOS / Linux)
# Kullanım: ./scripts/yedekle-github.sh
# Cron örneği (her akşam 21:00): 0 21 * * * /tam/yol/scripts/yedekle-github.sh

set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_DIR"

# Değişiklik yoksa sessizce çık
if [ -z "$(git status --porcelain)" ]; then
  exit 0
fi

TARIH="$(date +'%d/%m/%Y %H:%M')"
git add -A
git commit -m "Gunluk yedek: $TARIH"
git push
