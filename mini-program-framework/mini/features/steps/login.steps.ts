import { Given, Then } from "@cucumber/cucumber";
import { getLogger } from "../../../core/logging/logger";
import { bddStep } from "../../../core/reporting/bdd-step";
import { settings } from "../../../core/config/settings";

const logger = getLogger("mini.features.steps.login");

Given("I am on the starting page", async function () {
  await bddStep("Given I am on the starting page", async () => {
    if (!this.page) {
      throw new Error("No active page found. Check DevTools connection and start page.");
    }
    const page = this.page as any;
    const route = page?.path ?? page?.route ?? page?.__route__;
    logger.info("Resolved current page route", { route });
  });
});

Then("I can see the page completes loading", async function () {
  await bddStep("Then I can see the page completes loading", async () => {
    if (!this.page) {
      throw new Error("No active page found to validate loading state.");
    }
    const page = this.page as any;
    const route = page?.path ?? page?.route ?? page?.__route__;
    if (!route) {
      throw new Error("Unable to determine current page route.");
    }
    if (!route.includes(settings.devtools.startPage)) {
      throw new Error(
        `Unexpected start page. Expected ${settings.devtools.startPage} but got ${route}.`
      );
    }
    logger.info("Start page is loaded", { route });
  });
});
