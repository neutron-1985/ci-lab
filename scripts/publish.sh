# Записать выпуск в журнал: issue с меткой release-log. Повтор ничего не меняет.
set -euo pipefail
[[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "::error::Неверная версия"; exit 1; }

log=$(gh issue list --label release-log --json number --jq '.[0].number')
line="Выпущена версия $VERSION"
written=$(gh issue view "$log" --json comments \
  --jq ".comments[] | select(.author.login == \"github-actions\") | .body")
if grep -qxF "$line" <<< "$written"; then
  echo "Уже записано, повтор не нужен"
else
  gh issue comment "$log" --body "$line"
fi
