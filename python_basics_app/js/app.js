"use strict";

const STORE_KEY = "fm-python-basics-v1";
const RUN_TIMEOUT_MS = 8000;        // how long code may run before it is stopped
const FAILS_BEFORE_SOLUTION = 3;    // failed checks before "Show solution" appears
const CODE_SALT = "fm-intro-2026";  // must match tools/verify_code.py
const SEND_TO = "richard@finma.au";  // where a finished student sends their name and code

const $ = (sel, root = document) => root.querySelector(sel);
const el = (tag, attrs = {}, ...children) => {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") node.className = v;
    else if (k === "html") node.innerHTML = v;
    else if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
    else if (v !== false && v != null) node.setAttribute(k, v === true ? "" : v);
  }
  for (const child of children.flat(Infinity)) {
    if (child != null && child !== false) node.append(child);
  }
  return node;
};
const escapeHtml = (s) => s.replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
// Feedback from the checker uses `backticks` for code.
const inlineCode = (s) => escapeHtml(s).replace(/`([^`]+)`/g, "<code>$1</code>");

// ---------------------------------------------------------------- state

let modules = [];
let tracks = [];
let concepts = [];   // every concept in order, each with .module and .index
const unlockAll = new URLSearchParams(location.search).has("unlock");

const progress = loadProgress();

function loadProgress() {
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(STORE_KEY)) || {}; } catch (e) { /* start fresh */ }
  return { passed: {}, code: {}, fails: {}, hints: {}, name: "", ...saved };
}
function saveProgress() {
  try { localStorage.setItem(STORE_KEY, JSON.stringify(progress)); } catch (e) { /* storage unavailable */ }
}

const conceptDone = (c) => c.problems.every((p) => progress.passed[p.id]);
const moduleDone = (m) => m.concepts.every(conceptDone);
// A concept unlocks when the earlier concepts in the same track are done. The two tracks
// (Python basics; Terminal and Git) are independent of each other.
const conceptUnlocked = (c) => unlockAll
  || concepts.slice(0, c.index).filter((x) => x.module.track === c.module.track).every(conceptDone);
const firstOpenConcept = () => concepts.find((c) => !conceptDone(c)) || concepts[concepts.length - 1];
const conceptHash = (c) => `#/${c.module.id}/${c.id}`;

// ---------------------------------------------------------------- running Python

const runner = {
  worker: null, ready: false, job: null, nextId: 1, listeners: [],

  start() {
    this.ready = false;
    setStatus("wait", "Loading Python…");
    this.worker = new Worker("js/worker.js");
    this.worker.onmessage = (event) => this.receive(event.data);
    this.worker.onerror = () => setStatus("bad", "Python failed to load. Reload the page.");
  },

  receive(msg) {
    if (msg.type === "ready") {
      this.ready = true;
      if (!this.job) setStatus("ok", "Python ready");
    } else if (msg.type === "fatal") {
      setStatus("bad", "Python failed to load. Check your connection and reload.");
    } else if (this.job && msg.id === this.job.id) {
      if (msg.type === "status") setStatus("wait", msg.message);
      if (msg.type === "started") {
        setStatus("wait", "Running…");
        this.job.timer = setTimeout(() => this.timeout(), RUN_TIMEOUT_MS);
      }
      if (msg.type === "result") this.finish(msg.result);
    }
  },

  // Sends code to the worker. Resolves with {stdout, error, passed, feedback}.
  submit(request) {
    return new Promise((resolve) => {
      this.job = { id: this.nextId++, resolve, timer: null };
      setBusy(true);
      if (!this.ready) setStatus("wait", "Loading Python…");
      this.worker.postMessage({ ...request, id: this.job.id });
    });
  },

  finish(result) {
    clearTimeout(this.job.timer);
    const { resolve } = this.job;
    this.job = null;
    setBusy(false);
    if (this.ready) setStatus("ok", "Python ready");
    resolve(result);
  },

  timeout() {
    // The code is still running: most likely an endless loop. Stop it by replacing the worker.
    this.worker.terminate();
    this.start();
    this.finish({
      stdout: "", passed: false,
      feedback: "Your code was stopped because it ran for too long.",
      error: {
        type: "Timeout",
        text: `Stopped after ${RUN_TIMEOUT_MS / 1000} seconds: your code was still running, which usually means a loop that never ends.`,
        hint: "This usually means a loop never ends. In a `while` loop, check that something inside the loop eventually makes the condition false.",
      },
    });
  },
};

