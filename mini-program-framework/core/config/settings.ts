import { config as loadEnv } from "dotenv";

loadEnv();

export type DevtoolsConfig = {
  host: string;
  port: number;
  projectPath: string;
  appId: string;
  startPage: string;
  wsEndpoint: string;
};

export class Settings {
  readonly devtools: DevtoolsConfig = {
    host: process.env.WECHAT_DEVTOOLS_HOST ?? "127.0.0.1",
    port: Number(process.env.WECHAT_DEVTOOLS_PORT ?? "15436"),
    projectPath:
      process.env.WECHAT_PROJECT_PATH ??
      "/Users/cncarowa/Documents/github/lantern-retail-sales-ui",
    appId: process.env.WECHAT_APP_ID ?? "wx34f9502c66209c38",
    startPage: process.env.WECHAT_START_PAGE ?? "pages/TabList/SA/home/index",
    wsEndpoint:
      process.env.WECHAT_DEVTOOLS_WS_ENDPOINT ??
      `ws://${process.env.WECHAT_DEVTOOLS_HOST ?? "127.0.0.1"}:${
        process.env.WECHAT_DEVTOOLS_PORT ?? "15436"
      }`,
  };

  readonly miniUsername: string = process.env.MINI_USERNAME ?? "demo";
  readonly miniPassword: string = process.env.MINI_PASSWORD ?? "demo";
}

export const settings = new Settings();
