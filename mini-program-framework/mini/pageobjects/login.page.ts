import { tap } from "../actionlayer/tap";

export class LoginPage {
  constructor(private page: any) {}

  async login(username: string, password: string) {
    await this.page.setData({ username, password });
    await tap(this.page, "#submit");
  }
}
