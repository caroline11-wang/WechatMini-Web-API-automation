export async function swipe(
  page: any,
  x1: number,
  y1: number,
  x2: number,
  y2: number,
  duration = 300
) {
  await page.swipe(x1, y1, x2, y2, duration);
}
