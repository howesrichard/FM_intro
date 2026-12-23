"use strict";
// The practice workspace for terminal and git problems: a file tree, an editor, a terminal
// and (for git problems) a picture of the repository. The commands themselves are in gitshell.js.

const Workspace = (() => {
  const h = (tag, attrs = {}, ...children) => {
    const node = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (k === "class") node.className = v;
      else if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
      else if (v !== false && v != null) node.setAttribute(k, v === true ? "" : v);
    }
    for (const child of children.flat()) if (child != null && child !== false) node.append(child);
    return node;
  };
  const svg = (tag, attrs = {}, text) => {
    const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
    if (text != null) node.textContent = text;
    return node;
  };
  const LANE_COLOURS = ["#1f5fa8", "#c2571a", "#1a7f4b", "#8a3ffc", "#b3261e", "#00707a"];

  // Draws commits as a graph, newest at the top, with branch labels.
  function drawGraph(data, emptyText) {
    if (!data || !data.commits.length) return h("p", { class: "ws-empty" }, emptyText);
    const ROW = 30, LANE = 18, PAD = 14, CHAR = 6.7;
    const lanes = [], place = new Map();
    data.commits.forEach((c, row) => {
      let lane = lanes.indexOf(c.oid);
      if (lane < 0) { lane = lanes.indexOf(null); if (lane < 0) lane = lanes.length; }
      lanes.forEach((oid, i) => { if (oid === c.oid) lanes[i] = null; });
      const [first, ...others] = c.parents;
      // Keep a line of history in the leftmost lane that is waiting for the same parent.
      const waiting = first ? lanes.indexOf(first) : -1;
      if (waiting > lane) lanes[waiting] = null;
      lanes[lane] = first && (waiting < 0 || waiting > lane) ? first : null;
      for (const p of others) {
        if (lanes.includes(p)) continue;
        const free = lanes.indexOf(null, lane + 1);
        if (free < 0) lanes.push(p); else lanes[free] = p;
      }
      place.set(c.oid, { row, lane });
    });
    const width = Math.max(...[...place.values()].map((p) => p.lane)) + 1;
    const textX = PAD + width * LANE + 6;
    const root = svg("svg", { class: "ws-graph", height: data.commits.length * ROW, role: "img", "aria-label": "Commit history" });
    const x = (lane) => PAD + lane * LANE, y = (row) => row * ROW + ROW / 2;
    for (const c of data.commits) {
      const from = place.get(c.oid);
      for (const parent of c.parents) {
        const to = place.get(parent);
        if (!to) continue;
        const colour = LANE_COLOURS[Math.max(from.lane, to.lane) % LANE_COLOURS.length];
        const d = from.lane === to.lane
          ? `M${x(from.lane)} ${y(from.row)} L${x(to.lane)} ${y(to.row)}`
          : `M${x(from.lane)} ${y(from.row)} C${x(from.lane)} ${y(from.row) + ROW * 0.8},${x(to.lane)} ${y(to.row) - ROW * 0.8},${x(to.lane)} ${y(to.row)}`;
        root.append(svg("path", { d, stroke: colour, "stroke-width": 2, fill: "none" }));
      }
    }
    let widest = 0;
    for (const c of data.commits) {
      const { row, lane } = place.get(c.oid);
      root.append(svg("circle", { cx: x(lane), cy: y(row), r: 5.5, fill: LANE_COLOURS[lane % LANE_COLOURS.length], stroke: "#fff", "stroke-width": 1.5 }));
      let tx = textX;
      root.append(svg("text", { x: tx, y: y(row) + 4, class: "ws-oid" }, c.oid.slice(0, 7)));
      tx += 7 * CHAR + 8;
      for (const ref of data.refs.filter((r) => r.oid === c.oid)) {
        const label = ref.head ? `HEAD → ${ref.name}` : ref.name;
        const w = label.length * CHAR + 12;
        root.append(svg("rect", { x: tx, y: y(row) - 9, width: w, height: 18, rx: 9, class: `ws-ref ws-ref-${ref.kind}${ref.head ? " ws-ref-head" : ""}` }));
        root.append(svg("text", { x: tx + 6, y: y(row) + 4, class: `ws-ref-text${ref.kind === "remote" ? " ws-ref-text-remote" : ""}` }, label));
        tx += w + 5;
      }
      root.append(svg("text", { x: tx + 2, y: y(row) + 4, class: "ws-msg" }, c.message.length > 60 ? c.message.slice(0, 57) + "…" : c.message));
      widest = Math.max(widest, tx + 2 + Math.min(c.message.length, 60) * CHAR);
    }
    root.setAttribute("width", Math.ceil(widest + 10));
    return root;
  }

  // deps: { git, MemFS, GitShell, runPython(code, files) -> Promise<{stdout, error}> }
  function create(problem, deps) {
    let ws = null, shell = null, busy = false, openPath = null, editor = null, settingEditor = false;
    let gitToken = 0, historyIndex = -1, typed = [];
    const HOME = deps.GitShell.HOME;

    const tree = h("div", { class: "ws-tree" });
    const screen = h("div", { class: "ws-screen", "aria-live": "polite" });
    const promptEl = h("span", { class: "ws-prompt" });
    const input = h("input", { class: "ws-input", type: "text", spellcheck: "false", autocapitalize: "off", autocomplete: "off", autocorrect: "off", "aria-label": "Terminal command" });
    const line = h("div", { class: "ws-line" }, promptEl, input);
    const term = h("div", { class: "ws-term", onclick: () => { if (!String(window.getSelection())) input.focus(); } }, screen, line);
    const editorName = h("span", { class: "ws-editor-name" });
    const editorHost = h("div", { class: "ws-editor-host" });
    const editorPane = h("div", { class: "ws-editor", hidden: true },
      h("div", { class: "ws-bar" }, editorName, h("span", { class: "ws-bar-note" }, "Changes are saved automatically"),
        h("button", { class: "ws-bar-button", onclick: () => closeEditor() }, "Close")),
      editorHost);
    const gitPane = problem.repo ? h("div", { class: "ws-git" }) : null;

    const root = h("div", { class: "ws" },
      h("div", { class: "ws-top" },
        h("div", { class: "ws-files" }, h("div", { class: "ws-bar" }, "Files"), tree),
        h("div", { class: "ws-main" },
          editorPane,
          h("div", { class: "ws-bar" }, "Terminal",
            h("span", { class: "ws-bar-note" }, "Tab completes · ↑ recalls"),
            h("button", { class: "ws-bar-button", title: "Stop whatever is running", onclick: () => { interrupt(); input.focus(); } }, "Ctrl+C")),
          term)),
      gitPane);

    // ---------------------------------------------------------- terminal

    function write(segments) {
      for (const seg of segments) screen.append(seg.cls ? h("span", { class: "t-" + seg.cls }, seg.text) : seg.text);
    }
    function promptParts(info) {
      if (info.text !== undefined) return [info.text];
      return [h("span", { class: "t-user" }, "student"), " ", h("span", { class: "t-dir" }, info.path),
        info.branch ? h("span", { class: "t-branch" }, ` (${info.branch})`) : null, " $ "];
    }
    async function showPrompt() {
      promptEl.replaceChildren(...promptParts(await shell.promptInfo()).filter((p) => p != null));
      term.scrollTop = term.scrollHeight;
    }
    function echo(text, suffix = "") {
      const copy = promptEl.cloneNode(true);
      copy.className = "";
      screen.append(copy, text + suffix + "\n");
    }

    // Lines entered while a command is still running (a slow `python`, say) wait their turn,
    // as they would in a real terminal, instead of being lost or glued to the next line.
    const waiting = [];
    async function submit(text) {
      input.value = "";
      if (busy) { waiting.push(text); return; }
      busy = true;
      echo(text);
      if (text.trim()) typed.push(text);
      historyIndex = -1;
      const result = await shell.exec(text);
      if (result.clear) screen.replaceChildren();
      write(result.segments);
      busy = false;
      await refresh();
      if (waiting.length) submit(waiting.shift());
    }
    function interrupt() {
      if (busy) return;
      echo(input.value, "^C");
      input.value = "";
      const mode = shell.interrupt();
      if (mode === "python") screen.append("KeyboardInterrupt\n");   // real Python stays at >>>
      showPrompt();
    }

    input.addEventListener("keydown", async (e) => {
      if (e.key === "Enter") {
        e.preventDefault();
        submit(input.value);
      } else if (e.key === "Tab") {
        e.preventDefault();
        if (busy || shell.mode) return;
        const upTo = input.value.slice(0, input.selectionStart);
        const result = await shell.complete(upTo);
        if (result.options.length && result.line === upTo) {
          echo(input.value);
          screen.append(result.options.join("  ") + "\n");
          term.scrollTop = term.scrollHeight;
        }
        input.value = result.line + input.value.slice(upTo.length);
      } else if (e.key === "ArrowUp" || e.key === "ArrowDown") {
        e.preventDefault();
        if (!typed.length) return;
        if (historyIndex < 0) historyIndex = typed.length;
        historyIndex = Math.max(0, Math.min(typed.length, historyIndex + (e.key === "ArrowUp" ? -1 : 1)));
        input.value = typed[historyIndex] || "";
      } else if (e.ctrlKey && e.key.toLowerCase() === "c" && input.selectionStart === input.selectionEnd) {
        e.preventDefault();
        interrupt();
      } else if (e.ctrlKey && e.key.toLowerCase() === "l") {
        e.preventDefault();
        screen.replaceChildren();
      } else if (e.ctrlKey && e.key.toLowerCase() === "d" && shell.mode === "python") {
        e.preventDefault();
        submit("exit()");
      }
    });

    // ---------------------------------------------------------- files and editor

    function renderTree() {
      const list = (dir, depth) => {
        const items = [];
        for (const name of ws.fs.readdirSync(dir)) {
          if (name === ".git") continue;
          const path = dir + "/" + name;
          const pad = `padding-left:${8 + depth * 14}px`;
          if (ws.fs.isDirSync(path)) {
            items.push(h("div", { class: "ws-node ws-folder" + (path === shell.cwd ? " ws-here" : ""), style: pad }, "▾ " + name));
            items.push(...list(path, depth + 1));
          } else {
            items.push(h("button", { class: "ws-node ws-file" + (path === openPath ? " ws-open" : ""), style: pad, title: "Open in the editor", onclick: () => openFile(path) }, name));
          }
        }
        return items;
      };
      tree.replaceChildren(
        h("div", { class: "ws-node ws-folder" + (shell.cwd === HOME ? " ws-here" : ""), style: "padding-left:8px" }, "▾ ~ (home)"),
        ...list(HOME, 1));
    }

    function makeEditor(text, python) {
      editorHost.replaceChildren();
      const changed = (value) => {
        if (settingEditor || !openPath) return;
        ws.fs.writeFileSync(openPath, value);
        renderGit();
      };
      if (window.CodeMirror) {
        const cm = CodeMirror(editorHost, { value: text, mode: python ? "python" : null, lineNumbers: true, indentUnit: 4, tabSize: 4, viewportMargin: Infinity, lineWrapping: true,
          extraKeys: { Tab: (ed) => ed.replaceSelection("    ", "end") } });
        cm.on("change", () => changed(cm.getValue()));
        setTimeout(() => cm.refresh(), 0);
        return { get: () => cm.getValue(), set: (v) => cm.setValue(v), focus: () => cm.focus() };
      }
      const area = h("textarea", { spellcheck: "false", "aria-label": "File contents" });
      area.value = text;
      area.addEventListener("input", () => changed(area.value));
      editorHost.append(area);
      return { get: () => area.value, set: (v) => { area.value = v; }, focus: () => area.focus() };
    }
    function openFile(path) {
      if (!ws.fs.isFileSync(path)) return;
      openPath = path;
      editorName.textContent = shell.display(path);
      editorPane.hidden = false;
      editor = makeEditor(ws.fs.readFileSync(path, "utf8"), path.endsWith(".py"));
      renderTree();
    }
    function closeEditor() {
      openPath = null;
      editor = null;
      editorPane.hidden = true;
      editorHost.replaceChildren();
      renderTree();
    }
    // After a command, the open file may have been changed, moved or deleted.
    function syncEditor() {
      if (!openPath) return;
      if (!ws.fs.isFileSync(openPath)) { closeEditor(); return; }
      const text = ws.fs.readFileSync(openPath, "utf8");
      if (text !== editor.get()) {
        settingEditor = true;
        editor.set(text);
        settingEditor = false;
      }
    }

    // ---------------------------------------------------------- the repository picture

    async function renderGit() {
      if (!gitPane) return;
      const token = ++gitToken;
      const dir = shell.resolve(problem.repo);
      const parts = [];
      const bar = h("div", { class: "ws-bar" }, "Your repository");
      let local;
      if (!ws.fs.isDirSync(dir + "/.git")) {
        parts.push(bar);
        local = h("p", { class: "ws-empty" }, `${shell.display(dir)} is not a git repository yet.`);
      } else {
        const status = await shell.status(dir);
        const graph = await shell.graphData(dir);
        if (status.merging) bar.append(h("span", { class: "ws-bar-note ws-merging" }, "merge in progress"));
        const column = (title, note, items, cls) => h("div", { class: "ws-col" },
          h("div", { class: "ws-col-title" }, title), h("div", { class: "ws-col-note" }, note),
          items.length ? h("ul", {}, items.map((i) => h("li", { class: cls }, i))) : h("p", { class: "ws-empty" }, "nothing"));
        const working = [
          ...status.conflicts.map((p) => `conflict: ${p}`),
          ...status.unstaged.map((c) => `${c.kind}: ${c.path}`),
          ...status.untrackedShown.map((p) => `untracked: ${p}`)];
        parts.push(bar, h("div", { class: "ws-cols" },
          column("Working folder", "changed, not yet staged", working, "ws-bad"),
          h("div", { class: "ws-arrow" }, "git add →"),
          column("Staging area", "will go into the next commit", status.staged.map((c) => `${c.kind}: ${c.path}`), "ws-good"),
          h("div", { class: "ws-arrow" }, "git commit ↓")));
        local = drawGraph(graph, "No commits yet.");
      }
      const commits = h("div", { class: "ws-commits" },
        h("div", { class: "ws-col" }, h("div", { class: "ws-col-title" }, "Commits"),
          h("div", { class: "ws-col-note" }, "on your machine, newest at the top"), h("div", { class: "ws-graph-wrap" }, local)));
      if (ws.hub) {
        const repo = Object.values(ws.hub.repos)[0];
        const graph = await ws.hubShell.graphData(repo.dir);
        graph.refs.forEach((r) => { r.head = false; });
        commits.append(
          h("div", { class: "ws-arrow" }, "git push →", h("br"), "← git pull"),
          h("div", { class: "ws-col ws-col-remote" }, h("div", { class: "ws-col-title" }, "GitHub (pretend)"),
            h("div", { class: "ws-col-note" }, repo.url.replace("https://", "").replace(/\.git$/, "")),
            h("div", { class: "ws-graph-wrap" }, drawGraph(graph, "This repository is empty."))));
      }
      parts.push(commits);
      if (token === gitToken) gitPane.replaceChildren(...parts);
    }

    async function refresh() {
      syncEditor();
      renderTree();
      await showPrompt();
      await renderGit();
    }

    // Everything readable in the folder a script is run from, so that it can open data files.
    function filesBelow(dir) {
      const files = {};
      const walk = (path, prefix) => {
        for (const name of ws.fs.readdirSync(path)) {
          if (name === ".git") continue;
          if (ws.fs.isDirSync(path + "/" + name)) walk(path + "/" + name, prefix + name + "/");
          else if (ws.fs.statSync(path + "/" + name).size < 200000) files[prefix + name] = ws.fs.readFileSync(path + "/" + name, "utf8");
        }
      };
      walk(dir, "");
      return files;
    }

    async function reset() {
      busy = true;
      ws = await deps.GitShell.buildWorkspace(problem.scenario, {
        git: deps.git, MemFS: deps.MemFS,
        runPython: (code, sh) => deps.runPython(code, filesBelow(sh.cwd)),
        onOpen: (path) => openFile(path),
      });
      shell = ws.shell;
      typed = [];
      screen.replaceChildren();
      closeEditor();
      busy = false;
      await refresh();
    }

    return {
      node: root,
      ready: reset(),
      reset,
      check: () => shell.check(problem.checks, problem.repo),
      // For automated testing: type a line as the student would, or edit a file in the editor.
      type: (text) => submit(text),
      interrupt,
      edit: (path, text) => { if (!ws.fs.isFileSync(shell.resolve(path))) ws.fs.writeFileSync(shell.resolve(path), ""); openFile(shell.resolve(path)); editor.set(text); if (!window.CodeMirror) { ws.fs.writeFileSync(openPath, text); renderGit(); } },
      settle: () => renderGit(),
    };
  }

  return { create };
})();