function setStatus(kind, text) {
  const pill = $("#py-status");
  pill.className = `pill pill-${kind}`;
  pill.textContent = text;
}
function setBusy(busy) {
  document.body.classList.toggle("busy", busy);
  document.querySelectorAll("button[data-runs]").forEach((b) => { b.disabled = busy; });
}

// ---------------------------------------------------------------- sidebar and header

const openModules = new Set();

function renderSidebar(current) {
  const nav = $("#sidebar");
  nav.replaceChildren();
  modules.forEach((m, i) => {
    if (i === 0 || modules[i - 1].track !== m.track) {
      const track = tracks.find((t) => t.id === m.track);
      nav.append(el("div", { class: "nav-track" }, track.title, track.note && el("span", {}, track.note)));
    }
    const done = m.concepts.filter(conceptDone).length;
    const open = openModules.has(m.id);
    const list = el("ul");
    for (const c of m.concepts) {
      const isDone = conceptDone(c);
      const locked = !conceptUnlocked(c);
      const cls = `nav-item${c === current ? " current" : ""}${isDone ? " done" : ""}${locked ? " locked" : ""}`;
      const mark = el("span", { class: "mark", "aria-hidden": "true" }, isDone ? "✓" : locked ? "🔒" : "○");
      const item = locked
        ? el("span", { class: cls, title: "Finish the earlier concepts to unlock this one" }, mark, c.title)
        : el("a", { class: cls, href: conceptHash(c), "aria-current": c === current ? "page" : null }, mark, c.title);
      list.append(el("li", {}, item));
    }
    nav.append(el("div", { class: `nav-module${open ? "" : " closed"}${moduleDone(m) ? " done" : ""}` },
      el("button", {
        "aria-expanded": String(open),
        onclick: () => { open ? openModules.delete(m.id) : openModules.add(m.id); renderSidebar(current); },
      }, el("span", { class: "num" }, moduleDone(m) ? "✓" : String(i)), m.title,
      el("span", { class: "count" }, `${done}/${m.concepts.length}`)),
      list));
  });
}

function renderOverall() {
  const all = concepts.flatMap((c) => c.problems);
  const solved = all.filter((p) => progress.passed[p.id]).length;
  $("#overall-bar").style.width = `${(100 * solved) / all.length}%`;
  $("#overall-text").textContent = `${solved} of ${all.length} solved`;
}

// ---------------------------------------------------------------- code editor

function makeEditor(host, value, onChange, onRun) {
  if (window.CodeMirror) {
    const cm = CodeMirror(host, {
      value, mode: "python", lineNumbers: true, indentUnit: 4, tabSize: 4, viewportMargin: Infinity,
      extraKeys: {
        Tab: (ed) => (ed.somethingSelected() ? ed.indentSelection("add") : ed.replaceSelection("    ", "end")),
        "Shift-Tab": (ed) => ed.indentSelection("subtract"),
        // Backspace in the indentation removes a whole level, so leaving a block takes one press.
        Backspace: (ed) => {
          const cur = ed.getCursor();
          const before = ed.getLine(cur.line).slice(0, cur.ch);
          if (ed.somethingSelected() || !before.length || before.trim() || before.length % 4) return CodeMirror.Pass;
          ed.replaceRange("", { line: cur.line, ch: cur.ch - 4 }, cur);
        },
        "Ctrl-Enter": onRun, "Cmd-Enter": onRun,
      },
    });
    cm.on("change", () => onChange(cm.getValue()));
    return { get: () => cm.getValue(), set: (v) => cm.setValue(v), refresh: () => cm.refresh() };
  }
  // Fallback if the editor library could not be downloaded.
  const area = el("textarea", { spellcheck: "false", autocapitalize: "off", autocomplete: "off", "aria-label": "Your code" });
  area.value = value;
  area.addEventListener("input", () => onChange(area.value));
  area.addEventListener("keydown", (e) => {
    if (e.key === "Tab") {
      e.preventDefault();
      area.setRangeText("    ", area.selectionStart, area.selectionEnd, "end");
      onChange(area.value);
    } else if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
      e.preventDefault();
      onRun();
    }
  });
  host.append(area);
  return { get: () => area.value, set: (v) => { area.value = v; onChange(v); }, refresh() {} };
}

