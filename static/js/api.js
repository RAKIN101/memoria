export async function getMemories(params = {}) {
  const query = new URLSearchParams(params).toString();
  const response = await fetch(`/api/memories${query ? `?${query}` : ""}`);
  if (!response.ok) throw new Error("Could not load memories");
  return response.json();
}
