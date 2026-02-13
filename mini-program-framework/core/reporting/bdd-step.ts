import { getLogger } from "../logging/logger";

const logger = getLogger("core.reporting.bdd-step");

export async function bddStep<T>(name: string, fn: () => Promise<T>): Promise<T> {
  logger.info("BDD step", { name });
  return fn();
}