// ---------------------------------------------------------------- a problem

// Hints (available from the start), then after enough failed attempts a solution. Shared by
// both kinds of problem. Hints are not held back until a failed check, because in the terminal
// and git problems a stuck student gets their feedback from the terminal, not from the checker,
// and so may never press Check answer.
function makeHelp(problem, solutionNode) {
  const help = el("div", { class: "hints" });
  const render = () => {
    const fails = progress.fails[problem.id] || 0;
    const shown = progress.hints[problem.id] || 0;
    help.replaceChildren();
    const buttons = el("div", { class: "actions" });
    if (shown < problem.hints.length) {
      buttons.append(el("button", { class: "btn", onclick: () => {
        progress.hints[problem.id] = shown + 1;
        saveProgress();
        render();
      } }, shown ? `Show another hint (${shown} of ${problem.hints.length} shown)` : "Show a hint"));
    }
    if (shown) {
      help.append(el("div", { class: "label" }, "Hints"),
        el("ol", {}, problem.hints.slice(0, shown).map((h) => el("li", { html: h }))));
    }
    if (progress.hints[`${problem.id}:solution`]) {
      help.append(solutionNode());
    } else if (fails < FAILS_BEFORE_SOLUTION && shown >= problem.hints.length) {
      help.append(el("p", { class: "small" },
        `A worked solution appears after ${FAILS_BEFORE_SOLUTION} checked attempts (${fails} so far).`));
    } else if (fails >= FAILS_BEFORE_SOLUTION) {
      buttons.append(el("button", { class: "btn quiet", onclick: () => {
        progress.hints[`${problem.id}:solution`] = true;
        saveProgress();
        render();
      } }, "Show solution"));
    }
    if (buttons.children.length) help.append(buttons);
  };
  return { node: help, render };
}

function renderProblem(problem, number, concept, onSolved) {
  return problem.kind === "workspace"
    ? renderWorkspaceProblem(problem, number, onSolved)
    : renderCodeProblem(problem, number, onSolved);
}

