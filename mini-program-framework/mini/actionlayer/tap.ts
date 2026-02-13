export async function tap(page: any, selector: string) {
  await page.tap(selector);
}
