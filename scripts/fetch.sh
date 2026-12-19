#!/usr/bin/env bash
# Download the BLS Average Price (AP) database files into archive/.
# download.bls.gov refuses browser-like and anonymous User-Agents; one naming the project with a contact works.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p archive
UA="datahub-research (contact: https://datahub.io)"
for f in ap.item ap.series ap.footnote ap.data.1.HouseholdFuels ap.data.2.Gasoline ap.data.3.Food; do
  curl -sSf --retry 3 -A "$UA" -o "archive/$f" "https://download.bls.gov/pub/time.series/ap/$f"
done
