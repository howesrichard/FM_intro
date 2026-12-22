// Checks every terminal and git problem: its starting state must not pass, and its
// reference solution must.
//
//     npm install                         (once, to fetch the git engine)
//     python tools/build.py
//     node tools/selftest_workspace.js
const path = require("path");
const APP = path.resolve(__dirname, "..");
const git = require("isomorphic-git");
const MemFS = require(path.join(APP, "js", "memfs.js"));
const GitShell = require(path.join(APP, "js", "gitshell.js"));
const lessons = require(path.join(APP, "lessons.json"));

(async () => {
  let problems = 0, failures = 0;
  const fail = (id, message) => { failures++; console.log(`FAIL ${id}: ${message}`); };
  for (const m of lessons.modules) for (const c of m.concepts) for (const p of c.problems) {
    if (p.kind !== "workspace") continue;
    problems++;
    try {
      const runPython = async () => ({ stdout: "", error: null });
      const ws = await GitShell.buildWorkspace(p.scenario, { git, MemFS, runPython });
      if ((await ws.shell.check(p.checks, p.repo)) === null) fail(p.id, "the starting state passes but should not");
      await GitShell.runSteps(ws.shell, p.solution, ws.hubShell);
      const message = await ws.shell.check(p.checks, p.repo);
      if (message !== null) fail(p.id, "the solution does not pass\n     " + message);
    } catch (err) {
      fail(p.id, err.message);
    }
  }
  console.log(`${problems} terminal and git problems checked, ${failures} failures`);
  process.exit(failures ? 1 : 0);
})();
