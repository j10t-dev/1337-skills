#!/usr/bin/env bash
# Search sequentially. Exit 0 for complete, 1 for observed pollution, 2 for inconclusive.
set -euo pipefail
matched=0
executed=0
result=2
scratch=
report_path=

cleanup_failure() {
  if (( result == 0 )); then result=2; fi
  printf 'Could not clean up %q. Inspect the temporary files.\n' "$scratch" >&2 || :
}

finish() {
  trap - EXIT
  if [[ -n $scratch ]]; then
    rm -f -- "$scratch/files" || cleanup_failure
    if [[ -n ${report_path-} ]]; then rm -f -- "$report_path" || cleanup_failure; fi
    rmdir -- "$scratch" || cleanup_failure
  fi
  printf 'matched=%d executed=%d\n' "$matched" "$executed" || exit 2
  exit "$result"
}
trap finish EXIT

inconclusive() {
  printf 'Inconclusive: %s\n' "$*" >&2
  exit 2
}

require_absent() {
  if [[ -e $watch || -L $watch ]]; then
    inconclusive "watch already present: $watch"
  fi
}

# Bun may exit successfully without running a test. Read only its root summary.
has_runnable_tests() {
  local line attrs key value tests='' skipped='' closed=no
  local attribute='^ +([a-zA-Z]+)="([^"]*)"'
  local root='^<testsuites( .*)>$'
  local LC_ALL=C
  [[ -f $1 && ! -L $1 ]] || return 1
  {
    read -r line || return 1
    if [[ $line == '<?xml version="1.0" encoding="UTF-8"?>' ]]; then
      read -r line || return 1
    fi
    [[ $line =~ $root ]] || return 1
    attrs=${BASH_REMATCH[1]}
    while [[ -n $attrs ]]; do
      [[ $attrs =~ $attribute ]] || return 1
      key=${BASH_REMATCH[1]}
      value=${BASH_REMATCH[2]}
      attrs=${attrs#"${BASH_REMATCH[0]}"}
      case $key in
        tests|skipped)
          [[ $value =~ ^[0-9]+$ ]] || return 1
          if [[ $key == tests && -z $tests ]]; then tests=$value
          elif [[ $key == skipped && -z $skipped ]]; then skipped=$value
          else return 1
          fi ;;
      esac
    done
    [[ -n $tests && -n $skipped ]] || return 1
    while read -r line || [[ -n $line ]]; do
      [[ -z $line ]] && continue
      [[ $closed == no && $line != '<testsuites'* ]] || return 1
      if [[ $line == '</testsuites>' ]]; then closed=yes; fi
    done
  } < "$1"
  [[ $closed == yes ]] || return 1
  tests=${tests#"${tests%%[!0]*}"}
  skipped=${skipped#"${skipped%%[!0]*}"}
  (( ${#tests} > ${#skipped} )) || { (( ${#tests} == ${#skipped} )) && [[ $tests > $skipped ]]; }
}

usage='Usage: find-polluter.sh WATCH PATTERN [-- RUNNER ARG...]'
[[ -n ${1-} && -n ${2-} ]] || inconclusive "$usage"
watch=$1
while [[ $watch == */ && $watch != / ]]; do watch=${watch%/}; done
pattern=${2#./}
shift 2
runner=(bun test)
default_runner=yes
if (( $# )); then
  [[ $1 == -- && -n ${2-} ]] || inconclusive "$usage"
  shift
  runner=("$@")
  default_runner=no
fi
require_absent
# Protect trailing newlines in a filename from command substitution.
executable=$(type -P -- "${runner[0]}" && printf .) || inconclusive "runner unavailable: ${runner[0]}"
executable=${executable%$'\n.'}
runner[0]=$executable
scratch=$(mktemp -d)
: > "$scratch/files"
if ! find . -type f ! -samefile "$scratch/files" \
    \( -path "./$pattern" -o -path "./${pattern//\*\*\//}" \) -print0 |
    LC_ALL=C sort -zu > "$scratch/files"; then
  inconclusive "file discovery failed"
fi
mapfile -d '' -t files < "$scratch/files"
matched=${#files[@]}
(( matched )) || inconclusive "no matches for $pattern"

for file in "${files[@]}"; do
  if [[ $default_runner == yes ]]; then
    report_path="$scratch/report-$executed.xml"
    [[ ! -e $report_path && ! -L $report_path ]] || inconclusive "report already present"
    runner=("$executable" test --reporter=junit "--reporter-outfile=$report_path")
  fi
  require_absent
  executed=$((executed + 1))
  runner_status=0
  "${runner[@]}" "$file" || runner_status=$?
  if [[ -e $watch || -L $watch ]]; then
    printf 'Observed %q after %q runner=%d\n' "$watch" "$file" "$runner_status"
    result=1
    exit
  fi
  (( runner_status == 0 )) || inconclusive "test run failed for $file (runner=$runner_status). Check the runner diagnostic and rerun that file."
  if [[ $default_runner == yes ]]; then
    has_runnable_tests "$report_path" || inconclusive "$file has no reliable evidence of runnable tests. Check the file and Bun JUnit output."
    rm -f -- "$report_path"
    report_path=
  fi
done
result=0
