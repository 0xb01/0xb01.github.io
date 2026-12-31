#!/usr/bin/env bash
# Create a minimal Jekyll blog post in _posts/ and open it in the default editor.
# Usage:
#   ./new-post.sh "Quick Thoughts on Xojo"
#   ./new-post.sh "My Note" --category Tech
#   ./new-post.sh "Silent Draft" --no-open

set -euo pipefail

TITLE=""
CATEGORY=""
NO_OPEN=0

while [ "$#" -gt 0 ]; do
    case "$1" in
        -c|--category)
            CATEGORY="${2:-}"
            shift 2
            ;;
        --no-open)
            NO_OPEN=1
            shift
            ;;
        -h|--help)
            echo "Usage: ./new-post.sh \"Post Title\" [--category Name] [--no-open]"
            exit 0
            ;;
        *)
            if [ -z "$TITLE" ]; then
                TITLE="$1"
            else
                TITLE="$TITLE $1"
            fi
            shift
            ;;
    esac
done

if [ -z "$TITLE" ]; then
    printf "Post title: "
    IFS= read -r TITLE
fi

TITLE="$(printf '%s' "$TITLE" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')"
if [ -z "$TITLE" ]; then
    echo "Error: Title cannot be empty." >&2
    exit 1
fi

DATE="$(date +%Y-%m-%d)"
SLUG="$(printf '%s' "$TITLE" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9[:space:]-]//g; s/[[:space:]]+/-/g; s/-+/-/g; s/^-//; s/-$//')"
[ -z "$SLUG" ] && SLUG="post"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FILE_PATH="$SCRIPT_DIR/_posts/${DATE}-${SLUG}.md"

open_file() {
    local target="$1"
    if [ -n "${VISUAL:-}" ]; then
        "$VISUAL" "$target"
    elif [ -n "${EDITOR:-}" ]; then
        "$EDITOR" "$target"
    elif [ "$(uname -s)" = "Darwin" ]; then
        open "$target"
    elif command -v xdg-open >/dev/null 2>&1 && [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]; then
        xdg-open "$target" >/dev/null 2>&1 &
    elif command -v nano >/dev/null 2>&1; then
        nano "$target"
    elif command -v vi >/dev/null 2>&1; then
        vi "$target"
    else
        echo "No default editor detected. Open manually: $target"
    fi
}

if [ -f "$FILE_PATH" ]; then
    echo "Already exists: $FILE_PATH"
    [ "$NO_OPEN" -eq 0 ] && open_file "$FILE_PATH"
    exit 0
fi

ESCAPED_TITLE="${TITLE//\"/\\\"}"

{
    echo "---"
    echo "title: \"$ESCAPED_TITLE\""
    if [ -n "$CATEGORY" ]; then
        echo "categories: [$CATEGORY]"
    fi
    echo "---"
    echo ""
} > "$FILE_PATH"

echo "Created: $FILE_PATH"

if [ "$NO_OPEN" -eq 0 ]; then
    open_file "$FILE_PATH"
fi
