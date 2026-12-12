#!/usr/bin/env bash
set -eu
helper=$(cd "$(dirname "$0")/.." && pwd)/find-polluter.sh
root=$(mktemp -d)
trap 'rm -rf -- "$root"' EXIT
cd "$root"
mkdir -p src/nested
touch "src/a b.test.ts" src/nested/z.test.ts
cat > probe <<'RUN'
set -eu
printf '%s\0' "$@" >> called
echo "runner diagnostic" >&2
if [ "$make" = yes ]; then touch watched; fi
exit "$status"
RUN
export make=no status=0
expect() {
  want=$1; counts=$2; shift 2
  : > called
  got=0
  bash "$helper" "$@" > report 2>&1 || got=$?
  if [[ $got != "$want" ]] || ! grep -Fq "$counts" report; then
    printf 'Expected exit %s and %s, got exit %s\n' "$want" "$counts" "$got" >&2
    cat report
    exit 1
  fi
}
pattern='src/**/*.test.ts'
expect 2 'matched=0 executed=0' watched 'missing/*'
expect 2 'executed=0' watched "$pattern" -- no-such-runner-47
expect 2 'executed=0' '' "$pattern"
expect 2 'executed=0' watched
expect 2 'executed=0' watched "$pattern" extra
expect 2 'executed=0' watched "$pattern" --
ln -s absent dangling
expect 2 'executed=0' dangling "$pattern" -- bash probe
[ -L dangling ] && [ ! -s called ] || exit 1
expect 0 'matched=2 executed=2' watched "./$pattern" -- bash probe 'a b'
printf '%s\0' 'a b' './src/a b.test.ts' 'a b' './src/nested/z.test.ts' | cmp - called
mkdir existing
expect 2 'executed=0' existing "$pattern" -- bash probe
test -d existing && test ! -s called || exit 1
mkdir bin
printf '%s\n' '#!/usr/bin/env bash' "printf './ok.test.ts\\0'" 'exit 7' > bin/find
chmod +x bin/find
(PATH="$PWD/bin:$PATH"; expect 2 'executed=0' watched "$pattern" -- bash probe; test ! -s called)

status=7
expect 2 'matched=2 executed=1' watched "$pattern" -- bash probe
grep -Fq 'runner diagnostic' report
for status in 0 7; do
  mkdir "case$status"
  (cd "case$status"
   touch one.test.ts
   make=yes
   expect 1 'matched=1 executed=1' watched '*.test.ts' -- bash ../probe
   for part in './one.test.ts' watched "runner=$status"; do grep -Fq "$part" report; done
   test -f watched
   expect 2 'executed=0' watched '*.test.ts' -- bash ../probe
   test ! -s called && test -f watched || exit 1)
done
printf '%s\n' 'import {test,expect} from "bun:test"; test("works",()=>expect(1).toBe(1))' > ok.test.ts
expect 0 'matched=1 executed=1' watched 'ok.test.ts'
touch empty.test.ts
printf '%s\n' 'import {test} from "bun:test"; test.skip("unused",()=>{})' > skip.test.ts
printf '%s\n' 'import {test} from "bun:test"; test.todo("unused")' > todo.test.ts
printf '%s\n' 'import {test} from "bun:test"; test.skip("unused",()=>{}); test("works",()=>{})' > 'mixed cases.test.ts'
expect 0 'matched=1 executed=1' watched 'mixed cases.test.ts'
for f in empty skip todo; do
  expect 2 'matched=1 executed=1' watched "$f.test.ts"
done
mkdir fake
cat > fake/bun <<'BUN'
#!/usr/bin/env bash
set -eu
test "$1" = test
test "$2" = --reporter=junit
case "$3" in --reporter-outfile=*) report=${3#*=} ;; *) exit 9 ;; esac
test ! -e "$report"
printf '%s\n' "$summary" > "$report"
printf '%s\n' "$4" >> called
BUN
chmod +x fake/bun
export summary=$'<testsuites tests="1" skipped="0">\n</testsuites>'
(PATH="$PWD/fake:$PATH"; expect 0 'matched=1 executed=1' watched ok.test.ts
 grep -Fxq './ok.test.ts' called)
for summary in $'<testsuites tests="1" tests="1" skipped="0">\n</testsuites>' \
               $'<testsuites tests="1">\n</testsuites>' \
               '<testsuites tests="1" skipped="0">' \
               $'<testsuites tests="bad" skipped="0">\n</testsuites>'; do
  export summary
  (PATH="$PWD/fake:$PATH"; expect 2 'matched=1 executed=1' watched ok.test.ts
   grep -Fxq './ok.test.ts' called)
done

# An explicit bun test gets no reporter flags. Honour its own status even for an empty file.
explicit_status=0
bun test ./empty.test.ts >/dev/null 2>&1 || explicit_status=2
expect "$explicit_status" 'matched=1 executed=1' watched empty.test.ts -- bun test
mkdir commands
printf '%s\n' '#!/usr/bin/env bash' 'echo "$1" > called' > commands/test
chmod +x commands/test
(PATH="$PWD/commands:$PATH"; expect 0 'matched=1 executed=1' watched ok.test.ts -- test)
grep -Fxq './ok.test.ts' called || { echo 'Runner named test was bypassed'; exit 1; }
# A trailing newline distinguishes two executable names, with or without a path.
printf '%s\n' '#!/usr/bin/env bash' 'echo exact > called' > $'commands/test\n'
chmod +x $'commands/test\n'
for name in $'./commands/test\n' $'test\n'; do
  (PATH="$PWD/commands:$PATH"; expect 0 'executed=1' watched ok.test.ts -- "$name")
  grep -Fxq exact called || { echo 'Wrong executable selected for a trailing newline'; exit 1; }
done
expect 2 'executed=0' dangling/// ok.test.ts -- bash probe
test ! -s called && test -L dangling || exit 1
expect 1 'executed=1' appeared/ ok.test.ts -- bash -c 'ln -s absent appeared' probe
test -L appeared
printf '%s\n' '#!/usr/bin/env bash' 'exit 7' > commands/rmdir
chmod +x commands/rmdir
(PATH="$PWD/commands:$PATH"; export TMPDIR="$PWD"
 expect 2 'executed=1' untouched ok.test.ts -- true
 # Even when cleanup cannot report its error, only a watch appearance can return 1.
 got=0
 bash "$helper" untouched ok.test.ts -- true > report 2>&- || got=$?
 [[ $got == 2 ]] || { echo "Cleanup with closed stderr returned $got"; exit 1; }
 expect 1 'executed=1' polluted ok.test.ts -- bash -c 'touch polluted' probe
 test -f polluted)
printf 'Pollution search checks passed\n'
