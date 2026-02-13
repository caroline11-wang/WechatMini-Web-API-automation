import { Before, After, setWorldConstructor } from "@cucumber/cucumber";
import { settings } from "../../core/config/settings";
import { getLogger } from "../../core/logging/logger";
import { reportError } from "../../core/reporting/error-report";
import { LoginPage } from "../pageobjects/login.page";

const logger = getLogger("mini.tests.hooks");

class MiniWorld {
  app: unknown;
  page: unknown;
  loginPage?: LoginPage;
  flow?: unknown;
  user: { username: string; password: string };

  constructor() {
    this.user = {
      username: settings.miniUsername,
      password: settings.miniPassword,
    };
  }
}

setWorldConstructor(MiniWorld);

Before(async function () {
  logger.info("Initializing mini program automation", {
    devtools: settings.devtools,
  });

  const automatorModule = await import("miniprogram-automator");
  const automator = (automatorModule as any).default ?? automatorModule;
  try {
    this.app = await (automator as any).connect({
      wsEndpoint: settings.devtools.wsEndpoint,
    });
    if (!this.app) {
      throw new Error(
        "Failed to connect to DevTools. Verify WECHAT_DEVTOOLS_HOST/PORT and that DevTools automation server is running."
      );
    }

    let page: unknown = undefined;
    if (this.app && typeof (this.app as any).getPages === "function") {
      const pages = await (this.app as any).getPages();
      if (pages && pages.length > 0) page = pages[0];
    }
    if (!page && this.app && typeof (this.app as any).getCurrentPage === "function") {
      page = await (this.app as any).getCurrentPage();
    }
    if (!page && this.app && typeof (this.app as any).reLaunch === "function") {
      page = await (this.app as any).reLaunch(`/${settings.devtools.startPage}`);
    }

    if (!page) {
      throw new Error(
        `Failed to acquire a page from DevTools. Check WECHAT_START_PAGE (${settings.devtools.startPage}) and that the app is running in DevTools.`
      );
    }

    this.page = page;
    this.loginPage = new LoginPage(this.page as never);
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    logger.error("DevTools initialization failed", { message, devtools: settings.devtools });
    reportError("DevTools initialization failed", {
      message,
      devtools: settings.devtools,
    });
    throw error;
  }
});

After(async function () {
  if (this.app && typeof (this.app as any).close === "function") {
    await (this.app as any).close();
  }
});