function renderCodeProblem(problem, number, onSolved) {
  const badge = el("span", { class: "badge" });
  const output = el("pre", { class: "output", "aria-live": "polite" });
  const feedback = el("div", { "aria-live": "polite" });
  const editorHost = el("div", { class: "editor" });
  const card = el("section", { class: "problem", id: `p-${problem.id}` });
  const help = makeHelp(problem, () => el("div", { class: "solution" },
    el("strong", {}, "One possible solution"),
    " — type it into the code box yourself, run it, and make sure you understand each line before pressing Check answer.",
    el("pre", {}, el("code", {}, problem.solution.trim()))));

  const setPassed = () => {
    const passed = !!progress.passed[problem.id];
    card.classList.toggle("passed", passed);
    badge.textContent = passed ? "✓ Solved" : "Not yet solved";
  };
  const showOutput = (result) => {
    output.replaceChildren();
    if (result.stdout) output.append(result.stdout);
    if (result.error) {
      output.append(el("span", { class: "err" }, (result.stdout && !result.stdout.endsWith("\n") ? "\n" : "") + result.error.text));
    }
    if (!result.stdout && !result.error) {
      output.append(el("span", { class: "placeholder" }, "(Your code ran without printing anything.)"));
    }
    feedback.replaceChildren();
    if (result.error && result.error.hint) {
      feedback.append(el("div", { class: "hint-box", html: "<strong>What this means:</strong> " + inlineCode(result.error.hint) }));
    }
  };

  let saveTimer = null;
  const editor = makeEditor(editorHost, progress.code[problem.id] ?? problem.starter, (value) => {
    progress.code[problem.id] = value;
    clearTimeout(saveTimer);
    saveTimer = setTimeout(saveProgress, 400);
  }, () => run());

  async function run() {
    if (runner.job) return;
    output.replaceChildren(el("span", { class: "placeholder" }, "Running…"));
    showOutput(await runner.submit({ type: "run", code: editor.get(), setup: problem.setup }));
  }

  async function check() {
    if (runner.job) return;
    output.replaceChildren(el("span", { class: "placeholder" }, "Checking…"));
    const result = await runner.submit({
      type: "check", code: editor.get(), setup: problem.setup, check: problem.check, variants: problem.variants,
    });
    showOutput(result);
    if (result.passed) {
      const first = !progress.passed[problem.id];
      progress.passed[problem.id] = true;
      feedback.append(el("div", { class: "feedback pass" }, "✓ Correct. Well done."));
      setPassed();
      saveProgress();
      if (first) onSolved();
    } else {
      progress.fails[problem.id] = (progress.fails[problem.id] || 0) + 1;
      saveProgress();
      feedback.append(el("div", { class: "feedback fail", html: "<strong>Not yet.</strong> " + inlineCode(result.feedback || "") }));
      help.render();
    }
  }

  card.append(
    el("div", { class: "problem-head" }, el("h2", {}, `Problem ${number}: ${problem.title}`), badge),
    el("div", { class: "prompt", html: problem.prompt }),
    problem.setup && el("div", { class: "given" },
      el("div", { class: "label" }, "Given (already run before your code)"),
      el("pre", {}, el("code", {}, problem.setup))),
    el("div", { class: "label" }, "Your code"),
    editorHost,
    el("div", { class: "actions" },
      el("button", { class: "btn", "data-runs": true, disabled: !!runner.job, onclick: run }, "▶ Run"),
      el("button", { class: "btn primary", "data-runs": true, disabled: !!runner.job, onclick: check }, "Check answer"),
      el("span", { class: "kbd" }, (/Mac|iPhone|iPad/.test(navigator.platform) ? "⌘" : "Ctrl") + "+Enter runs"),
      el("span", { class: "spacer" }),
      el("button", { class: "btn quiet", onclick: () => {
        if (editor.get() === problem.starter || confirm("Replace your code with the starting code for this problem?")) {
          editor.set(problem.starter);
        }
      } }, "Reset code")),
    el("div", { class: "label" }, "Output"),
    output, feedback, help.node);

  output.append(el("span", { class: "placeholder" }, "Press Run to see what your code prints."));
  setPassed();
  help.render();
  return { node: card, refresh: editor.refresh };
}

// One way of solving a terminal or git problem, as a list of steps.
function solutionSteps(problem) {
  const items = problem.solution.map((step) => {
    if (typeof step === "string") return el("li", {}, el("code", {}, step));
    if (step[0] === "fail") return el("li", {}, el("code", {}, step[1]), " (this reports a problem, which is expected)");
    if (step[0] === "interrupt") return el("li", {}, "Press Ctrl+C");
    if (step[0] === "write") {
      return el("li", {}, "In the editor, change ", el("code", {}, step[1].split("/").pop()), " so that it reads:",
        el("pre", {}, el("code", {}, step[2].trim())));
    }
    return null;
  });
  return el("div", { class: "solution" },
    el("strong", {}, "One possible solution"),
    " — type the commands yourself, and watch what each one changes.",
    el("ol", {}, items));
}

