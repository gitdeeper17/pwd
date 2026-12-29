#!/usr/bin/env bash
# Build zenodo_v0.7c.zip for pwd v0.7c (second Zenodo release).
set -euo pipefail

cd "$(dirname "$0")/.."

OUT="zenodo_v0.7c.zip"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

# --- Root docs ---
for f in \
  README.md CHANGELOG.md CITATION.cff LICENSE PROJECT.md \
  AUTHORS.md INVENTORY.md SECURITY.md DEPLOY.md ENVIRONMENT.md INSTALL.md \
  OSF_REGISTRATION.md requirements.txt pyproject.toml; do
  [ -f "$f" ] && cp "$f" "$TMP/"
done

# --- Paper ---
mkdir -p "$TMP/paper/v0.1"
cp paper/v0.1/PDW_Dirac_Walks_Paper_v0.1.pdf "$TMP/paper/v0.1/"

# --- Records ---
mkdir -p "$TMP/records"
for f in \
  v0.7c_freeze.md n16_equivalence_gate.md v0.7b_execution_gate.md \
  v0.6_audit.md v0.6_freeze.md amendment_A1.md amendment_A2.md \
  decision.md paper_review_v0.1.md preregistration.md seed_log.csv; do
  [ -f "records/$f" ] && cp "records/$f" "$TMP/records/"
done

# --- Docs HTML + figures ---
mkdir -p "$TMP/docs/figures"
for f in index.html dashboard.html documentation.html reports.html; do
  [ -f "docs/$f" ] && cp "docs/$f" "$TMP/docs/"
done
cp docs/figures/*.png "$TMP/docs/figures/" 2>/dev/null || true

# --- Configs ---
mkdir -p "$TMP/configs"
cp configs/v0.1.yaml "$TMP/configs/" 2>/dev/null || true

# --- Code (src + scripts + tests) ---
mkdir -p "$TMP/src/pwd_walks" "$TMP/scripts" "$TMP/tests"
cp src/pwd_walks/*.py "$TMP/src/pwd_walks/" 2>/dev/null || true
cp scripts/*.py "$TMP/scripts/" 2>/dev/null || true
cp scripts/*.sh "$TMP/scripts/" 2>/dev/null || true
cp tests/*.py "$TMP/tests/" 2>/dev/null || true

# --- Build zip ---
rm -f "$OUT"
( cd "$TMP" && zip -r -9 -q "$OLDPWD/$OUT" . )

echo "✔ Built $OUT"
ls -la "$OUT"
unzip -l "$OUT" | tail -5
