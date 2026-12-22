// Runs student code in Pyodide (Python compiled to WebAssembly), off the main thread so that
// an endless loop can't freeze the page: the page simply terminates this worker.
const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/";
importScripts(PYODIDE_URL + "pyodide.js");

const ready = (async () => {
  const pyodide = await loadPyodide({ indexURL: PYODIDE_URL });
  const source = await (await fetch("../py/harness.py")).text();
  pyodide.FS.writeFile("harness.py", source);
  pyodide.runPython("import harness");
  postMessage({ type: "ready" });
  return pyodide;
})();
ready.catch((err) => postMessage({ type: "fatal", message: String(err) }));

onmessage = async (event) => {
  const req = event.data;
  try {
    const pyodide = await ready;
    try {
      // Downloads libraries such as scipy the first time some code imports them.
      await pyodide.loadPackagesFromImports((req.setup || "") + "\n" + req.code, {
        messageCallback: () => postMessage({ type: "status", id: req.id, message: "Downloading a library…" }),
      });
    } catch (err) { /* a bad import is reported by Python itself below */ }
    postMessage({ type: "started", id: req.id });
    pyodide.globals.set("_request", JSON.stringify(req));
    const result = JSON.parse(pyodide.runPython("harness.handle(_request)"));
    postMessage({ type: "result", id: req.id, result });
  } catch (err) {
    postMessage({ type: "result", id: req.id, result: {
      stdout: "", passed: false, feedback: null,
      error: { type: "InternalError", text: String(err), hint: "Something went wrong inside the app. Try again." },
    } });
  }
};
