#!/usr/bin/env bash
# ==========================================================================
# validate-fences.sh — CI fence contract validator for faberlang.dev
# ==========================================================================
# Extracts every ```faber code block from Markdown files and validates
# it against the declared fence contract:
#
#   ```faber [locale=<X>] [mode=fluid|pinned|package] [outcome=compiles|rejects|output-matches] [target=<T>]
#
# Default contract: locale=la, mode=fluid, outcome=compiles.
#
# target=<T> checks the fence by building it for that target instead of with
# a plain `check`. Code that only a target can accept needs it: a function
# on the AIR lane (`@ radix lane "air"`) builds for a MIR-backed target, while
# a target-less `check` refuses it (TARGETLANE001).
#
# mode=package marks a fence that is one file of a real multi-file package.
# Its sibling imports cannot resolve when the fence is checked on its own, so
# it is checked with --permissive: the code still has to parse and type-check,
# but unresolved cross-file references are expected rather than a failure.
#
# The script extracts each fence to a temporary .fab file and runs:
#   - outcome=compiles  → radix check must succeed
#   - outcome=rejects   → radix check must fail
#   - outcome=output-matches → TBD (needs .expected file)
#
# Usage:
#   scripts/validate-fences.sh <markdown-file-or-dir>
#
# Exit codes:
#   0 = all fences pass
#   1 = one or more fences failed validation
# ==========================================================================

set -euo pipefail

# --- Configuration ---
# Prefer the workspace build over whatever is on PATH. A fence declaring a
# reader locale needs `--locale-pack`, which older radix builds spell
# differently or lack entirely — and a stale PATH copy silently fails every
# non-Latin fence with a flag error rather than a real diagnostic.
SCRIPT_DIR_VF="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE_VF="$(cd "${SCRIPT_DIR_VF}/../../.." && pwd)"
if [ -z "${RADIX:-}" ]; then
    for candidate in "${FABER_BIN:-}" \
                     "${WORKSPACE_VF}/radix/target/debug/radix" \
                     "${WORKSPACE_VF}/radix/target/release/radix" \
                     faber \
                     radix; do
        [ -n "$candidate" ] || continue
        if [ -x "$candidate" ] || command -v "$candidate" >/dev/null 2>&1; then
            RADIX="$candidate"
            break
        fi
    done
fi
RADIX="${RADIX:-radix}"
if [ -n "${FABER_UPSTREAM_DIR:-}" ] && [ -d "${FABER_UPSTREAM_DIR}/locale" ]; then
    LOCALE_PACK_DIR="${FABER_UPSTREAM_DIR}/locale"
elif [ -d "${WORKSPACE_VF}/radix/locale" ]; then
    LOCALE_PACK_DIR="${WORKSPACE_VF}/radix/locale"
elif [ -d "${WORKSPACE_VF}/faber/locale" ]; then
    LOCALE_PACK_DIR="${WORKSPACE_VF}/faber/locale"
else
    LOCALE_PACK_DIR="${SCRIPT_DIR_VF}/../target/upstream/radix/locale"
fi

# Build the code-locale argument for a fence's declared locale. Latin is
# passed explicitly too: `faber check` reads an untagged file as English, so
# leaving it out would check every Latin fence on the wrong surface.
#
# `check` takes `--locale <name>` and resolves the pack itself. Do not
# reach for `--diagnostics-locale`: that one only renders *messages* in a
# locale and will happily fail to lex the source it is complaining about.
radix_locale_args() {
    local locale="$1"
    if [ "$locale" = "la" ] || [ -f "${LOCALE_PACK_DIR}/${locale}/pack.toml" ]; then
        printf -- '--locale=%s' "$locale"
    fi
}

# Library fences import triga, gradus and tela, which no installed faber
# carries. When the sibling checkouts exist, check against them through a
# throwaway library home (norma stays the copy embedded in the binary).
LIBRARY_HOME_VF=""
for lib in triga gradus tela; do
    if [ -d "${WORKSPACE_VF}/${lib}/src" ]; then
        if [ -z "$LIBRARY_HOME_VF" ]; then
            LIBRARY_HOME_VF="$(mktemp -d)"
        fi
        ln -s "${WORKSPACE_VF}/${lib}" "${LIBRARY_HOME_VF}/${lib}"
    fi
