#!/usr/bin/env bash
# Regression self-test for scripts/check-readme-render.sh.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
CHECKER="${ROOT}/scripts/check-readme-render.sh"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

cat > "${TMP_DIR}/warning.md" <<'EOF'
# Mobile rendering fixture

[![Built with Ona](https://ona.com/build-with-ona.svg)](https://ona.com)

<div>fixture</div>
EOF

set +e
warning_output="$(bash "$CHECKER" "${TMP_DIR}/warning.md" 2>&1)"
warning_status=$?
set -e
if [[ "$warning_status" -ne 0 ]] || ! grep -q 'stripped by GFM sanitiser' <<<"$warning_output"; then
  echo "Expected a non-fatal mobile-render warning; got status=$warning_status"
  echo "$warning_output"
  exit 1
fi

cat > "${TMP_DIR}/error.md" <<'EOF'
# Fence fixture

[![Built with Ona](https://ona.com/build-with-ona.svg)](https://ona.com)

```bash
echo "unclosed"
EOF

set +e
bash "$CHECKER" "${TMP_DIR}/error.md" >/dev/null 2>&1
error_status=$?
set -e
if [[ "$error_status" -ne 1 ]]; then
  echo "Expected an unclosed-fence error (exit 1); got $error_status"
  exit 1
fi

echo "test-check-readme-render-mobile: all self-tests passed"
