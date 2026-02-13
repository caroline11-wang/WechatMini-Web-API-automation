export async function waitFor(page: any, selector: string) {
  await page.waitFor(selector);
}
