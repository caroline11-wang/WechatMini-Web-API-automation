export async function screenshot(page: any, filePath: string) {
  await page.screenshot({ path: filePath });
}