function renderWorkspaceProblem(problem, number, onSolved) {
  const badge = el("span", { class: "badge" });
  const feedback = el("div", { "aria-live": "polite" });
  const card = el("section", { class: "problem", id: `p-${problem.id}` });
  const help = makeHelp(problem, () => solutionSteps(problem));
  const setPassed = () => {
    const passed = !!progress.passed[problem.id];
    card.classList.toggle("passed", passed);
    badge.textContent = passed ? "✓ Solved" : "Not yet solved";
  };
  card.append(
    el("div", { class: "problem-head" }, el("h2", {}, `Problem ${number}: ${problem.title}`), badge),
    el("div", { class: "prompt", html: problem.prompt }));
  setPassed();

  if (!window.git || !window.GitShell || !window.MemFS) {
    card.append(el("div", { class: "feedback fail" }, "The practice terminal could not be loaded. Check your internet connection and reload the page."));
    return { node: card, refresh() {} };
  }
  const workspace = Workspace.create(problem, {
    git: window.git, MemFS: window.MemFS, GitShell: window.GitShell,
    runPython: (code, files) => (runner.job
      ? Promise.resolve({ stdout: "", error: { text: "Python is busy running something else. Try again in a moment." } })
      : runner.submit({ type: "run", code, files })),
  });
  card.workspace = workspace;   // used by automated tests

  async function check() {
    const message = await workspace.check();
    feedback.replaceChildren();
    if (message === null) {
      const first = !progress.passed[problem.id];
      progress.passed[problem.id] = true;
      feedback.append(el("div", { class: "feedback pass" }, "✓ Correct. Well done."));
      setPassed();
      saveProgress();
      if (first) onSolved();
    } else {
      progress.fails[problem.id] = (progress.fails[problem.id] || 0) + 1;
      saveProgress();
      feedback.append(el("div", { class: "feedback fail", html: "<strong>Not yet.</strong> " + inlineCode(message) }));
      help.render();
    }
  }

  card.append(
    workspace.node,
    el("div", { class: "actions" },
      el("button", { class: "btn primary", onclick: check }, "Check answer"),
      el("span", { class: "spacer" }),
      el("button", { class: "btn quiet", onclick: () => {
        if (confirm(problem.repo ? "Start this problem again? The files and repository go back to how they began."
                                 : "Start this problem again? The files go back to how they began.")) {
          feedback.replaceChildren();
          workspace.reset();
        }
      } }, "Reset")),
    feedback, help.node);
  help.render();
  return { node: card, refresh() {} };
}

// ---------------------------------------------------------------- pages

function renderConcept(concept) {
  const main = $("#main");
  const m = concept.module;
  const prev = concepts[concept.index - 1];
  const next = concepts[concept.index + 1];
  const nextButton = el("button", { class: "btn primary" });
  const note = el("span", { class: "note" });
  const banner = el("div");

  const updatePager = (celebrate) => {
    const done = conceptDone(concept);
    const lastOfModule = !next || next.module !== m;
    nextButton.disabled = !done && !unlockAll;
    nextButton.textContent = !next ? "Finish →" : lastOfModule ? `Next module: ${next.module.title} →` : "Next concept →";
    const left = concept.problems.filter((p) => !progress.passed[p.id]).length;
    note.textContent = done ? "" : `Solve ${left === 1 ? "the remaining problem" : `the remaining ${left} problems`} to continue.`;
    banner.replaceChildren();
    if (done && celebrate) {
      banner.append(el("div", { class: "banner" },
        lastOfModule ? `Module complete: ${m.title}. ` : "Concept complete. ",
        next ? "The next one is unlocked." : "That was the last one!"));
    }
  };
  nextButton.addEventListener("click", () => { location.hash = next ? conceptHash(next) : "#/progress"; });

  const wide = concept.problems.some((p) => p.kind === "workspace");
  const page = el("div", { class: wide ? "page wide" : "page" },
    el("div", { class: "crumb" }, `Module ${modules.indexOf(m)}: ${m.title} · Concept ${m.concepts.indexOf(concept) + 1} of ${m.concepts.length}`),
    el("h1", {}, concept.title),
    concept === m.concepts[0] && el("div", { class: "module-intro" },
      el("div", { html: m.intro }),
      el("p", { class: "source" }, el("strong", {}, "Day 1 builds on this: "), el("span", { html: m.day1 }))),
    el("div", { class: "lesson", html: concept.text }));

  const cards = concept.problems.map((p, i) => renderProblem(p, i + 1, concept, () => {
    renderSidebar(concept);
    renderOverall();
    updatePager(true);
  }));
  cards.forEach((c) => page.append(c.node));
  page.append(banner, el("div", { class: "pager" },
    prev && el("button", { class: "btn", onclick: () => { location.hash = conceptHash(prev); } }, "← Previous"),
    note, nextButton));
  updatePager(false);

  main.replaceChildren(page);
  cards.forEach((c) => c.refresh());
  document.title = `${concept.title} · FM Foundations`;
}

