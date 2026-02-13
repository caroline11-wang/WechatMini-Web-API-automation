import { getLogger } from "../logging/logger";

const logger = getLogger("core.reporting.error-report");

export function reportError(message: string, meta?: Record<string, unknown>) {
  logger.error(message, meta);
}
