// A small in-memory file system for the practice terminal. It offers the handful of calls
// that the git engine (isomorphic-git) needs, plus synchronous versions for the shell.
// Works both in the browser and in Node (for tools/selftest_workspace.js).
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.MemFS = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  const MESSAGES = {
    ENOENT: "no such file or directory", EEXIST: "file already exists", ENOTDIR: "not a directory",
    EISDIR: "illegal operation on a directory", ENOTEMPTY: "directory not empty",
  };
  function fail(code, path) {
    const err = new Error(`${code}: ${MESSAGES[code]}, '${path}'`);
    err.code = code;
    return err;
  }
  const encoder = new TextEncoder();
  const decoder = new TextDecoder();

  function split(path) {
    const parts = [];
    for (const part of String(path).split("/")) {
      if (part === "" || part === ".") continue;
      if (part === "..") parts.pop(); else parts.push(part);
    }
    return parts;
  }

  class MemFS {
    constructor() {
      this.clock = Date.now();
      this.nextIno = 1;
      this.root = this._node("dir");
      const names = ["readFile", "writeFile", "unlink", "readdir", "mkdir", "rmdir", "stat", "lstat", "chmod"];
      this.promises = {};
      for (const name of names) {
        this.promises[name] = async (...args) => this[name + "Sync"](...args);
      }
      this.promises.readlink = async (path) => { throw fail("ENOENT", path); };
      this.promises.symlink = async () => { throw new Error("symbolic links are not supported"); };
    }

    // Every change gets a later timestamp than the one before, so git never mistakes an
    // edited file for an unchanged one.
    _tick() { this.clock = Math.max(Date.now(), this.clock + 1000); return this.clock; }
    _node(type) {
      const node = { type, ino: this.nextIno++, mtimeMs: this._tick(), mode: type === "dir" ? 0o40000 : 0o100644 };
      if (type === "dir") node.children = new Map(); else node.data = new Uint8Array(0);
      return node;
    }
    _find(path) {
      let node = this.root;
      for (const part of split(path)) {
        if (node.type !== "dir") throw fail("ENOTDIR", path);
        node = node.children.get(part);
        if (!node) throw fail("ENOENT", path);
      }
      return node;
    }
    _parent(path) {
      const parts = split(path);
      if (!parts.length) throw fail("EEXIST", path);
      const name = parts.pop();
      const dir = this._find("/" + parts.join("/"));
      if (dir.type !== "dir") throw fail("ENOTDIR", path);
      return { dir, name };
    }

    existsSync(path) { try { this._find(path); return true; } catch (e) { return false; } }
    isDirSync(path) { try { return this._find(path).type === "dir"; } catch (e) { return false; } }
    isFileSync(path) { try { return this._find(path).type === "file"; } catch (e) { return false; } }

    readFileSync(path, options) {
      const node = this._find(path);
      if (node.type === "dir") throw fail("EISDIR", path);
      const encoding = typeof options === "string" ? options : options && options.encoding;
      return encoding ? decoder.decode(node.data) : node.data.slice();
    }
    writeFileSync(path, data, options) {
      const { dir, name } = this._parent(path);
      let node = dir.children.get(name);
      if (node && node.type === "dir") throw fail("EISDIR", path);
      if (!node) {
        node = this._node("file");
        dir.children.set(name, node);
        dir.mtimeMs = this._tick();
      }
      node.data = typeof data === "string" ? encoder.encode(data) : new Uint8Array(data);
      node.mtimeMs = this._tick();
      if (options && typeof options === "object" && options.mode) node.mode = options.mode;
    }
    unlinkSync(path) {
      const { dir, name } = this._parent(path);
      const node = dir.children.get(name);
      if (!node) throw fail("ENOENT", path);
      if (node.type === "dir") throw fail("EISDIR", path);
      dir.children.delete(name);
      dir.mtimeMs = this._tick();
    }
    readdirSync(path) {
      const node = this._find(path);
      if (node.type !== "dir") throw fail("ENOTDIR", path);
      return [...node.children.keys()].sort();
    }
    mkdirSync(path, options) {
      const recursive = options && typeof options === "object" && options.recursive;
      if (recursive) {
        let node = this.root;
        for (const part of split(path)) {
          if (!node.children.has(part)) node.children.set(part, this._node("dir"));
          node = node.children.get(part);
          if (node.type !== "dir") throw fail("ENOTDIR", path);
        }
        return;
      }
      const { dir, name } = this._parent(path);
      if (dir.children.has(name)) throw fail("EEXIST", path);
      dir.children.set(name, this._node("dir"));
      dir.mtimeMs = this._tick();
    }
    rmdirSync(path, options) {
      const { dir, name } = this._parent(path);
      const node = dir.children.get(name);
      if (!node) throw fail("ENOENT", path);
      if (node.type !== "dir") throw fail("ENOTDIR", path);
      if (node.children.size && !(options && options.recursive)) throw fail("ENOTEMPTY", path);
      dir.children.delete(name);
      dir.mtimeMs = this._tick();
    }
    statSync(path) {
      const node = this._find(path);
      return {
        type: node.type, mode: node.mode, size: node.type === "file" ? node.data.length : 0,
        ino: node.ino, mtimeMs: node.mtimeMs, ctimeMs: node.mtimeMs, uid: 1, gid: 1, dev: 1,
        isFile: () => node.type === "file", isDirectory: () => node.type === "dir", isSymbolicLink: () => false,
      };
    }
    lstatSync(path) { return this.statSync(path); }
    chmodSync(path, mode) { this._find(path).mode = mode; }
    touchSync(path) { this._find(path).mtimeMs = this._tick(); }

    // Recursively delete a file or folder.
    removeSync(path) {
      const { dir, name } = this._parent(path);
      if (!dir.children.has(name)) throw fail("ENOENT", path);
      dir.children.delete(name);
      dir.mtimeMs = this._tick();
    }
    // Recursively copy a file or folder to a new path.
    copySync(from, to) {
      const node = this._find(from);
      if (node.type === "file") { this.writeFileSync(to, node.data); return; }
      if (!this.existsSync(to)) this.mkdirSync(to);
      for (const name of [...node.children.keys()]) this.copySync(`${from}/${name}`, `${to}/${name}`);
    }
  }

  MemFS.normalize = (path) => "/" + split(path).join("/");
  return MemFS;
});
