type LogLevel = "debug" | "info" | "warn" | "error";

type Logger = {
  debug: (message: string, meta?: Record<string, unknown>) => void;
  info: (message: string, meta?: Record<string, unknown>) => void;
  warn: (message: string, meta?: Record<string, unknown>) => void;
  error: (message: string, meta?: Record<string, unknown>) => void;
};

function write(level: LogLevel, name: string, message: string, meta?: Record<string, unknown>) {
  const prefix = `[${level.toUpperCase()}] ${name}`;
  if (meta && Object.keys(meta).length > 0) {
    console.log(prefix, message, meta);
    return;
  }
  console.log(prefix, message);
}

export function getLogger(name: string): Logger {
  return {
    debug: (message, meta) => write("debug", name, message, meta),
    info: (message, meta) => write("info", name, message, meta),
    warn: (message, meta) => write("warn", name, message, meta),
    error: (message, meta) => write("error", name, message, meta),
  };
}
