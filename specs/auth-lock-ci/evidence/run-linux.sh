#!/bin/bash
set -u -o pipefail
mkdir -p /tmp/auth-lock-work
cd /tmp/auth-lock-work
tar -xf /input/source.tar
node -e 'const fs=require("fs"),os=require("os");fs.writeFileSync("runtime.json",JSON.stringify({node:process.version,arch:process.arch,platform:process.platform,cpus:os.availableParallelism(),release:os.release(),memory:os.totalmem(),uid:process.getuid(),source:process.env.REPRO_COMMIT},null,2));console.log(fs.readFileSync("runtime.json","utf8"))'
cat /etc/os-release > os-release.txt
cat /sys/fs/cgroup/memory.events > memory-before.txt 2>/dev/null || true
printf 'Installing locked dependencies\n'
npm ci --no-audit --no-fund > install.log 2>&1 || { tail -30 install.log; exit 90; }
printf 'Building\n'
npm run build > build.log 2>&1 || { tail -30 build.log; exit 91; }
printf 'Running isolated storage suite\n'
npm test -- --runInBand --runTestsByPath src/auth/openai/__tests__/storage.test.ts > focused.log 2>&1
focused=$?
printf 'Running independent forced-GC probe\n'
node /input/gc-probe.mjs > gc-probe.log 2>&1
gc=$?
full=-1
if [ "$RUN_FULL" = 1 ]; then
  printf 'Running full suite\n'
  config=$(node -e 'console.log(JSON.stringify({...require("./jest.config.cjs"),maxWorkers:2,workerIdleMemoryLimit:"256MB"}))')
  npm test -- --config "$config" > full.log 2>&1
  full=$?
fi
cat /sys/fs/cgroup/memory.events > memory-after.txt 2>/dev/null || true
FOCUSED_EXIT="$focused" GC_EXIT="$gc" FULL_EXIT="$full" node -e 'const fs=require("fs");fs.writeFileSync("result.json",JSON.stringify({runtime:JSON.parse(fs.readFileSync("runtime.json","utf8")),os:fs.readFileSync("os-release.txt","utf8"),fullSuiteConfig:{maxWorkers:2,workerIdleMemoryLimit:"256MB"},focusedExit:Number(process.env.FOCUSED_EXIT),gcExit:Number(process.env.GC_EXIT),fullExit:Number(process.env.FULL_EXIT),memoryBefore:fs.readFileSync("memory-before.txt","utf8"),memoryAfter:fs.readFileSync("memory-after.txt","utf8")},null,2));console.log(fs.readFileSync("result.json","utf8"))'
