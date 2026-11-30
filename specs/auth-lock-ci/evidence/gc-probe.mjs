import { spawn } from "node:child_process";
import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { once } from "node:events";
import { pathToFileURL } from "node:url";
const moduleUrl = pathToFileURL(join(process.cwd(), "dist/auth/openai/lock.js")).href;
const { withCredentialLock } = await import(moduleUrl);
const directory = await mkdtemp(join(tmpdir(), "credential-gc-probe-"));
const lockPath = join(directory, "account.lock");
const source = `import { withCredentialLock } from ${JSON.stringify(moduleUrl)}; await withCredentialLock(${JSON.stringify(lockPath)},async()=>{process.send("owned");setInterval(()=>{global.gc();},10);await new Promise(()=>{});});`;
const child = spawn(process.execPath, ["--expose-gc", "--input-type=module", "-e", source], {stdio:["ignore","ignore","pipe","ipc"]});
let stderr = "";
child.stderr.on("data", data => { stderr += data; });
const alive = () => child.exitCode === null && child.signalCode === null;
let result;
try {
  let readyTimer;
  try {
    const message = await Promise.race([
      once(child,"message"),
      once(child,"exit").then(() => { throw new Error("Owner exited before readiness"); }),
      new Promise((_,reject) => {readyTimer=setTimeout(() => reject(new Error("No ownership signal")),10000);}),
    ]);
    if (message[0] !== "owned") throw new Error("Unexpected ownership message");
  } finally { clearTimeout(readyTimer); }
  await new Promise(resolve => setTimeout(resolve,500));
  const before = alive();
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(),400);
  let ran = false;
  let outcome;
  try { await withCredentialLock(lockPath,async()=>{ran=true;return "unexpected";},controller.signal);outcome="resolved"; }
  catch(error) {outcome=error.name;}
  finally {clearTimeout(timer);}
  result={ownerAliveBeforeContender:before,ownerAliveAfterContender:alive(),contenderRan:ran,outcome,stderr};
} finally {
  if (alive()) {const exited=once(child,"exit");child.kill("SIGKILL");await exited;}
  if (result) {
    const recovery = new AbortController();
    const timer = setTimeout(() => recovery.abort(),3000);
    try {result.recovery=await withCredentialLock(lockPath,async()=>"recovered",recovery.signal);}
    finally {clearTimeout(timer);}
    console.log(JSON.stringify(result,null,2));
    if(result.contenderRan||result.outcome!=="AbortError"||!result.ownerAliveBeforeContender||!result.ownerAliveAfterContender||result.recovery!=="recovered") process.exitCode=1;
  }
  await rm(directory,{recursive:true,force:true});
}