function renderLocked(concept) {
  const open = firstOpenConcept();
  $("#main").replaceChildren(el("div", { class: "page locked-page" },
    el("h1", {}, "🔒 " + concept.title),
    el("p", {}, "This concept unlocks once you have solved every problem in the concepts before it."),
    el("p", {}, el("a", { href: conceptHash(open) }, `Continue with “${open.title}”`))));
}

async function completionCode(name) {
  let mask = 0;
  modules.forEach((m, i) => { if (moduleDone(m)) mask |= 1 << i; });
  const clean = name.trim().toLowerCase().replace(/\s+/g, " ");
  const maskHex = mask.toString(16).toUpperCase().padStart(2, "0");
  const bytes = new TextEncoder().encode(`${CODE_SALT}|${clean}|${maskHex}`);
  const digest = new Uint8Array(await crypto.subtle.digest("SHA-256", bytes));
  const hex = [...digest].slice(0, 5).map((b) => b.toString(16).padStart(2, "0")).join("").toUpperCase();
  return `FM-${maskHex}-${hex}`;
}

function renderProgress() {
  const all = concepts.flatMap((c) => c.problems);
  const solved = all.filter((p) => progress.passed[p.id]).length;
  const modulesDone = modules.filter(moduleDone).length;
  const codeArea = el("div");
  const nameInput = el("input", { type: "text", id: "student-name", value: progress.name, placeholder: "Your full name", autocomplete: "name" });

  const showCode = async () => {
    const name = nameInput.value.trim();
    codeArea.replaceChildren();
    if (!modulesDone) {
      codeArea.append(el("p", { class: "small" }, "Your code will appear here once you have completed at least one module."));
    } else if (!name) {
      codeArea.append(el("p", { class: "small" }, "Enter your name to generate your code."));
    } else if (!window.crypto || !crypto.subtle) {
      codeArea.append(el("p", { class: "small" }, "Your browser can't generate a code on this page. Open the app over https."));
    } else {
      const code = await completionCode(name);
      codeArea.append(
        el("span", { class: "codebox" }, code),
        el("button", { class: "btn", onclick: (e) => {
          const copied = () => { e.target.textContent = "Copied"; };
          const refused = () => { e.target.textContent = "Couldn't copy: select the code and copy it yourself"; };
          if (navigator.clipboard) navigator.clipboard.writeText(code).then(copied, refused); else refused();
        } }, "Copy"),
        el("p", { class: "small" }, `This code covers ${modulesDone} of ${modules.length} modules and is tied to the name above. ` +
          "It changes each time you complete another module."),
        modulesDone === modules.length
          ? el("p", {}, el("strong", {}, "You have finished the pre-work. "),
              "Email your name, exactly as typed above, and this code to ",
              el("a", { href: `mailto:${SEND_TO}?subject=${encodeURIComponent("FM pre-work completion code")}&body=${encodeURIComponent(`Name: ${name}\nCode: ${code}`)}` }, SEND_TO),
              " before Day 1. One more thing to do before then: create a free GitHub account at ",
              el("a", { href: "https://github.com/signup", target: "_blank", rel: "noopener" }, "github.com/signup"),
              ". You did not need one for this app, but you will from the first hour of Day 1.")
          : el("p", { class: "small" }, `When all ${modules.length} modules are done, this page will tell you where to send the code.`));
    }
  };
  nameInput.addEventListener("input", () => { progress.name = nameInput.value; saveProgress(); showCode(); });

  const open = firstOpenConcept();
  $("#main").replaceChildren(el("div", { class: "page" },
    el("h1", {}, "My progress"),
    el("p", {}, solved === all.length
      ? "You have solved every problem. You are ready for Day 1 of the Financial Modelling course. One step is left: send your completion code (below)."
      : [`You have solved ${solved} of ${all.length} problems. `, el("a", { href: conceptHash(open) }, `Continue with “${open.title}”`), "."]),
    tracks.map((track) => [
      el("h3", {}, track.title, track.note && el("span", { class: "small" }, ` · ${track.note}`)),
      el("div", { class: "cards" }, modules.filter((m) => m.track === track.id).map((m) => {
        const ps = m.concepts.flatMap((c) => c.problems);
        const n = ps.filter((p) => progress.passed[p.id]).length;
        return el("div", { class: "card" },
          el("span", { class: "name" }, `${modules.indexOf(m)}. ${m.title}`),
          el("div", { class: "bar" }, el("div", { style: `width:${(100 * n) / ps.length}%` })),
          el("span", { class: "frac" }, n === ps.length ? "✓ done" : `${n}/${ps.length}`));
      })),
    ]),
    el("div", { class: "panel" },
      el("h2", {}, "Completion code"),
      el("p", {}, "A completion code is your proof of the modules you have finished. Finishing the pre-work means " +
        "completing all of them and sending the code to your instructor before Day 1."),
      el("p", {}, el("label", { for: "student-name" }, "Name "), el("br"), nameInput),
      codeArea),
    el("div", { class: "panel" },
      el("h2", {}, "About your saved work"),
      el("p", {}, "Your progress and code are saved in this browser on this device only. They are not sent anywhere, " +
        "so they won't follow you to another computer or browser, and clearing your browsing data erases them."),
      el("button", { class: "btn quiet", onclick: () => {
        if (confirm("Erase all your progress and saved code in this browser? This cannot be undone.")) {
          localStorage.removeItem(STORE_KEY);
          location.hash = "#/";
          location.reload();
        }
      } }, "Erase my progress"))));
  showCode();
  document.title = "My progress · FM Foundations";
}

