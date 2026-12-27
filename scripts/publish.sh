# Записать выпуск в журнал: issue с меткой release-log.
set -euo pipefail
[[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "::error::Неверная версия"; exit 1; }

log=$(gh issue list --label release-log --json number --jq '.[0].number')
gh issue comment "$log" --body "Выпущена версия $VERSION"
