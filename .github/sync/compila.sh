#!/bin/bash
# Avvia build.yml su un ramo, aspetta la fine e scrive il numero dell'esecuzione in $GITHUB_OUTPUT.
# Un push fatto con il token della pipeline non avvia altre pipeline: build.yml va avviata a mano.
set -euo pipefail
ref=$1
newest() { gh run list --workflow build.yml --branch "$ref" --event workflow_dispatch --limit 1 --json databaseId --jq '.[0].databaseId // 0'; }
last=$(newest)
gh workflow run build.yml --ref "$ref"
id=$last
for _ in $(seq 30); do
  sleep 4
  id=$(newest)
  if [ "$id" -gt "$last" ]; then break; fi
done
if [ "$id" -le "$last" ]; then echo 'build.yml non è partita.'; exit 1; fi
echo "id=$id" >> "$GITHUB_OUTPUT"
gh run watch "$id" --exit-status --interval 15 > /dev/null