done
TMPDIR_BASE="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_BASE" ${LIBRARY_HOME_VF:+"$LIBRARY_HOME_VF"}' EXIT

PASS=0
FAIL=0
SKIP=0

# --- Helpers ---
log_pass() { printf "  \033[32mPASS\033[0m  %s\n" "$1"; }
log_fail() { printf "  \033[31mFAIL\033[0m  %s\n" "$1"; }
log_skip() { printf "  \033[33mSKIP\033[0m  %s\n" "$1"; }

# --- Extract fences from a single Markdown file ---
# Output: lines of "fence_index|locale|mode|outcome|tmpfile_path"
extract_fences() {
    local md_file="$1"
    local fence_idx=0
    local in_fence=false
    local info_line=""
    local body=""
    local line_num=0

    while IFS= read -r line; do
        line_num=$((line_num + 1))

        if [[ "$line" =~ ^\`\`\`faber ]]; then
            in_fence=true
            info_line="$line"
            body=""
            continue
        fi

        if $in_fence && [[ "$line" =~ ^\`\`\`$ ]]; then
            in_fence=false
            # Parse info line for locale/mode/outcome
            local locale="la"
            local mode="fluid"
            local outcome="compiles"
            local target=""

            if echo "$info_line" | grep -qo 'locale=[a-zA-Z-]*'; then
                locale=$(echo "$info_line" | grep -o 'locale=[a-zA-Z-]*' | cut -d= -f2)
            fi
            if echo "$info_line" | grep -qo 'mode=[a-z]*'; then
                mode=$(echo "$info_line" | grep -o 'mode=[a-z]*' | cut -d= -f2)
            fi
            if echo "$info_line" | grep -qo 'outcome=[a-z-]*'; then
                outcome=$(echo "$info_line" | grep -o 'outcome=[a-z-]*' | cut -d= -f2)
            fi

            if echo "$info_line" | grep -qo 'target=[a-z-]*'; then
                target=$(echo "$info_line" | grep -o 'target=[a-z-]*' | cut -d= -f2)
            fi

            # Write body to its own directory, so stubbed siblings (below)
            # never leak from one fence into the next
            local fence_dir="$TMPDIR_BASE/fence_${fence_idx}"
            rm -rf "$fence_dir"
            mkdir -p "$fence_dir"
            local tmpfile="$fence_dir/main.fab"
            printf '%s\n' "$body" > "$tmpfile"

            printf '%s|%s|%s|%s|%s|%d|%s\n' "$fence_idx" "$locale" "$mode" "$outcome" "$tmpfile" "$line_num" "$target"
            fence_idx=$((fence_idx + 1))
            continue
        fi

        if $in_fence; then
            if [ -z "$body" ]; then
                body="$line"
            else
                body="${body}"$'\n'"${line}"
            fi
        fi
    done < "$md_file"
}

# --- Validate a single fence ---
validate_fence() {
    local md_file="$1"
    local fence_id="$2"
    local locale="$3"
    local mode="$4"
    local outcome="$5"
    local tmpfile="$6"
    local line_num="$7"
    local target="$8"

    local label="${md_file}:fence#${fence_id} (L${line_num}, ${locale}/${mode}/${outcome}${target:+/$target})"

    local pack_arg
    pack_arg="$(radix_locale_args "$locale")"

    local mode_arg=""
    if [ "$mode" = "package" ]; then
        mode_arg="--permissive"
    fi

    # A relative import names a sibling file the fence does not show. The
    # compiler refuses a missing file outright, so give each one an empty
    # stub and check permissively: the fence must still parse and type-check,
    # and only references into the stub are excused.
    local sibling
    while IFS= read -r sibling; do
        [ -n "$sibling" ] || continue
        mkdir -p "$(dirname "$(dirname "$tmpfile")/${sibling}")"
        : > "$(dirname "$tmpfile")/${sibling}.fab"
        mode_arg="--permissive"
    done < <(grep -o '"\./[A-Za-z0-9_/]*"' "$tmpfile" | tr -d '"' | sort -u)

    local library_arg=""
    local needed_libs
    needed_libs="$(grep -oE '"(triga|gradus|tela):' "$tmpfile" | tr -d '":' | sort -u || true)"
    if [ -n "$needed_libs" ]; then
        local missing_lib=""
        local lib
        for lib in $needed_libs; do
            if [ -z "$LIBRARY_HOME_VF" ] || [ ! -d "${LIBRARY_HOME_VF}/${lib}/src" ]; then
                missing_lib="$lib"
                break
            fi
        done
        if [ -n "$missing_lib" ]; then
            log_skip "$label — external library '${missing_lib}' checkout not present"
            SKIP=$((SKIP + 1))
            return
        fi
        library_arg="--library-home=${LIBRARY_HOME_VF}"
    fi

    # `build` takes the code locale from frontmatter, not a flag
    local check_cmd=(check ${mode_arg:+"$mode_arg"} ${pack_arg:+"$pack_arg"} ${library_arg:+"$library_arg"})
    if [ -n "$target" ]; then
        if printf '%s\n' "${TARGETS_TABLE_VF:-}" | grep -qE "^${target}[[:space:]].*build=no([[:space:]]|$)"; then
            log_skip "$label — target '${target}' not compiled into this faber binary"
            SKIP=$((SKIP + 1))
            return
        fi
        if [ "$(head -1 "$tmpfile")" != "+++" ]; then
            { printf '+++\nlocale = "%s"\n+++\n' "$locale"; cat "$tmpfile"; } > "${tmpfile}.tmp"
            mv "${tmpfile}.tmp" "$tmpfile"
        fi
        check_cmd=(build -t "$target" -o "$(dirname "$tmpfile")/out" ${library_arg:+"$library_arg"})
    fi

    case "$outcome" in
        compiles)
            if (cd "$(dirname "$tmpfile")" && "$RADIX" "${check_cmd[@]}" "$tmpfile") > /dev/null 2>&1; then
                log_pass "$label"
                PASS=$((PASS + 1))
            else
                log_fail "$label — expected compiles, radix check failed"
                FAIL=$((FAIL + 1))
            fi
            ;;
        rejects)
            if (cd "$(dirname "$tmpfile")" && "$RADIX" "${check_cmd[@]}" "$tmpfile") > /dev/null 2>&1; then
                log_fail "$label — expected rejects, radix check succeeded"
                FAIL=$((FAIL + 1))
            else
                log_pass "$label"
                PASS=$((PASS + 1))
            fi
            ;;
        output-matches)
            # TODO: needs .expected file support — Stage 4 corpus path
            log_skip "$label — output-matches not yet implemented"
            SKIP=$((SKIP + 1))
            ;;
        *)
            log_skip "$label — unknown outcome: $outcome"
            SKIP=$((SKIP + 1))
            ;;
    esac
}

# --- Main ---
main() {
    local target="$1"

    if [ -z "$target" ]; then
        echo "Usage: $0 <markdown-file-or-dir>"
        exit 1
    fi

    # Check radix is available
    if [ ! -x "$RADIX" ] && ! command -v "$RADIX" > /dev/null 2>&1; then
        echo "ERROR: '$RADIX' not found in PATH. Set RADIX env var or install radix."
        exit 1
    fi

    echo "Validating fences in: $target"
    echo "Using: ${RADIX} ($("$RADIX" --version 2>/dev/null || echo unknown))"
    echo ""
    TARGETS_TABLE_VF="$("$RADIX" targets 2>/dev/null || true)"

    # Collect Markdown files
    local md_files=()
    if [ -f "$target" ]; then
        md_files=("$target")
    elif [ -d "$target" ]; then
        while IFS= read -r f; do
            md_files+=("$f")
        done < <(find "$target" -name '*.md' -type f | sort)
    else
        echo "ERROR: '$target' is not a file or directory"
        exit 1
    fi

    # Process each file
    for md_file in "${md_files[@]}"; do
        echo "  File: $md_file"
        while IFS='|' read -r fid locale mode outcome tmpfile linenum target; do
            validate_fence "$md_file" "$fid" "$locale" "$mode" "$outcome" "$tmpfile" "$linenum" "$target"
        done < <(extract_fences "$md_file")
    done

    echo ""
    echo "Results: $PASS passed, $FAIL failed, $SKIP skipped"

    if [ "$FAIL" -gt 0 ]; then
        exit 1
    fi
    exit 0
}

main "${1:-}"
