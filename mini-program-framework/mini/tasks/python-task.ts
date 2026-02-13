import { spawn } from "node:child_process";

export async function runPythonTask(payload: unknown): Promise<unknown> {
  return new Promise((resolve, reject) => {
    const proc = spawn("python", ["-m", "api.tasks.cli"], {
      stdio: ["pipe", "pipe", "pipe"],
    });

    proc.stdin.write(JSON.stringify(payload));
    proc.stdin.end();

    let output = "";
    let err = "";
    proc.stdout.on("data", (d) => (output += d.toString()));
    proc.stderr.on("data", (d) => (err += d.toString()));

    proc.on("close", (code) => {
      if (code === 0) return resolve(JSON.parse(output || "{}"));
      reject(new Error(err || `Python task failed with code ${code}`));
    });
  });
}
