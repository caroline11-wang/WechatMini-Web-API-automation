import { LoginPage } from "../pageobjects/login.page";

export class LoginAndBrowseFlow {
  constructor(private loginPage: LoginPage) {}

  async execute(username: string, password: string) {
    await this.loginPage.login(username, password);
  }
}
