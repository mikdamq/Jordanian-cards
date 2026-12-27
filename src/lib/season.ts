/**
 * The New Year's festive look: on from 20 December to 7 January every year, then it
 * switches itself off, so no release is needed to remove it. `?festive=1` or
 * `?festive=0` in the address forces it either way, for previews.
 */
export function isFestive(now: Date = new Date(), search: string = globalThis.location?.search ?? ''): boolean {
  const forced = new URLSearchParams(search).get('festive');
  if (forced === '1') return true;
  if (forced === '0') return false;
  const month = now.getMonth();
  const day = now.getDate();
  return (month === 11 && day >= 20) || (month === 0 && day <= 7);
}

/** The year being welcomed: next year in December, this year in early January. */
export function festiveYear(now: Date = new Date()): number {
  return now.getMonth() === 11 ? now.getFullYear() + 1 : now.getFullYear();
}

/** Arabic-Indic digits, as in "٢٠٢٧". */
export const arabicDigits = (n: number): string => String(n).replace(/\d/g, (d) => '٠١٢٣٤٥٦٧٨٩'[Number(d)]);
