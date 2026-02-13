export async function input(page: any, selector: string, value: string) {
  await page.input(selector, value);
}
