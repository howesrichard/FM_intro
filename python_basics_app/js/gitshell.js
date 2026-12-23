// The practice terminal: a small shell plus the git commands taught in the lessons, working
// on an in-memory file system (memfs.js) with a real git engine (isomorphic-git).
// Also builds each problem's starting state and evaluates its checks.
// Works both in the browser and in Node (for tools/selftest_workspace.js).
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.GitShell = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  const HOME = "/home/student";
  const GIT_COMMANDS = ["add", "branch", "checkout", "clone", "commit", "config", "diff", "fetch", "init", "log",
    "merge", "pull", "push", "remote", "reset", "restore", "status", "switch"];
  const SHELL_COMMANDS = ["cat", "cd", "clear", "code", "cp", "echo", "git", "head", "help", "history", "ls", "mkdir",
    "mv", "pwd", "python", "rm", "rmdir", "tail", "touch", "whoami"];
  const NOT_HERE = ["grep", "find", "less", "more", "wc", "sudo", "pip", "pip3", "man", "chmod", "curl", "wget", "ssh",
    "sort", "diff", "tree", "which", "export", "apt", "conda", "jupyter", "gh"];
  const EDITORS = ["nano", "vim", "vi", "emacs", "notepad"];
  const GIT_NOT_HERE = ["stash", "revert", "rebase", "show", "tag", "cherry-pick", "rm", "mv", "blame", "bisect", "reflog", "clean"];

  const short = (oid) => oid.slice(0, 7);
  const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;
  const cleanUrl = (url) => String(url).trim().replace(/\/+$/, "").replace(/\.git$/, "").toLowerCase();

  function normalize(path) {
    const parts = [];
    for (const part of path.split("/")) {
      if (part === "" || part === ".") continue;
      if (part === "..") parts.pop(); else parts.push(part);
    }
    return "/" + parts.join("/");
  }

  // Splits a command line into commands (separated by &&), each with its words and any
  // output redirection. Reports an unfinished quote so the terminal can wait for more.
  // `quoted` records, for each word, whether any of it was quoted or escaped: such a word
  // is taken literally rather than expanded as a wildcard pattern.
  function tokenize(line) {
    const commands = [];
    let args = [], quoted = [], redirect = null, word = "", inWord = false, literal = false, quote = null, wantFile = null;
    const endWord = () => {
      if (!inWord) return;
      if (wantFile) { redirect = { op: wantFile, file: word }; wantFile = null; } else { args.push(word); quoted.push(literal); }
      word = ""; inWord = false; literal = false;
    };
    const endCommand = () => { endWord(); if (args.length) commands.push({ args, quoted, redirect }); args = []; quoted = []; redirect = null; };
    for (let i = 0; i < line.length; i++) {
      const ch = line[i];
      if (quote) {
        if (ch === quote) quote = null; else word += ch;
      } else if (ch === '"' || ch === "'") {
        quote = ch; inWord = true; literal = true;
      } else if (ch === "\\" && i + 1 < line.length) {
        word += line[++i]; inWord = true; literal = true;
      } else if (/\s/.test(ch)) {
        endWord();
      } else if (ch === "&" && line[i + 1] === "&") {
        endCommand(); i++;
      } else if (ch === ";") {
        endCommand();
      } else if (ch === "<" && !inWord) {
        // A placeholder such as <url> typed literally: keep it whole, so that the command can
        // explain it, rather than letting the closing > start an output redirection.
        const close = line.indexOf(">", i);
        if (close > i && /^<[\w .-]*$/.test(line.slice(i, close))) { word = line.slice(i, close + 1); inWord = true; i = close; }
        else { word += ch; inWord = true; }
      } else if (ch === ">") {
        endWord();
        wantFile = line[i + 1] === ">" ? ">>" : ">";
        if (wantFile === ">>") i++;
      } else if (ch === "#" && !inWord) {
        break;
      } else {
        word += ch; inWord = true;
      }
    }
    if (quote) return { incomplete: true };
    endCommand();
    return { commands };
  }

  // A line-by-line comparison of two texts, as a list of [" " | "-" | "+", line].
  function diffLines(oldText, newText) {
    const toLines = (t) => { const l = t.split("\n"); if (l[l.length - 1] === "") l.pop(); return l; };
    const a = toLines(oldText), b = toLines(newText);
    const lcs = Array.from({ length: a.length + 1 }, () => new Array(b.length + 1).fill(0));
    for (let i = a.length - 1; i >= 0; i--) {
      for (let j = b.length - 1; j >= 0; j--) {
        lcs[i][j] = a[i] === b[j] ? lcs[i + 1][j + 1] + 1 : Math.max(lcs[i + 1][j], lcs[i][j + 1]);
      }
    }
    const ops = [];
    let i = 0, j = 0;
    while (i < a.length && j < b.length) {
      if (a[i] === b[j]) { ops.push([" ", a[i]]); i++; j++; }
      else if (lcs[i + 1][j] >= lcs[i][j + 1]) ops.push(["-", a[i++]]);
      else ops.push(["+", b[j++]]);
    }
    while (i < a.length) ops.push(["-", a[i++]]);
    while (j < b.length) ops.push(["+", b[j++]]);
    return ops;
  }

  class Shell {
    // options: fs (MemFS), git (isomorphic-git), hub (the pretend GitHub: {fs, repos}),
    // home, user ({name, email}), runPython (async code => {stdout, error}), onOpen (path => void)
    constructor(options) {
      Object.assign(this, { home: HOME, user: { name: "Student", email: "student@example.com" }, hub: null }, options);
      this.cwd = this.home;
      this.previous = this.home;
      this.events = [];     // what the student has done, for the checks
      this.history = [];
      this.mode = null;     // null, or "cat" / "python" / "quote" while the terminal is waiting
      this.pending = "";
      this.out = [];
    }

    // ------------------------------------------------------------ plumbing

    print(text = "", cls = null) { this.out.push({ text: text + "\n", cls }); }
    resolve(path) {
      if (path === "~") return this.home;
      if (path.startsWith("~/")) path = this.home + path.slice(1);
      return normalize(path.startsWith("/") ? path : this.cwd + "/" + path);
    }
    display(path) { return path === this.home ? "~" : path.startsWith(this.home + "/") ? "~" + path.slice(this.home.length) : path; }

    async promptInfo() {
      if (this.mode === "quote") return { text: "> " };
      if (this.mode === "python") return { text: ">>> " };
      if (this.mode === "cat") return { text: "" };
      const repo = this.findRepo();
      let branch = null;
      if (repo) branch = (await this.git.currentBranch({ fs: this.fs, dir: repo })) || null;
      return { path: this.display(this.cwd), branch };
    }

    // Ctrl+C
    // Ctrl+C. At the Python prompt it interrupts the line but stays in Python, as real Python
    // does (the lesson teaches exit() for leaving); everywhere else it returns to the shell.
    interrupt() {
      const mode = this.mode;
      this.events.push({ type: "interrupt", mode });
      if (mode !== "python") this.mode = null;
      this.pending = "";
      return mode;
    }

    async exec(line) {
      this.out = [];
      this.cleared = false;
      let ok = true;
      if (this.mode === "cat") {
        this.print(line);   // cat with no file simply repeats what you type
      } else if (this.mode === "python") {
        if (/^\s*(exit|quit)\(\)\s*$/.test(line)) { this.mode = null; this.events.push({ type: "left-python" }); }
        else if (/^\s*(exit|quit)\s*$/.test(line)) this.print("Use exit() to exit", "note");   // what real Python says
        else if (line.trim()) await this.pythonLine(line);
      } else {
        if (this.mode === "quote") { line = this.pending + "\n" + line; this.mode = null; }
        const parsed = tokenize(line);
        if (parsed.incomplete) {
          this.mode = "quote";
          this.pending = line;
        } else if (parsed.commands.length) {
          this.history.push(line);
          for (const command of parsed.commands) {
            const placeholder = command.args.find((a) => /^<[\w .-]+>$/.test(a));
            if (placeholder) {
              this.print(`${placeholder} is a placeholder: it stands for the real ${placeholder.slice(1, -1)}, which goes in its place without the angle brackets.`, "note");
              ok = false;
              break;
            }
            try {
              ok = (await this.run(command)) !== false;
            } catch (err) {
              ok = false;
              this.print(`Something unexpected went wrong in the practice terminal (${err.code || err.message}). Press Reset if the workspace looks broken.`, "err");
            }
            if (!ok) break;
          }
          this.events.push({ type: "cmd", line: line.trim(), ok });
        }
      }
      return { segments: this.out, clear: this.cleared, ok };
    }

    // Wildcards. A word containing * (unless it was quoted) is replaced by the names it
    // matches, in alphabetical order, before the command runs, as bash does. A pattern that
    // matches nothing is left as typed, so the command reports "No such file or directory".
    expand(args, quoted = []) {
      const out = [];
      args.forEach((word, i) => {
        if (quoted[i] || !word.includes("*")) { out.push(word); return; }
        const matches = this.glob(word);
        out.push(...(matches.length ? matches : [word]));
      });
      return out;
    }

    glob(pattern) {
      const escape = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      const parts = pattern.split("/");
      let found = [{ typed: [], path: this.cwd }];
      if (parts[0] === "") { found = [{ typed: [""], path: "" }]; parts.shift(); }
      else if (parts[0] === "~") { found = [{ typed: [this.home], path: this.home }]; parts.shift(); }   // bash prints ~ expanded
      for (const part of parts) {
        const next = [];
        if (!part.includes("*")) {
          for (const f of found) next.push({ typed: [...f.typed, part], path: part ? normalize(f.path + "/" + part) : f.path });
        } else {
          const re = new RegExp("^" + part.split("*").map(escape).join(".*") + "$");
          for (const f of found) {
            const dir = f.path || "/";
            if (!this.fs.isDirSync(dir)) continue;
            for (const name of this.fs.readdirSync(dir).sort()) {
              if (name.startsWith(".") && !part.startsWith(".")) continue;   // * skips hidden files, as in bash
              if (re.test(name)) next.push({ typed: [...f.typed, name], path: normalize(dir + "/" + name) });
            }
          }
        }
        found = next;
      }
      return found.filter((f) => this.fs.existsSync(f.path || "/")).map((f) => f.typed.join("/"));
    }

    async run({ args, quoted, redirect }) {
      const [name, ...rest] = this.expand(args, quoted);
      if (redirect && name !== "echo" && name !== "cat") {
        this.print("Sending output to a file with > is only available with echo in this practice terminal.", "err");
        return false;
      }
      switch (name) {
        case "pwd": this.print(this.cwd); return true;
        case "ls": return this.ls(rest);
        case "cd": return this.cd(rest);
        case "mkdir": return this.mkdir(rest);
        case "rmdir": return this.rmdir(rest);
        case "touch": return this.touch(rest);
        case "cat": return this.cat(rest, redirect);
        case "head": case "tail": return this.headTail(name, rest);
        case "cp": return this.cp(rest);
        case "mv": return this.mv(rest);
        case "rm": return this.rm(rest);
        case "echo": return this.echo(rest, redirect);
        case "clear": this.cleared = true; return true;
        case "history": this.history.forEach((h, i) => this.print(`${String(i + 1).padStart(5)}  ${h}`)); return true;
        case "whoami": this.print("student"); return true;
        case "help": this.print("Commands in this practice terminal:\n  " + SHELL_COMMANDS.join("  ") + "\nGit commands:\n  git " + GIT_COMMANDS.join("  git ")); return true;
        case "code": return this.open(rest);
        case "python": case "python3": return this.python(rest);
        case "git": return this.gitCommand(rest);
        case "exit": this.print("There is nothing to exit here; this terminal stays open.", "note"); return true;
        default:
          if (EDITORS.includes(name)) {
            this.print(`Editors that run inside the terminal, such as ${name}, aren't available here. Click a file in the Files panel to edit it.`, "note");
          } else if (NOT_HERE.includes(name)) {
            this.print(`${name} is a real command, but it isn't available in this practice terminal.`, "note");
          } else {
            this.print(`bash: ${name}: command not found`, "err");
            const glued = name.match(/^(ls|cd|rm|cp|mv|cat|mkdir|rmdir|touch|head|tail|git|python)(?=[-.]|\w*$)/);
            if (name !== name.toLowerCase() && SHELL_COMMANDS.includes(name.toLowerCase())) {
              this.print(`Commands are lower-case: try ${name.toLowerCase()}.`, "note");
            } else if (glued && glued[1] !== name) {
              this.print(`Put a space between the command and what follows it: ${glued[1]} ${name.slice(glued[1].length)}`, "note");
            }
          }
          return false;
      }
    }

    flags(args, allowed, command) {
      const flags = new Set(), rest = [];
      for (const arg of args) {
        if (arg.startsWith("-") && arg.length > 1 && !/^-\d/.test(arg)) {
          for (const f of arg.startsWith("--") ? [arg] : arg.slice(1).split("")) {
            if (!allowed.includes(f)) {
              this.print(`${command}: the option '${arg}' isn't available in this practice terminal`, "err");
              return null;
            }
            flags.add(f);
          }
        } else rest.push(arg);
      }
      return { flags, rest };
    }

    // ------------------------------------------------------------ files and folders

    ls(args) {
      const parsed = this.flags(args, ["a", "l", "1"], "ls");
      if (!parsed) return false;
      const { flags, rest } = parsed;
      let ok = true;
      const targets = rest.length ? rest : ["."];
      targets.forEach((target, index) => {
        const path = this.resolve(target);
        if (!this.fs.existsSync(path)) {
          this.print(`ls: cannot access '${target}': No such file or directory`, "err");
          ok = false;
          return;
        }
        if (!this.fs.isDirSync(path)) { this.print(target); return; }
        if (targets.length > 1) this.print((index ? "\n" : "") + target + ":");
        let names = this.fs.readdirSync(path);
        if (flags.has("a")) names = [".", "..", ...names]; else names = names.filter((n) => !n.startsWith("."));
        const isDir = (n) => n === "." || n === ".." || this.fs.isDirSync(path + "/" + n);
        if (flags.has("l") || flags.has("1")) {
          for (const n of names) {
            const prefix = flags.has("l") ? (isDir(n) ? "drwxr-xr-x  " : "-rw-r--r--  ") : "";
            this.out.push({ text: prefix, cls: null }, { text: n + "\n", cls: isDir(n) ? "dir" : null });
          }
        } else if (names.length) {
          names.forEach((n, i) => this.out.push({ text: n + (i < names.length - 1 ? "  " : "\n"), cls: isDir(n) ? "dir" : null }));
        }
      });
      return ok;
    }

    cd(args) {
      if (args.length > 1) { this.print("bash: cd: too many arguments", "err"); return false; }
      const target = args[0] === "-" ? this.previous : this.resolve(args[0] || "~");
      if (!this.fs.existsSync(target)) { this.print(`bash: cd: ${args[0]}: No such file or directory`, "err"); return false; }
      if (!this.fs.isDirSync(target)) { this.print(`bash: cd: ${args[0]}: Not a directory`, "err"); return false; }
      this.previous = this.cwd;
      this.cwd = target;
      return true;
    }

    mkdir(args) {
      const parsed = this.flags(args, ["p"], "mkdir");
      if (!parsed) return false;
      if (!parsed.rest.length) { this.print("mkdir: missing operand", "err"); return false; }
      let ok = true;
      for (const name of parsed.rest) {
        const path = this.resolve(name);
        if (parsed.flags.has("p")) {
          try { this.fs.mkdirSync(path, { recursive: true }); } catch (e) { this.print(`mkdir: cannot create directory '${name}': Not a directory`, "err"); ok = false; }
        } else if (this.fs.existsSync(path)) {
          this.print(`mkdir: cannot create directory '${name}': File exists`, "err"); ok = false;
        } else {
          try { this.fs.mkdirSync(path); } catch (e) { this.print(`mkdir: cannot create directory '${name}': No such file or directory`, "err"); ok = false; }
        }
      }
      return ok;
    }

    rmdir(args) {
      let ok = true;
      for (const name of args) {
        const path = this.resolve(name);
        if (!this.fs.isDirSync(path)) { this.print(`rmdir: failed to remove '${name}': ${this.fs.existsSync(path) ? "Not a directory" : "No such file or directory"}`, "err"); ok = false; }
        else if (this.fs.readdirSync(path).length) { this.print(`rmdir: failed to remove '${name}': Directory not empty`, "err"); ok = false; }
        else this.fs.rmdirSync(path);
      }
      return ok;
    }

    touch(args) {
      if (!args.length) { this.print("touch: missing file operand", "err"); return false; }
      let ok = true;
      for (const name of args) {
        const path = this.resolve(name);
        try {
          if (this.fs.existsSync(path)) this.fs.touchSync(path); else this.fs.writeFileSync(path, "");
        } catch (e) { this.print(`touch: cannot touch '${name}': No such file or directory`, "err"); ok = false; }
      }
      return ok;
    }

    readText(name, command) {
      const path = this.resolve(name);
      if (!this.fs.existsSync(path)) { this.print(`${command}: ${name}: No such file or directory`, "err"); return null; }
      if (this.fs.isDirSync(path)) { this.print(`${command}: ${name}: Is a directory`, "err"); return null; }
      return this.fs.readFileSync(path, "utf8");
    }

    cat(args, redirect) {
      if (!args.length) {
        // Real cat waits for typed input until Ctrl+C: a classic way to get "stuck".
        this.mode = "cat";
        return true;
      }
      let ok = true, text = "";
      for (const name of args) {
        const part = this.readText(name, "cat");
        if (part === null) ok = false; else text += part;
      }
      if (redirect) return ok && this.writeOut(redirect, text);
      if (text) this.print(text.replace(/\n$/, ""));
      return ok;
    }

    headTail(command, args) {
      let count = 10;
      const files = [];
      for (let i = 0; i < args.length; i++) {
        if (args[i] === "-n") count = parseInt(args[++i], 10);
        else if (/^-\d+$/.test(args[i])) count = parseInt(args[i].slice(1), 10);
        else files.push(args[i]);
      }
      if (!files.length || Number.isNaN(count)) { this.print(`usage: ${command} -n 5 file`, "err"); return false; }
      let ok = true;
      for (const name of files) {
        const text = this.readText(name, command);
        if (text === null) { ok = false; continue; }
        const lines = text.replace(/\n$/, "").split("\n");
        const chosen = command === "head" ? lines.slice(0, count) : lines.slice(Math.max(0, lines.length - count));
        if (text) this.print(chosen.join("\n"));
      }
      return ok;
    }

    cp(args) {
      const parsed = this.flags(args, ["r", "R"], "cp");
      if (!parsed) return false;
      if (parsed.rest.length !== 2) { this.print("cp: give a source and a destination, as in: cp report.txt backup.txt", "err"); return false; }
      const [from, to] = parsed.rest;
      const src = this.resolve(from);
      let dst = this.resolve(to);
      if (!this.fs.existsSync(src)) { this.print(`cp: cannot stat '${from}': No such file or directory`, "err"); return false; }
      if (this.fs.isDirSync(src) && !parsed.flags.has("r") && !parsed.flags.has("R")) {
        this.print(`cp: -r not specified; omitting directory '${from}'`, "err"); return false;
      }
      if (this.fs.isDirSync(dst)) dst += "/" + src.split("/").pop();
      if (dst === src || dst.startsWith(src + "/")) { this.print(`cp: '${from}' and '${to}' are the same place`, "err"); return false; }
      try { this.fs.copySync(src, dst); } catch (e) { this.print(`cp: cannot create '${to}': No such file or directory`, "err"); return false; }
      return true;
    }

    mv(args) {
      if (args.length !== 2) { this.print("mv: give a source and a destination, as in: mv old.txt new.txt", "err"); return false; }
      const [from, to] = args;
      const src = this.resolve(from);
      let dst = this.resolve(to);
      if (!this.fs.existsSync(src)) { this.print(`mv: cannot stat '${from}': No such file or directory`, "err"); return false; }
      if (this.fs.isDirSync(dst)) dst += "/" + src.split("/").pop();
      if (dst === src) return true;
      if (dst.startsWith(src + "/")) { this.print(`mv: cannot move '${from}' to a subdirectory of itself`, "err"); return false; }
      try { this.fs.copySync(src, dst); } catch (e) { this.print(`mv: cannot move '${from}' to '${to}': No such file or directory`, "err"); return false; }
      this.fs.removeSync(src);
      if (this.cwd === src || this.cwd.startsWith(src + "/")) this.cwd = dst + this.cwd.slice(src.length);
      return true;
    }

    rm(args) {
      const parsed = this.flags(args, ["r", "R", "f"], "rm");
      if (!parsed) return false;
      if (!parsed.rest.length) { this.print("rm: missing operand", "err"); return false; }
      let ok = true;
      for (const name of parsed.rest) {
        const path = this.resolve(name);
        if (!this.fs.existsSync(path)) {
          if (!parsed.flags.has("f")) { this.print(`rm: cannot remove '${name}': No such file or directory`, "err"); ok = false; }
        } else if (this.fs.isDirSync(path) && !parsed.flags.has("r") && !parsed.flags.has("R")) {
          this.print(`rm: cannot remove '${name}': Is a directory`, "err"); ok = false;
        } else if (path === this.home || this.home.startsWith(path + "/") || path === "/") {
          this.print(`rm: refusing to remove '${name}': the practice terminal needs it`, "err"); ok = false;
        } else {
          this.fs.removeSync(path);
          if (this.cwd === path || this.cwd.startsWith(path + "/")) this.cwd = this.home;
        }
      }
      return ok;
    }

    writeOut(redirect, text) {
      const path = this.resolve(redirect.file);
      try {
        const before = redirect.op === ">>" && this.fs.isFileSync(path) ? this.fs.readFileSync(path, "utf8") : "";
        this.fs.writeFileSync(path, before + text);
        return true;
      } catch (e) {
        this.print(`bash: ${redirect.file}: No such file or directory`, "err");
        return false;
      }
    }

    echo(args, redirect) {
      const text = args.join(" ");
      if (redirect) return this.writeOut(redirect, text + "\n");
      this.print(text);
      return true;
    }

    open(args) {
      if (!args.length) { this.print("code: name the file to open, as in: code README.md", "err"); return false; }
      const path = this.resolve(args[0]);
      if (this.fs.isDirSync(path)) { this.print("code: that is a folder; name a file to open", "err"); return false; }
      if (!this.fs.existsSync(path)) {
        try { this.fs.writeFileSync(path, ""); } catch (e) { this.print(`code: ${args[0]}: No such file or directory`, "err"); return false; }
      }
      if (this.onOpen) this.onOpen(path);
      return true;
    }

    async python(args) {
      if (!args.length) {
        this.print("Python 3 (practice prompt). Type exit() to leave.", "note");
        this.mode = "python";
        return true;
      }
      const path = this.resolve(args[0]);
      if (!this.fs.isFileSync(path)) {
        this.print(`python: can't open file '${this.cwd}/${args[0]}': [Errno 2] No such file or directory`, "err");
        return false;
      }
      const result = this.runPython
        ? await this.runPython(this.fs.readFileSync(path, "utf8"), this)
        : { stdout: "", error: null };
      if (result.stdout) this.print(result.stdout.replace(/\n$/, ""));
      if (result.error) { this.print(this.realErrno(result.error.text), "err"); return false; }
      this.events.push({ type: "python", path });
      return true;
    }

    // Python in the browser numbers its file errors differently from a real machine.
    realErrno(text) { return text.replace("[Errno 44] No such file", "[Errno 2] No such file"); }

    // A line typed at the practice >>> prompt. Single expressions are evaluated, as they would
    // be in real Python; anything else gets a note, since the prompt keeps no state between lines.
    async pythonLine(line) {
      if (!this.runPython) { this.print("(In a real terminal, Python would run your line.)", "note"); return; }
      const code = `_r = eval(${JSON.stringify(line.trim())})\nif _r is not None: print(repr(_r))`;
      const result = await this.runPython(code, this);
      if (result.error) this.print("(This practice prompt only evaluates simple expressions such as 2 + 3. In a real terminal, Python would run your line. Type exit() to leave.)", "note");
      else if (result.stdout) this.print(result.stdout.replace(/\n$/, ""));
    }

    // ------------------------------------------------------------ git: helpers

    findRepo(from = this.cwd) {
      let dir = from;
      for (;;) {
        if (this.fs.isDirSync(dir + "/.git")) return dir;
        if (dir === "/") return null;
        dir = normalize(dir + "/..");
      }
    }
    g(dir, extra = {}) { return { fs: this.fs, dir, ...extra }; }
    gitPath(dir, name) { return dir + "/.git/" + name; }
    relative(dir, path) { return path === dir ? "" : path.slice(dir.length + 1); }

    async author(dir) {
      const name = await this.git.getConfig(this.g(dir, { path: "user.name" }));
      const email = await this.git.getConfig(this.g(dir, { path: "user.email" }));
      return { name: name || this.user.name, email: email || this.user.email };
    }
    async oid(dir, ref) {
      try { return await this.git.resolveRef(this.g(dir, { ref })); } catch (e) { return null; }
    }
    async isAncestor(dir, ancestor, descendant) {
      if (ancestor === descendant) return true;
      return this.git.isDescendent(this.g(dir, { oid: descendant, ancestor, depth: -1 }));
    }
    conflicts(dir) {
      const file = this.gitPath(dir, "SIM_CONFLICTS");
      return this.fs.isFileSync(file) ? this.fs.readFileSync(file, "utf8").split("\n").filter(Boolean) : [];
    }
    setConflicts(dir, paths) {
      const file = this.gitPath(dir, "SIM_CONFLICTS");
      if (paths.length) this.fs.writeFileSync(file, paths.join("\n")); else if (this.fs.existsSync(file)) this.fs.unlinkSync(file);
    }
    mergeHead(dir) {
      const file = this.gitPath(dir, "MERGE_HEAD");
      return this.fs.isFileSync(file) ? this.fs.readFileSync(file, "utf8").trim() : null;
    }

    // The files recorded in the last commit ("HEAD") or in the staging area ("STAGE"), as path -> text.
    async files(dir, which) {
      const result = new Map();
      if (which === "HEAD" && !(await this.oid(dir, "HEAD"))) return result;
      const tree = which === "HEAD" ? this.git.TREE({ ref: "HEAD" }) : this.git.STAGE();
      const found = [];
      await this.git.walk(this.g(dir, {
        trees: [tree],
        map: async (path, [entry]) => {
          if (entry && path !== "." && (await entry.type()) === "blob") found.push([path, await entry.oid()]);
          return true;
        },
      }));
      for (const [path, oid] of found) {
        const { blob } = await this.git.readBlob(this.g(dir, { oid }));
        result.set(path, new TextDecoder().decode(blob));
      }
      return result;
    }

    // Everything `git status` needs to know.
    async status(dir) {
      const branch = (await this.git.currentBranch(this.g(dir))) || null;
      const conflicts = this.conflicts(dir);
      const staged = [], unstaged = [], untracked = [], tracked = [];
      for (const [path, head, work, stage] of await this.git.statusMatrix(this.g(dir))) {
        if (head || stage) tracked.push(path);
        if (conflicts.includes(path)) continue;
        if (!head && stage) staged.push({ path, kind: "new file" });
        else if (head && !stage) staged.push({ path, kind: "deleted" });
        else if (head && stage >= 2) staged.push({ path, kind: "modified" });
        if (stage) {
          if (!work) unstaged.push({ path, kind: "deleted" });
          else if (!(stage === 2 && work === 2) && !(stage === 1 && work === 1)) unstaged.push({ path, kind: "modified" });
        } else if (work) untracked.push(path);
      }
      // Like git, show a wholly untracked folder as "folder/" rather than listing its files.
      const folders = new Set();
      const untrackedShown = [];
      for (const path of untracked) {
        const parts = path.split("/");
        let shown = path;
        for (let i = 1; i < parts.length; i++) {
          const prefix = parts.slice(0, i).join("/") + "/";
          if (!tracked.some((t) => t.startsWith(prefix))) { shown = prefix; break; }
        }
        if (!folders.has(shown)) { folders.add(shown); untrackedShown.push(shown); }
      }
      const result = {
        branch, staged, unstaged, untracked, untrackedShown, conflicts, tracked,
        merging: !!this.mergeHead(dir), hasCommits: !!(await this.oid(dir, "HEAD")), upstream: null,
      };
      if (branch) {
        const remote = await this.git.getConfig(this.g(dir, { path: `branch.${branch}.remote` }));
        const theirs = remote && (await this.oid(dir, `refs/remotes/${remote}/${branch}`));
        if (theirs && result.hasCommits) {
          const mine = new Set((await this.git.log(this.g(dir, { ref: "HEAD" }))).map((c) => c.oid));
          const remoteSide = new Set((await this.git.log(this.g(dir, { ref: theirs }))).map((c) => c.oid));
          result.upstream = {
            name: `${remote}/${branch}`,
            ahead: [...mine].filter((o) => !remoteSide.has(o)).length,
            behind: [...remoteSide].filter((o) => !mine.has(o)).length,
          };
        }
      }
      return result;
    }

    // ------------------------------------------------------------ git: commands

    async gitCommand(args) {
      const [sub, ...rest] = args;
      if (!sub) { this.print("usage: git <command>   (try: git status)"); return false; }
      if (sub === "--version") { this.print("git version 2.47 (practice terminal)"); return true; }
      if (sub === "help" || sub === "--help") { this.print("Git commands in this practice terminal:\n  git " + GIT_COMMANDS.join("  git ")); return true; }
      if (GIT_NOT_HERE.includes(sub)) {
        this.print(`git ${sub} is a real git command, but it isn't covered in this practice terminal.`, "note");
        return false;
      }
      if (!GIT_COMMANDS.includes(sub)) {
        this.print(`git: '${sub}' is not a git command. See 'git help'.`, "err");
        return false;
      }
      if (sub === "init") return this.gitInit(rest);
      if (sub === "clone") return this.gitClone(rest);
      const dir = this.findRepo();
      if (!dir) {
        if (sub === "config") return true;
        this.print("fatal: not a git repository (or any of the parent directories): .git", "err");
        return false;
      }
      const method = "git" + sub[0].toUpperCase() + sub.slice(1);
      return this[method](dir, rest);
    }

    async gitInit(args) {
      const target = args.length ? this.resolve(args[0]) : this.cwd;
      if (this.fs.isDirSync(target + "/.git")) {
        this.print(`Reinitialized existing Git repository in ${target}/.git/`);
        return true;
      }
      this.fs.mkdirSync(target, { recursive: true });
      await this.git.init(this.g(target, { defaultBranch: "main" }));
      this.print(`Initialized empty Git repository in ${target}/.git/`);
      return true;
    }

    async gitConfig(dir, args) {
      const rest = args.filter((a) => a !== "--global" && a !== "--local");
      if (rest.length === 1) {
        const value = await this.git.getConfig(this.g(dir, { path: rest[0] }));
        if (value !== undefined) this.print(String(value));
        return value !== undefined;
      }
      if (rest.length !== 2) { this.print('usage: git config user.name "Your Name"', "err"); return false; }
      await this.git.setConfig(this.g(dir, { path: rest[0], value: rest[1] }));
      return true;
    }

    async gitStatus(dir, args) {
      if (args.length) { this.print("git status: options aren't available in this practice terminal; use plain git status", "err"); return false; }
      const s = await this.status(dir);
      this.print(s.branch ? `On branch ${s.branch}` : "HEAD detached");
      if (s.upstream) {
        const { name, ahead, behind } = s.upstream;
        if (ahead && behind) this.print(`Your branch and '${name}' have diverged,\nand have ${ahead} and ${behind} different commits each, respectively.\n  (use "git pull" to merge the remote branch into yours)`);
        else if (ahead) this.print(`Your branch is ahead of '${name}' by ${plural(ahead, "commit")}.\n  (use "git push" to publish your local commits)`);
        else if (behind) this.print(`Your branch is behind '${name}' by ${plural(behind, "commit")}, and can be fast-forwarded.\n  (use "git pull" to update your local branch)`);
        else this.print(`Your branch is up to date with '${name}'.`);
      }
      if (!s.hasCommits) this.print("\nNo commits yet");
      if (s.merging) {
        this.print(s.conflicts.length
          ? '\nYou have unmerged paths.\n  (fix conflicts and run "git commit")\n  (use "git merge --abort" to abort the merge)'
          : '\nAll conflicts fixed but you are still merging.\n  (use "git commit" to conclude merge)');
      }
      const list = (title, hint, items, cls) => {
        if (!items.length) return;
        this.print(`\n${title}\n  (${hint})`);
        for (const item of items) this.print("\t" + (item.kind ? (item.kind + ":").padEnd(Math.max(12, item.kind.length + 4)) : "") + (item.path || item), cls);
      };
      list("Changes to be committed:", 'use "git restore --staged <file>..." to unstage', s.staged, "good");
      list("Unmerged paths:", 'use "git add <file>..." to mark resolution', s.conflicts.map((path) => ({ path, kind: "both modified" })), "bad");
      list("Changes not staged for commit:", 'use "git add <file>..." to update what will be committed', s.unstaged, "bad");
      list("Untracked files:", 'use "git add <file>..." to include in what will be committed', s.untrackedShown, "bad");
      if (!s.staged.length && !s.conflicts.length) {
        if (s.unstaged.length) this.print('\nno changes added to commit (use "git add" and/or "git commit -a")');
        else if (s.untracked.length) this.print('\nnothing added to commit but untracked files present (use "git add" to track)');
        else if (!s.merging) this.print(s.hasCommits ? "nothing to commit, working tree clean" : '\nnothing to commit (create/copy files and use "git add" to track)');
      }
      return true;
    }

    async gitAdd(dir, args) {
      const everything = args.some((a) => a === "-A" || a === "--all");
      const names = args.filter((a) => !a.startsWith("-"));
      if (args.some((a) => a.startsWith("-") && a !== "-A" && a !== "--all")) {
        this.print("git add: that option isn't available in this practice terminal", "err"); return false;
      }
      if (!names.length && !everything) {
        this.print("Nothing specified, nothing added.\nhint: Maybe you wanted to say 'git add .'?"); return false;
      }
      const matrix = await this.git.statusMatrix(this.g(dir));
      const remaining = new Set(this.conflicts(dir));
      const targets = everything ? [""] : names.map((n) => this.relative(dir, this.resolve(n)));
      for (let i = 0; i < targets.length; i++) {
        const target = targets[i];
        const rows = matrix.filter(([path]) => target === "" || path === target || path.startsWith(target + "/"));
        if (!rows.length) {
          if (target && this.fs.existsSync(dir + "/" + target)) {
            if (await this.git.isIgnored(this.g(dir, { filepath: target }))) {
              this.print(`The following paths are ignored by one of your .gitignore files:\n${target}\nhint: Use -f if you really want to add them.`, "err");
              return false;
            }
            continue;   // an empty folder: git has nothing to add
          }
          if (target === "") continue;
          this.print(`fatal: pathspec '${names[i]}' did not match any files`, "err");
          return false;
        }
        for (const [path, , work] of rows) {
          if (work) await this.git.add(this.g(dir, { filepath: path }));
          else await this.git.remove(this.g(dir, { filepath: path }));
          remaining.delete(path);
        }
      }
      this.setConflicts(dir, [...remaining]);
      return true;
    }

    async gitCommit(dir, args) {
      const messages = [];
      let all = false;
      for (let i = 0; i < args.length; i++) {
        const arg = args[i];
        if (arg === "-m" || arg === "-am" || arg === "--message") {
          if (arg === "-am") all = true;
          if (args[i + 1] === undefined) { this.print("error: switch `m' requires a value", "err"); return false; }
          messages.push(args[++i]);
        } else if (arg === "-a" || arg === "--all") all = true;
        else {
          this.print(arg.startsWith("-") ? `git commit: the option '${arg}' isn't available in this practice terminal` : 'git commit: put the message in quotes after -m, as in: git commit -m "Add report"', "err");
          return false;
        }
      }
      if (!messages.length) {
        this.print('Real git would now open a text editor for your message. This practice terminal has no editor,\nso always give the message with -m, as in: git commit -m "Add report"', "note");
        return false;
      }
      if (!messages.join("").trim()) { this.print("Aborting commit due to empty commit message.", "err"); return false; }
      if (this.conflicts(dir).length) {
        this.print("error: Committing is not possible because you have unmerged files.\nhint: Fix them up in the work tree, and then use 'git add <file>'\nhint: as appropriate to mark resolution and make a commit.\nfatal: Exiting because of an unresolved conflict.", "err");
        return false;
      }
      if (all) {
        for (const { path, kind } of (await this.status(dir)).unstaged) {
          if (kind === "deleted") await this.git.remove(this.g(dir, { filepath: path }));
          else await this.git.add(this.g(dir, { filepath: path }));
        }
      }
      const s = await this.status(dir);
      const theirs = this.mergeHead(dir);
      if (!s.staged.length && !theirs) {
        await this.gitStatus(dir, []);
        return false;
      }
      const options = { message: messages.join("\n\n"), author: await this.author(dir) };
      if (theirs) options.parent = [await this.oid(dir, "HEAD"), theirs];
      const oid = await this.git.commit(this.g(dir, options));
      if (theirs) this.fs.unlinkSync(this.gitPath(dir, "MERGE_HEAD"));
      this.print(`[${s.branch || "detached HEAD"}${s.hasCommits ? "" : " (root-commit)"} ${short(oid)}] ${messages[0]}`);
      if (s.staged.length) this.print(` ${plural(s.staged.length, "file")} changed`);
      return true;
    }

    async gitDiff(dir, args) {
      const staged = args.includes("--staged") || args.includes("--cached");
      const names = args.filter((a) => !a.startsWith("-"));
      if (args.some((a) => a.startsWith("-") && a !== "--staged" && a !== "--cached")) {
        this.print("git diff: that option isn't available in this practice terminal", "err"); return false;
      }
      const index = await this.files(dir, "STAGE");
      const before = staged ? await this.files(dir, "HEAD") : index;
      const after = new Map();
      if (staged) for (const [path, text] of index) after.set(path, text);
      else for (const path of index.keys()) if (this.fs.isFileSync(dir + "/" + path)) after.set(path, this.fs.readFileSync(dir + "/" + path, "utf8"));
      const wanted = names.map((n) => this.relative(dir, this.resolve(n)));
      const paths = [...new Set([...before.keys(), ...after.keys()])].sort()
        .filter((p) => !wanted.length || wanted.some((w) => p === w || p.startsWith(w + "/")));
      for (const path of paths) {
        const a = before.get(path), b = after.get(path);
        if (a === b) continue;
        this.print(`diff --git a/${path} b/${path}`, "bold");
        if (a === undefined) this.print("new file", "bold");
        if (b === undefined) this.print("deleted file", "bold");
        this.print(`--- ${a === undefined ? "/dev/null" : "a/" + path}\n+++ ${b === undefined ? "/dev/null" : "b/" + path}`, "bold");
        const ops = diffLines(a || "", b || "");
        const keep = ops.map(() => false);
        ops.forEach(([kind], i) => {
          if (kind !== " ") for (let k = Math.max(0, i - 3); k <= Math.min(ops.length - 1, i + 3); k++) keep[k] = true;
        });
        let oldLine = 1, newLine = 1, i = 0;
        while (i < ops.length) {
          if (!keep[i]) { oldLine++; newLine++; i++; continue; }
          let j = i, oldCount = 0, newCount = 0;
          while (j < ops.length && keep[j]) { if (ops[j][0] !== "+") oldCount++; if (ops[j][0] !== "-") newCount++; j++; }
          this.print(`@@ -${oldLine},${oldCount} +${newLine},${newCount} @@`, "info");
          for (let k = i; k < j; k++) this.print(ops[k][0] + ops[k][1], ops[k][0] === "+" ? "good" : ops[k][0] === "-" ? "bad" : null);
          oldLine += oldCount; newLine += newCount; i = j;
        }
      }
      return true;
    }

    async decorations(dir) {
      const byOid = new Map();
      const add = (oid, label) => { if (oid) byOid.set(oid, [...(byOid.get(oid) || []), label]); };
      const current = await this.git.currentBranch(this.g(dir));
      for (const branch of await this.git.listBranches(this.g(dir))) {
        add(await this.oid(dir, `refs/heads/${branch}`), branch === current ? `HEAD -> ${branch}` : branch);
      }
      for (const remote of await this.git.listRemotes(this.g(dir))) {
        for (const branch of await this.git.listBranches(this.g(dir, { remote: remote.remote }))) {
          if (branch !== "HEAD") add(await this.oid(dir, `refs/remotes/${remote.remote}/${branch}`), `${remote.remote}/${branch}`);
        }
      }
      for (const labels of byOid.values()) labels.sort((a, b) => b.startsWith("HEAD") - a.startsWith("HEAD"));
      return byOid;
    }

    async gitLog(dir, args) {
      let oneline = false, limit = Infinity, all = false;
      for (let i = 0; i < args.length; i++) {
        const arg = args[i];
        if (arg === "--oneline") oneline = true;
        else if (arg === "--all") all = true;
        else if (arg === "--graph" || arg === "--decorate") continue;
        else if (arg === "-n") limit = parseInt(args[++i], 10);
        else if (/^-\d+$/.test(arg)) limit = parseInt(arg.slice(1), 10);
        else { this.print(`git log: '${arg}' isn't available in this practice terminal (try git log or git log --oneline)`, "err"); return false; }
      }
      if (!(await this.oid(dir, "HEAD"))) {
        const branch = await this.git.currentBranch(this.g(dir));
        this.print(`fatal: your current branch '${branch}' does not have any commits yet`, "err");
        return false;
      }
      const commits = all ? (await this.graphData(dir)).commits.map((c) => ({ oid: c.oid, commit: c.raw }))
        : await this.git.log(this.g(dir, { ref: "HEAD" }));
      const labels = await this.decorations(dir);
      for (const { oid, commit } of commits.slice(0, limit)) {
        const names = labels.get(oid);
        const subject = commit.message.split("\n")[0];
        if (oneline) {
          this.out.push({ text: short(oid), cls: "info" });
          if (names) this.out.push({ text: ` (${names.join(", ")})`, cls: "good" });
          this.out.push({ text: ` ${subject}\n`, cls: null });
        } else {
          this.out.push({ text: `commit ${oid}`, cls: "info" });
          this.out.push({ text: names ? ` (${names.join(", ")})\n` : "\n", cls: "good" });
          if (commit.parent.length > 1) this.print(`Merge: ${commit.parent.map(short).join(" ")}`);
          this.print(`Author: ${commit.author.name} <${commit.author.email}>`);
          this.print(`Date:   ${new Date(commit.author.timestamp * 1000).toUTCString().replace("GMT", "+0000")}`);
          this.print("\n    " + commit.message.trim().split("\n").join("\n    ") + "\n");
        }
      }
      return true;
    }

    async gitRestore(dir, args) {
      const staged = args.includes("--staged");
      const names = args.filter((a) => !a.startsWith("-"));
      if (args.some((a) => a.startsWith("-") && a !== "--staged")) { this.print("git restore: that option isn't available in this practice terminal", "err"); return false; }
      if (!names.length) { this.print("fatal: you must specify path(s) to restore", "err"); return false; }
      const index = await this.files(dir, "STAGE");
      const head = staged ? await this.files(dir, "HEAD") : null;
      for (const name of names) {
        const target = this.relative(dir, this.resolve(name));
        const within = (p) => target === "" || p === target || p.startsWith(target + "/");
        const known = [...new Set([...index.keys(), ...(head ? head.keys() : [])])].filter(within);
        if (!known.length) { this.print(`error: pathspec '${name}' did not match any file(s) known to git`, "err"); return false; }
        for (const path of known) {
          if (staged) {
            await this.git.resetIndex(this.g(dir, { filepath: path }));
          } else if (index.has(path)) {
            const parent = normalize(dir + "/" + path + "/..");
            this.fs.mkdirSync(parent, { recursive: true });
            this.fs.writeFileSync(dir + "/" + path, index.get(path));
            await this.git.add(this.g(dir, { filepath: path }));   // refresh git's record of the file
          }
        }
      }
      return true;
    }

    async gitReset(dir, args) {
      const names = args.filter((a) => a !== "HEAD" && a !== "--");
      if (!names.length || names.some((a) => a.startsWith("-"))) {
        this.print("git reset: only unstaging a file is available here, as in: git reset report.txt\n(git restore --staged report.txt does the same thing)", "note");
        return false;
      }
      return this.gitRestore(dir, ["--staged", ...names]);
    }

    async gitBranch(dir, args) {
      const current = await this.git.currentBranch(this.g(dir));
      const branches = await this.git.listBranches(this.g(dir));
      if (!args.length || args[0] === "-a" || args[0] === "--all" || args[0] === "--list") {
        for (const b of branches) this.print((b === current ? "* " : "  ") + b, b === current ? "good" : null);
        if (args.length && args[0] !== "--list") {
          for (const remote of await this.git.listRemotes(this.g(dir))) {
            for (const b of await this.git.listBranches(this.g(dir, { remote: remote.remote }))) {
              if (b !== "HEAD") this.print(`  remotes/${remote.remote}/${b}`, "bad");
            }
          }
        }
        return true;
      }
      const [flag, name] = args[0].startsWith("-") ? args : [null, args[0]];
      if (!name) { this.print("fatal: branch name required", "err"); return false; }
      if (/[\s~^:?*\[\\]|\.\./.test(name) || name.startsWith("-")) { this.print(`fatal: '${name}' is not a valid branch name`, "err"); return false; }
      if (flag === "-d" || flag === "-D" || flag === "--delete") {
        if (!branches.includes(name)) { this.print(`error: branch '${name}' not found`, "err"); return false; }
        if (name === current) { this.print(`error: cannot delete branch '${name}': you are on it. Switch to another branch first, for example git switch main.`, "err"); return false; }
        const tip = await this.oid(dir, `refs/heads/${name}`);
        if (flag !== "-D" && !(await this.isAncestor(dir, tip, await this.oid(dir, "HEAD")))) {
          this.print(`error: the branch '${name}' is not fully merged\nhint: If you are sure you want to delete it, run 'git branch -D ${name}'`, "err");
          return false;
        }
        await this.git.deleteBranch(this.g(dir, { ref: name }));
        this.print(`Deleted branch ${name} (was ${short(tip)}).`);
        return true;
      }
      if (flag === "-m" || flag === "-M") {
        if (branches.includes(name)) { this.print(`fatal: a branch named '${name}' already exists`, "err"); return false; }
        await this.git.renameBranch(this.g(dir, { ref: name, oldref: current }));
        return true;
      }
      if (flag) { this.print(`git branch: the option '${flag}' isn't available in this practice terminal`, "err"); return false; }
      if (!(await this.oid(dir, "HEAD"))) { this.print(`fatal: not a valid object name: '${current}'\n(make a first commit before creating branches)`, "err"); return false; }
      if (branches.includes(name)) { this.print(`fatal: a branch named '${name}' already exists`, "err"); return false; }
      await this.git.branch(this.g(dir, { ref: name }));
      return true;
    }

    async switchTo(dir, name, create, command) {
      const current = await this.git.currentBranch(this.g(dir));
      const branches = await this.git.listBranches(this.g(dir));
      if (this.mergeHead(dir)) {
        this.print("error: you need to resolve your current index first\n(finish the merge with git commit, or cancel it with git merge --abort)", "err");
        return false;
      }
      if (create) {
        if (branches.includes(name)) { this.print(`fatal: a branch named '${name}' already exists`, "err"); return false; }
        if (!(await this.oid(dir, "HEAD"))) {
          // No commits yet: just point HEAD at the new, unborn branch.
          this.fs.writeFileSync(this.gitPath(dir, "HEAD"), `ref: refs/heads/${name}\n`);
        } else {
          await this.git.branch(this.g(dir, { ref: name, checkout: true }));
        }
        this.print(`Switched to a new branch '${name}'`);
        return true;
      }
      if (!branches.includes(name)) {
        this.print(command === "switch" ? `fatal: invalid reference: ${name}` : `error: pathspec '${name}' did not match any file(s) known to git`, "err");
        return false;
      }
      if (name === current) { this.print(`Already on '${name}'`); return true; }
      try {
        await this.git.checkout(this.g(dir, { ref: name }));
      } catch (err) {
        if (err.code !== "CheckoutConflictError") throw err;
        this.print("error: Your local changes to the following files would be overwritten by checkout:\n\t"
          + err.data.filepaths.join("\n\t") + "\nPlease commit your changes or stash them before you switch branches.\nAborting", "err");
        return false;
      }
      this.print(`Switched to branch '${name}'`);
      return true;
    }

    async gitSwitch(dir, args) {
      const create = args[0] === "-c" || args[0] === "--create";
      const name = create ? args[1] : args[0];
      if (!name || name.startsWith("-")) { this.print("usage: git switch <branch>   or   git switch -c <new-branch>", "err"); return false; }
      return this.switchTo(dir, name, create, "switch");
    }

    async gitCheckout(dir, args) {
      if (args[0] === "--") return this.gitRestore(dir, args.slice(1));
      const create = args[0] === "-b";
      const name = create ? args[1] : args[0];
      if (!name || name.startsWith("-")) { this.print("usage: git checkout <branch>   or   git checkout -b <new-branch>", "err"); return false; }
      const branches = await this.git.listBranches(this.g(dir));
      if (!create && !branches.includes(name) && this.fs.existsSync(this.resolve(name))) return this.gitRestore(dir, [name]);
      return this.switchTo(dir, name, create, "checkout");
    }

    // Shared by `git merge` and `git pull`. theirs is a full ref; label is how it is described.
    async mergeRef(dir, theirsRef, label, message) {
      const branch = await this.git.currentBranch(this.g(dir));
      const ours = await this.oid(dir, "HEAD");
      const theirs = await this.oid(dir, theirsRef);
      if (!theirs) { this.print(`merge: ${label} - not something we can merge`, "err"); return false; }
      if (this.mergeHead(dir)) {
        this.print("error: Merging is not possible because you have unmerged files.\nfatal: Exiting because of an unresolved conflict.", "err");
        return false;
      }
      if (ours && (await this.isAncestor(dir, theirs, ours))) { this.print("Already up to date."); return true; }
      const s = await this.status(dir);
      if (s.staged.length || s.unstaged.length) {
        this.print("error: Your local changes to the following files would be overwritten by merge:\n\t"
          + [...s.staged, ...s.unstaged].map((x) => x.path).join("\n\t")
          + "\nPlease commit your changes or stash them before you merge.\nAborting", "err");
        return false;
      }
      if (!ours || (await this.isAncestor(dir, ours, theirs))) {
        await this.git.writeRef(this.g(dir, { ref: `refs/heads/${branch}`, value: theirs, force: true }));
        await this.git.checkout(this.g(dir, { ref: branch, force: true }));
        this.print(`${ours ? `Updating ${short(ours)}..${short(theirs)}\n` : ""}Fast-forward`);
        return true;
      }
      try {
        await this.git.merge(this.g(dir, { ours: branch, theirs: theirsRef, abortOnConflict: false, author: await this.author(dir), message }));
      } catch (err) {
        if (err.code !== "MergeConflictError") throw err;
        const paths = err.data.filepaths;
        for (const path of paths) {
          // Real git labels your side of a conflict "HEAD".
          const file = dir + "/" + path;
          if (this.fs.isFileSync(file)) {
            const text = this.fs.readFileSync(file, "utf8").replace(/^<<<<<<< .*$/gm, "<<<<<<< HEAD").replace(/^>>>>>>> .*$/gm, `>>>>>>> ${label}`);
            this.fs.writeFileSync(file, text);
          }
          this.print(`Auto-merging ${path}\nCONFLICT (content): Merge conflict in ${path}`);
        }
        this.fs.writeFileSync(this.gitPath(dir, "MERGE_HEAD"), theirs + "\n");
        this.setConflicts(dir, paths);
        this.print("Automatic merge failed; fix conflicts and then commit the result.");
        return false;
      }
      await this.git.checkout(this.g(dir, { ref: branch, force: true }));
      this.print("Merge made by the 'ort' strategy.");
      return true;
    }

    async gitMerge(dir, args) {
      if (args[0] === "--abort") {
        if (!this.mergeHead(dir)) { this.print("fatal: There is no merge to abort (MERGE_HEAD missing).", "err"); return false; }
        const branch = await this.git.currentBranch(this.g(dir));
        this.fs.unlinkSync(this.gitPath(dir, "MERGE_HEAD"));
        this.setConflicts(dir, []);
        await this.git.checkout(this.g(dir, { ref: branch, force: true }));
        return true;
      }
      const names = args.filter((a) => a !== "--no-ff" && a !== "--no-edit");
      if (names.length !== 1 || names[0].startsWith("-")) { this.print("usage: git merge <branch>", "err"); return false; }
      const name = names[0];
      const current = await this.git.currentBranch(this.g(dir));
      const ref = name.includes("/") && (await this.oid(dir, `refs/remotes/${name}`)) ? `refs/remotes/${name}` : `refs/heads/${name}`;
      return this.mergeRef(dir, ref, name, `Merge branch '${name}'${current === "main" ? "" : ` into ${current}`}`);
    }

    // ------------------------------------------------------------ git: the pretend GitHub

    hubRepo(url) { return this.hub && this.hub.repos[cleanUrl(url)]; }

    // Copies every git object from one repository to another (both keep loose objects).
    copyObjects(fromFs, fromDir, toFs, toDir) {
      let copied = 0;
      const from = fromDir + "/.git/objects", to = toDir + "/.git/objects";
      for (const folder of fromFs.readdirSync(from)) {
        if (folder.length !== 2) continue;
        if (!toFs.existsSync(`${to}/${folder}`)) toFs.mkdirSync(`${to}/${folder}`);
        for (const name of fromFs.readdirSync(`${from}/${folder}`)) {
          if (!toFs.existsSync(`${to}/${folder}/${name}`)) {
            toFs.writeFileSync(`${to}/${folder}/${name}`, fromFs.readFileSync(`${from}/${folder}/${name}`));
            copied++;
          }
        }
      }
      return copied;
    }

    async remoteInfo(dir, command) {
      const url = await this.git.getConfig(this.g(dir, { path: "remote.origin.url" }));
      if (!url) {
        this.print(command === "push"
          ? "fatal: No configured push destination.\nEither specify the URL from the command-line or configure a remote repository using\n\n    git remote add <name> <url>"
          : "fatal: 'origin' does not appear to be a git repository\nfatal: Could not read from remote repository.", "err");
        return null;
      }
      const repo = this.hubRepo(url);
      if (!repo) { this.print(`remote: Repository not found.\nfatal: repository '${url}' not found`, "err"); return null; }
      return { url, repo };
    }

    async remoteBranches(repo) {
      const result = {};
      for (const branch of await this.git.listBranches({ fs: this.hub.fs, dir: repo.dir })) {
        result[branch] = await this.git.resolveRef({ fs: this.hub.fs, dir: repo.dir, ref: `refs/heads/${branch}` });
      }
      return result;
    }

    async fetchInto(dir, repo) {
      const copied = this.copyObjects(this.hub.fs, repo.dir, this.fs, dir);
      const branches = await this.remoteBranches(repo);
      const changed = [];
      for (const [branch, oid] of Object.entries(branches)) {
        const before = await this.oid(dir, `refs/remotes/origin/${branch}`);
        if (before !== oid) {
          await this.git.writeRef(this.g(dir, { ref: `refs/remotes/origin/${branch}`, value: oid, force: true }));
          changed.push({ branch, before, oid });
        }
      }
      return { copied, branches, changed };
    }

    async gitClone(args) {
      const names = args.filter((a) => !a.startsWith("-"));
      if (!names.length) { this.print("usage: git clone <url>", "err"); return false; }
      const url = names[0];
      const repo = this.hubRepo(url);
      const folder = names[1] || cleanUrl(url).split("/").pop();
      if (!repo) { this.print(`Cloning into '${folder}'...\nremote: Repository not found.\nfatal: repository '${url}' not found`, "err"); return false; }
      const dir = this.resolve(folder);
      if (this.fs.existsSync(dir) && this.fs.readdirSync(dir).length) {
        this.print(`fatal: destination path '${folder}' already exists and is not an empty directory.`, "err");
        return false;
      }
      this.fs.mkdirSync(dir, { recursive: true });
      await this.git.init(this.g(dir, { defaultBranch: "main" }));
      await this.git.addRemote(this.g(dir, { remote: "origin", url }));
      this.print(`Cloning into '${folder}'...`);
      const { copied, branches } = await this.fetchInto(dir, repo);
      const main = (await this.git.currentBranch({ fs: this.hub.fs, dir: repo.dir })) || "main";
      if (!branches[main]) { this.print("warning: You appear to have cloned an empty repository."); return true; }
      this.print(`remote: Enumerating objects: ${copied}, done.\nReceiving objects: 100% (${copied}/${copied}), done.`);
      await this.git.writeRef(this.g(dir, { ref: `refs/heads/${main}`, value: branches[main], force: true }));
      this.fs.writeFileSync(this.gitPath(dir, "HEAD"), `ref: refs/heads/${main}\n`);
      await this.git.checkout(this.g(dir, { ref: main, force: true }));
      await this.track(dir, main);
      return true;
    }

    async track(dir, branch) {
      await this.git.setConfig(this.g(dir, { path: `branch.${branch}.remote`, value: "origin" }));
      await this.git.setConfig(this.g(dir, { path: `branch.${branch}.merge`, value: `refs/heads/${branch}` }));
    }

    async gitRemote(dir, args) {
      const remotes = await this.git.listRemotes(this.g(dir));
      if (!args.length) { remotes.forEach((r) => this.print(r.remote)); return true; }
      if (args[0] === "-v") {
        for (const r of remotes) this.print(`${r.remote}\t${r.url} (fetch)\n${r.remote}\t${r.url} (push)`);
        return true;
      }
      if (args[0] === "add" && args.length === 3) {
        if (remotes.some((r) => r.remote === args[1])) { this.print(`error: remote ${args[1]} already exists.`, "err"); return false; }
        await this.git.addRemote(this.g(dir, { remote: args[1], url: args[2] }));
        return true;
      }
      if ((args[0] === "remove" || args[0] === "rm") && args.length === 2) {
        if (!remotes.some((r) => r.remote === args[1])) { this.print(`error: No such remote: '${args[1]}'`, "err"); return false; }
        await this.git.deleteRemote(this.g(dir, { remote: args[1] }));
        return true;
      }
      this.print("usage: git remote -v   or   git remote add origin <url>", "err");
      return false;
    }

    async gitFetch(dir, args) {
      const info = await this.remoteInfo(dir, "fetch");
      if (!info) return false;
      const { changed } = await this.fetchInto(dir, info.repo);
      if (changed.length) this.print(`From ${info.url}`);
      for (const c of changed) {
        this.print(c.before ? `   ${short(c.before)}..${short(c.oid)}  ${c.branch.padEnd(10)} -> origin/${c.branch}` : ` * [new branch]      ${c.branch.padEnd(10)} -> origin/${c.branch}`);
      }
      return true;
    }

    async gitPull(dir, args) {
      const names = args.filter((a) => !a.startsWith("-"));
      if (args.some((a) => a.startsWith("-") && a !== "--no-rebase")) { this.print("git pull: that option isn't available in this practice terminal", "err"); return false; }
      if (names.length && names[0] !== "origin") { this.print(`fatal: '${names[0]}' does not appear to be a git repository`, "err"); return false; }
      const info = await this.remoteInfo(dir, "pull");
      if (!info) return false;
      const branch = names[1] || (await this.git.currentBranch(this.g(dir)));
      await this.gitFetch(dir, []);
      if (!(await this.oid(dir, `refs/remotes/origin/${branch}`))) {
        this.print(`fatal: couldn't find remote ref ${branch}`, "err");
        return false;
      }
      return this.mergeRef(dir, `refs/remotes/origin/${branch}`, `origin/${branch}`, `Merge branch '${branch}' of ${info.url}`);
    }

    async gitPush(dir, args) {
      const setUpstream = args.includes("-u") || args.includes("--set-upstream");
      const names = args.filter((a) => !a.startsWith("-"));
      if (args.some((a) => a.startsWith("-") && a !== "-u" && a !== "--set-upstream")) {
        this.print(`git push: the option '${args.find((a) => a.startsWith("-"))}' isn't available in this practice terminal`, "err"); return false;
      }
      if (names.length && names[0] !== "origin") { this.print(`fatal: '${names[0]}' does not appear to be a git repository`, "err"); return false; }
      const info = await this.remoteInfo(dir, "push");
      if (!info) return false;
      const current = await this.git.currentBranch(this.g(dir));
      const branch = names[1] || current;
      const local = await this.oid(dir, `refs/heads/${branch}`);
      if (!local) { this.print(`error: src refspec ${branch} does not match any\nerror: failed to push some refs to '${info.url}'`, "err"); return false; }
      const tracked = await this.git.getConfig(this.g(dir, { path: `branch.${branch}.remote` }));
      if (!names[1] && !tracked && !setUpstream) {
        this.print(`fatal: The current branch ${branch} has no upstream branch.\nTo push the current branch and set the remote as upstream, use\n\n    git push --set-upstream origin ${branch}\n\n(git push -u origin ${branch} is the short form)`, "err");
        return false;
      }
      const hub = { fs: this.hub.fs, dir: info.repo.dir };
      const theirs = (await this.remoteBranches(info.repo))[branch] || null;
      if (theirs === local) {
        this.print("Everything up-to-date");
      } else {
        const known = theirs && (await this.git.readCommit(this.g(dir, { oid: theirs })).then(() => true, () => false));
        if (theirs && !(known && (await this.isAncestor(dir, theirs, local)))) {
          this.print(`To ${info.url}\n ! [rejected]        ${branch} -> ${branch} (fetch first)\nerror: failed to push some refs to '${info.url}'\n`
            + "hint: Updates were rejected because the remote contains work that you do not\nhint: have locally. This is usually caused by another repository pushing to\n"
            + "hint: the same ref. If you want to integrate the remote changes, use\nhint: 'git pull' before pushing again.", "err");
          return false;
        }
        this.copyObjects(this.fs, dir, this.hub.fs, info.repo.dir);
        await this.git.writeRef({ ...hub, ref: `refs/heads/${branch}`, value: local, force: true });
        await this.git.writeRef(this.g(dir, { ref: `refs/remotes/origin/${branch}`, value: local, force: true }));
        this.print(`To ${info.url}\n` + (theirs ? `   ${short(theirs)}..${short(local)}  ${branch} -> ${branch}` : ` * [new branch]      ${branch} -> ${branch}`));
      }
      if (setUpstream) {
        await this.track(dir, branch);
        this.print(`branch '${branch}' set up to track 'origin/${branch}'.`);
      }
      this.events.push({ type: "push", branch });
      return true;
    }

    // ------------------------------------------------------------ for the pictures

    // Every commit reachable from any branch, newest first, with the branch labels.
    async graphData(dir) {
      const refs = [];
      const current = await this.git.currentBranch(this.g(dir));
      for (const branch of await this.git.listBranches(this.g(dir))) {
        refs.push({ name: branch, kind: "local", oid: await this.oid(dir, `refs/heads/${branch}`), head: branch === current });
      }
      for (const remote of await this.git.listRemotes(this.g(dir))) {
        for (const branch of await this.git.listBranches(this.g(dir, { remote: remote.remote }))) {
          if (branch !== "HEAD") refs.push({ name: `${remote.remote}/${branch}`, kind: "remote", oid: await this.oid(dir, `refs/remotes/${remote.remote}/${branch}`) });
        }
      }
      const byOid = new Map();
      for (const ref of refs) {
        if (!ref.oid || byOid.has(ref.oid)) continue;
        for (const { oid, commit } of await this.git.log(this.g(dir, { ref: ref.oid }))) {
          if (!byOid.has(oid)) byOid.set(oid, { oid, parents: commit.parent, message: commit.message.split("\n")[0], author: commit.author.name, time: commit.committer.timestamp, raw: commit });
        }
      }
      // Newest first, but never a parent before its child.
      const children = new Map([...byOid.keys()].map((oid) => [oid, 0]));
      for (const c of byOid.values()) for (const p of c.parents) if (children.has(p)) children.set(p, children.get(p) + 1);
      const ready = [...byOid.values()].filter((c) => children.get(c.oid) === 0);
      const commits = [];
      while (ready.length) {
        ready.sort((a, b) => b.time - a.time || (a.oid < b.oid ? -1 : 1));
        const c = ready.shift();
        commits.push(c);
        for (const p of c.parents) {
          if (!children.has(p)) continue;
          children.set(p, children.get(p) - 1);
          if (children.get(p) === 0) ready.push(byOid.get(p));
        }
      }
      return { commits, refs: refs.filter((r) => r.oid), current };
    }

    // ------------------------------------------------------------ Tab completion

    async complete(line) {
      const words = line.split(" ");
      const partial = words[words.length - 1];
      let options;
      if (words.length === 1) {
        options = SHELL_COMMANDS.filter((c) => c.startsWith(partial)).map((c) => c + " ");
      } else if (words[0] === "git" && words.length === 2) {
        options = GIT_COMMANDS.filter((c) => c.startsWith(partial)).map((c) => c + " ");
      } else {
        options = [];
        const repo = this.findRepo();
        if (words[0] === "git" && repo && ["switch", "checkout", "merge", "branch"].includes(words[1])) {
          options = (await this.git.listBranches(this.g(repo))).filter((b) => b.startsWith(partial)).map((b) => b + " ");
        }
        if (!(words[0] === "git" && ["switch", "merge", "branch"].includes(words[1]))) {
          const slash = partial.lastIndexOf("/");
          const folder = slash >= 0 ? partial.slice(0, slash + 1) : "";
          const base = partial.slice(slash + 1);
          const path = this.resolve(folder || ".");
          if (this.fs.isDirSync(path)) {
            for (const name of this.fs.readdirSync(path)) {
              if (!name.startsWith(base) || (name.startsWith(".") && !base.startsWith(".")) || name === ".git") continue;
              options.push(folder + name + (this.fs.isDirSync(path + "/" + name) ? "/" : " "));
            }
          }
        }
      }
      if (!options.length) return { line, options: [] };
      let common = options[0];
      for (const option of options) while (!option.startsWith(common)) common = common.slice(0, -1);
      words[words.length - 1] = common.length > partial.length ? common : partial;
      return { line: words.join(" "), options: options.length > 1 ? options.map((o) => o.trim()) : [] };
    }

    // ------------------------------------------------------------ checks

    // Each check is [name, ...arguments]. Returns null if all pass, else a message.
    async check(checks, repoPath) {
      const dir = this.resolve(repoPath || ".");
      const at = (p) => this.resolve(p);
      const isRepo = () => this.fs.isDirSync(dir + "/.git");
      const text = (p) => (this.fs.isFileSync(at(p)) ? this.fs.readFileSync(at(p), "utf8") : null);
      const needRepo = async (fn) => (isRepo() ? fn() : `There is no git repository in \`${this.display(dir)}\` yet.`);
      const count = async (ref) => ((await this.oid(dir, ref)) ? (await this.git.log(this.g(dir, { ref }))).length : 0);
      const tests = {
        cwd: (p) => (this.cwd === at(p) ? null : `You should finish in the folder \`${this.display(at(p))}\`, but you are in \`${this.display(this.cwd)}\`.`),
        exists: (p) => (this.fs.existsSync(at(p)) ? null : `I couldn't find \`${p}\`.`),
        missing: (p) => (!this.fs.existsSync(at(p)) ? null : `\`${p}\` should no longer be there.`),
        is_dir: (p) => (this.fs.isDirSync(at(p)) ? null : `I couldn't find a folder called \`${p}\`.`),
        is_file: (p) => (this.fs.isFileSync(at(p)) ? null : `I couldn't find a file called \`${p}\`.`),
        file_is: (p, want) => (text(p) === null ? `I couldn't find a file called \`${p}\`.`
          : text(p).trim() === want.trim() ? null : `The contents of \`${p}\` aren't what the task asks for.`),
        file_contains: (p, want) => (text(p) === null ? `I couldn't find a file called \`${p}\`.`
          : text(p).includes(want) ? null : `\`${p}\` should contain \`${want}\`.`),
        file_lacks: (p, want) => (text(p) === null ? `I couldn't find a file called \`${p}\`.`
          : !text(p).includes(want) ? null : `\`${p}\` should no longer contain \`${want}\`.`),
        same_file: (a, b) => (text(a) !== null && text(a) === text(b) ? null : `\`${b}\` should be an exact copy of \`${a}\`.`),
        ran: (pattern, what) => (this.events.some((e) => e.type === "cmd" && e.ok && new RegExp(pattern).test(e.line)) ? null : `You haven't yet ${what}.`),
        ran_python: (p) => (this.events.some((e) => e.type === "python" && e.path === at(p)) ? null : `You haven't yet run \`${p}\` with Python.`),
        interrupted: (mode) => (this.events.some((e) => e.type === "interrupt" && e.mode === mode) ? null : "You haven't yet used Ctrl+C to get out."),
        left_python: () => (this.events.some((e) => e.type === "left-python") ? null : "You haven't yet left the Python prompt with `exit()`."),
        idle: () => (!this.mode ? null : "The terminal is still waiting for something. Press Ctrl+C to get back to the prompt."),
        is_repo: () => needRepo(() => null),
        not_repo: (p) => (!this.fs.isDirSync(at(p) + "/.git") ? null : `\`${p}\` should not be a git repository.`),
        commits: (n, ref = "HEAD") => needRepo(async () => {
          const have = await count(ref);
          return have === n ? null : `I expected ${plural(n, "commit")} on ${ref === "HEAD" ? "the current branch" : "`" + ref + "`"}, but found ${have}.`;
        }),
        min_commits: (n, ref = "HEAD") => needRepo(async () => {
          const have = await count(ref);
          return have >= n ? null : `I expected at least ${plural(n, "commit")} on ${ref === "HEAD" ? "the current branch" : "`" + ref + "`"}, but found ${have}.`;
        }),
        on_branch: (name) => needRepo(async () => {
          const current = await this.git.currentBranch(this.g(dir));
          return current === name ? null : `You should be on the branch \`${name}\`, but you are on \`${current}\`.`;
        }),
        branch_exists: (name) => needRepo(async () => ((await this.git.listBranches(this.g(dir))).includes(name) ? null : `There is no branch called \`${name}\`.`)),
        branch_missing: (name) => needRepo(async () => (!(await this.git.listBranches(this.g(dir))).includes(name) ? null : `The branch \`${name}\` should have been deleted.`)),
        clean: () => needRepo(async () => {
          const s = await this.status(dir);
          if (s.merging) return "A merge is still in progress. Finish it with a commit.";
          return s.staged.length || s.unstaged.length ? "There are changes that haven't been committed. Run `git status` to see them." : null;
        }),
        nothing_untracked: () => needRepo(async () => ((await this.status(dir)).untracked.length ? "There are still untracked files. Run `git status` to see them." : null)),
        staged: (p) => needRepo(async () => ((await this.status(dir)).staged.some((x) => x.path === p) ? null : `\`${p}\` should be staged (added, but not yet committed).`)),
        not_staged: (p) => needRepo(async () => (!(await this.status(dir)).staged.some((x) => x.path === p) ? null : `\`${p}\` should not be staged.`)),
        unmodified: (p) => needRepo(async () => {
          const s = await this.status(dir);
          return [...s.staged, ...s.unstaged].some((x) => x.path === p) ? `\`${p}\` should be back to how it was in the last commit.` : null;
        }),
        modified: (p) => needRepo(async () => ((await this.status(dir)).unstaged.some((x) => x.path === p) ? null : `\`${p}\` should have changes that are not staged.`)),
        untracked: (p) => needRepo(async () => ((await this.status(dir)).untracked.includes(p) ? null : `\`${p}\` should be untracked.`)),
        ignored: (p) => needRepo(async () => {
          if (!this.fs.existsSync(dir + "/" + p)) return `\`${p}\` should still exist in the folder.`;
          return (await this.git.isIgnored(this.g(dir, { filepath: p }))) ? null : `Git isn't ignoring \`${p}\` yet.`;
        }),
        committed: (p) => needRepo(async () => ((await this.files(dir, "HEAD")).has(p) ? null : `\`${p}\` hasn't been committed on the current branch.`)),
        not_committed: (p) => needRepo(async () => (!(await this.files(dir, "HEAD")).has(p) ? null : `\`${p}\` should not be in the repository's commits.`)),
        committed_contains: (p, want) => needRepo(async () => {
          const file = (await this.files(dir, "HEAD")).get(p);
          return file !== undefined && file.includes(want) ? null : `The committed version of \`${p}\` should contain \`${want}\`.`;
        }),
        committed_lacks: (p, want) => needRepo(async () => {
          const file = (await this.files(dir, "HEAD")).get(p);
          return file !== undefined && !file.includes(want) ? null : `The committed version of \`${p}\` should not contain \`${want}\`.`;
        }),
        message_matches: (pattern, what) => needRepo(async () => {
          const head = await this.oid(dir, "HEAD");
          if (!head) return "There are no commits yet.";
          const { commit } = await this.git.readCommit(this.g(dir, { oid: head }));
          return new RegExp(pattern, "i").test(commit.message) ? null : `The latest commit message should ${what}.`;
        }),
        // Rejects the throwaway messages the lesson warns against. Deliberately lenient: anything
        // that looks like a short sentence about the change passes.
        message_meaningful: () => needRepo(async () => {
          const head = await this.oid(dir, "HEAD");
          if (!head) return "There are no commits yet.";
          const { commit } = await this.git.readCommit(this.g(dir, { oid: head }));
          const text = commit.message.trim();
          const throwaway = /^(stuff|things|test|testing|update|updated|updates|change|changes|changed|commit|done|fix|fixed|wip|asdf|x+|a|hello|first|initial|new|edit|edits|file|files|msg|message|blah|foo|bar|ok|yes|idk|whatever)$/i;
          if (text.length < 6 || throwaway.test(text) || !/[a-z]/i.test(text)) {
            return `Your commit message is "${text}". Write one that tells a teammate what the commit does, such as "Add README". Press Reset and commit again.`;
          }
          return null;
        }),
        merged: (name) => needRepo(async () => {
          const tip = await this.oid(dir, `refs/heads/${name}`), head = await this.oid(dir, "HEAD");
          if (!tip) return `There is no branch called \`${name}\`.`;
          return head && (await this.isAncestor(dir, tip, head)) ? null : `The branch \`${name}\` hasn't been merged into the current branch.`;
        }),
        not_merged: (name) => needRepo(async () => {
          const tip = await this.oid(dir, `refs/heads/${name}`), head = await this.oid(dir, "HEAD");
          return tip && head && !(await this.isAncestor(dir, tip, head)) ? null : `The branch \`${name}\` should have its own commit that isn't on the current branch.`;
        }),
        merge_commit: () => needRepo(async () => {
          const head = await this.oid(dir, "HEAD");
          const parents = head ? (await this.git.readCommit(this.g(dir, { oid: head }))).commit.parent.length : 0;
          return parents > 1 ? null : "The latest commit should be a merge commit, with two parents.";
        }),
        no_markers: (p) => (text(p) !== null && !/^(<<<<<<<|=======|>>>>>>>)/m.test(text(p)) ? null : `\`${p}\` still contains conflict markers (\`<<<<<<<\`, \`=======\`, \`>>>>>>>\`). Remove them.`),
        has_remote: () => needRepo(async () => ((await this.git.getConfig(this.g(dir, { path: "remote.origin.url" }))) ? null : "This repository has no remote called `origin`.")),
        pushed: (branch) => needRepo(async () => {
          const url = await this.git.getConfig(this.g(dir, { path: "remote.origin.url" }));
          const repo = url && this.hubRepo(url);
          if (!repo) return "This repository isn't connected to the pretend GitHub repository.";
          const local = await this.oid(dir, `refs/heads/${branch}`);
          const remote = (await this.remoteBranches(repo))[branch];
          if (!local) return `There is no branch called \`${branch}\`.`;
          return local === remote ? null : `GitHub doesn't have your latest \`${branch}\` commits yet. Have you pushed?`;
        }),
        has_remote_commits: (branch) => needRepo(async () => {
          const url = await this.git.getConfig(this.g(dir, { path: "remote.origin.url" }));
          const repo = url && this.hubRepo(url);
          const remote = repo && (await this.remoteBranches(repo))[branch];
          const head = await this.oid(dir, "HEAD");
          const known = remote && (await this.git.readCommit(this.g(dir, { oid: remote })).then(() => true, () => false));
          return known && head && (await this.isAncestor(dir, remote, head)) ? null : "Your branch doesn't yet include the latest commits from GitHub. Have you pulled?";
        }),
      };
      for (const [name, ...args] of checks) {
        if (!tests[name]) throw new Error(`Unknown check: ${name}`);
        const custom = args.length && args[args.length - 1] && typeof args[args.length - 1] === "object" ? args.pop() : null;
        const message = await tests[name](...args);
        if (message) return custom ? custom.msg : message;
      }
      return null;
    }
  }

  // Performs a list of steps: a command string, or ["write" | "append", path, text],
  // ["remote", steps] (done by a colleague on the pretend GitHub), ["interrupt"] (Ctrl+C),
  // or ["fail", command] (a command that is expected to fail).
  async function runSteps(shell, steps, hubShell) {
    for (const step of steps || []) {
      if (typeof step === "string" || step[0] === "fail") {
        const line = typeof step === "string" ? step : step[1];
        const result = await shell.exec(line);
        if (!result.ok && typeof step === "string") {
          throw new Error(`Step failed: ${line}\n${result.segments.map((s) => s.text).join("")}`);
        }
      } else if (step[0] === "write" || step[0] === "append") {
        const path = shell.resolve(step[1].startsWith("/") || step[1].startsWith("~") ? step[1] : shell.home + "/" + step[1]);
        shell.fs.mkdirSync(normalize(path + "/.."), { recursive: true });
        const before = step[0] === "append" && shell.fs.isFileSync(path) ? shell.fs.readFileSync(path, "utf8") : "";
        shell.fs.writeFileSync(path, before + step[2]);
      } else if (step[0] === "remote") {
        await runSteps(hubShell, step[1], null);
      } else if (step[0] === "interrupt") {
        shell.interrupt();
      } else {
        throw new Error(`Unknown step: ${JSON.stringify(step)}`);
      }
    }
  }

  // Builds the starting state of a problem. deps: {git, MemFS, runPython, onOpen}
  async function buildWorkspace(scenario, deps) {
    const fs = new deps.MemFS();
    fs.mkdirSync(HOME, { recursive: true });
    let hub = null, hubShell = null;
    if (scenario.remote) {
      const hubFs = new deps.MemFS();
      const dir = "/github/" + cleanUrl(scenario.remote.url).split("/").pop();
      hubFs.mkdirSync(dir, { recursive: true });
      hub = { fs: hubFs, repos: { [cleanUrl(scenario.remote.url)]: { dir, url: scenario.remote.url } } };
      hubShell = new Shell({ fs: hubFs, git: deps.git, home: dir, user: { name: "Priya Shah", email: "priya@example.com" } });
      await hubShell.exec("git init");
      await runSteps(hubShell, scenario.remote.steps, null);
    }
    const shell = new Shell({ fs, git: deps.git, hub, runPython: deps.runPython, onOpen: deps.onOpen });
    for (const [path, text] of Object.entries(scenario.files || {})) {
      fs.mkdirSync(normalize(`${HOME}/${path}/..`), { recursive: true });
      fs.writeFileSync(`${HOME}/${path}`, text);
    }
    for (const folder of scenario.folders || []) fs.mkdirSync(`${HOME}/${folder}`, { recursive: true });
    await runSteps(shell, scenario.setup, hubShell);
    if (scenario.cwd) shell.cwd = shell.resolve(scenario.cwd);
    shell.previous = shell.cwd;
    shell.events = [];
    shell.history = [];
    return { shell, hubShell, fs, hub };
  }

  return { Shell, buildWorkspace, runSteps, tokenize, diffLines, HOME };
});
