export function seededRandom(seed) {
  let value = Math.sin(seed * 12.9898 + 78.233) * 43758.5453;
  return value - Math.floor(value);
}

export function createLayout(count) {
  const columns = 6;
  return Array.from({ length: count }, (_, index) => {
    const seed = index * 17 + 31;
    const col = index % columns;
    const row = Math.floor(index / columns);
    return {
      x: (col - 2.5) * 330 + (seededRandom(seed) - .5) * 180,
      y: (row - 1.5) * 280 + (seededRandom(seed + 1) - .5) * 160,
      z: -seededRandom(seed + 2) * 420,
      scale: .75 + seededRandom(seed + 3) * .55
    };
  });
}