// ---------------------------------------------------------------- routing

function route() {
  document.body.classList.remove("menu-open");
  const parts = location.hash.replace(/^#\/?/, "").split("/").filter(Boolean);
  let current = null;
  if (parts[0] === "progress") {
    renderProgress();
  } else {
    current = concepts.find((c) => c.module.id === parts[0] && c.id === parts[1])
      || concepts.find((c) => c.module.id === parts[0] && conceptUnlocked(c) && !conceptDone(c))
      || (parts[0] && concepts.find((c) => c.module.id === parts[0]))
      || firstOpenConcept();
    openModules.add(current.module.id);
    if (conceptUnlocked(current)) renderConcept(current); else renderLocked(current);
  }
  renderSidebar(current);
  renderOverall();
  window.scrollTo(0, 0);
}

async function main() {
  try {
    const data = await (await fetch("lessons.json")).json();
    modules = data.modules;
    tracks = data.tracks;
  } catch (err) {
    $("#main").replaceChildren(el("p", { class: "loading" },
      "The lessons could not be loaded. This app has to be opened through a web server (see the README), not by double-clicking index.html."));
    setStatus("bad", "Not loaded");
    return;
  }
  modules.forEach((m) => m.concepts.forEach((c) => { c.module = m; c.index = concepts.length; concepts.push(c); }));
  $("#menu-toggle").addEventListener("click", () => document.body.classList.toggle("menu-open"));
  runner.start();
  window.addEventListener("hashchange", route);
  route();
}

main();
