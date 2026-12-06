const form = document.getElementById("memory-form");
const preview = document.getElementById("upload-preview");
const placeholder = document.getElementById("upload-placeholder");
document.getElementById("image-input").onchange = event => { const file = event.target.files[0]; if (!file) return; preview.src = URL.createObjectURL(file); preview.hidden = false; placeholder.hidden = true; };
form.onsubmit = async event => {
  event.preventEvent?.(); event.preventDefault();
  const status = document.getElementById("form-status"); status.textContent = "Saving…";
  const response = await fetch("/api/memories", { method:"POST", headers:{"X-CSRF-Token":window.MEMORIA_CSRF}, body:new FormData(form) });
  const data = await response.json();
  if (!response.ok) { status.textContent = data.error || "Could not save memory"; return; }
  status.textContent = "Memory saved."; window.location.reload();
};

document.querySelectorAll(".delete-memory").forEach(button => button.onclick = async () => {
  if (!confirm("Delete this memory permanently?")) return;
  const id = button.dataset.id;
  const response = await fetch(`/api/memories/${id}`, { method:"DELETE", headers:{"X-CSRF-Token":window.MEMORIA_CSRF} });
  if (response.ok) window.location.reload();
});

const trackForm = document.getElementById("track-form");
if (trackForm) {
  trackForm.onsubmit = async event => {
    event.preventDefault();
    const status = document.getElementById("track-status");
    status.textContent = "Uploading…";
    const response = await fetch("/api/music/tracks", {
      method: "POST",
      headers: { "X-CSRF-Token": window.MEMORIA_CSRF },
      body: new FormData(trackForm)
    });
    const data = await response.json();
    if (!response.ok) {
      status.textContent = data.error || "Could not upload track";
      return;
    }
    status.textContent = "Track uploaded.";
    window.location.reload();
  };
}

document.querySelectorAll(".delete-track").forEach(button => button.onclick = async () => {
  if (!confirm("Delete this track permanently?")) return;
  const response = await fetch(`/api/music/${button.dataset.id}`, {
    method: "DELETE",
    headers: { "X-CSRF-Token": window.MEMORIA_CSRF }
  });
  if (response.ok) window.location.reload();
});

document.getElementById("memory-search").oninput = event => {
  const term = event.target.value.toLowerCase();
  document.querySelectorAll(".memory-row").forEach(row => row.hidden = !row.dataset.title.toLowerCase().includes(term));
};
