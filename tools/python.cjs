// En Windows el instalador de Python usa python.exe. En Linux y macOS se usa python3.
const { spawnSync } = require("node:child_process");
const python = process.platform === "win32" ? "python" : "python3";
const result = spawnSync(python, process.argv.slice(2), { stdio: "inherit" });
if (result.error) throw result.error;
process.exitCode = result.status ?? 1;
