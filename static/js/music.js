const player = document.getElementById("music-player");
const toggle = document.getElementById("music-toggle");
const next = document.getElementById("music-next");
const title = document.getElementById("music-title");
const artist = document.getElementById("music-artist");
const progress = document.getElementById("music-progress");
const audio = new Audio();
let tracks = [];
let index = 0;
let userActivated = false;

async function loadTracks() {
  try {
    const response = await fetch("/api/music/tracks");
    tracks = response.ok ? await response.json() : [];
  } catch (_) {
    tracks = [];
  }
  if (!tracks.length) {
    player.hidden = true;
    return;
  }
  player.hidden = false;
  loadTrack(0, false);
}

function loadTrack(trackIndex, playImmediately = true) {
  if (!tracks.length) return;
  index = (trackIndex + tracks.length) % tracks.length;
  const track = tracks[index];
  title.textContent = track.title || "Untitled";
  artist.textContent = track.artist || "MEMORIA selection";
  audio.src = `/api/music/file/${track.id}`;
  audio.loop = tracks.length === 1;
  if (playImmediately) play();
}

async function play() {
  try {
    await audio.play();
    toggle.setAttribute("aria-pressed", "true");
    toggle.textContent = "Ⅱ";
  } catch (_) {
    toggle.setAttribute("aria-pressed", "false");
    toggle.textContent = "▶";
  }
}

function pause() {
  audio.pause();
  toggle.setAttribute("aria-pressed", "false");
  toggle.textContent = "▶";
}

toggle.onclick = () => audio.paused ? play() : pause();
next.onclick = () => loadTrack(index + 1, true);
audio.addEventListener("ended", () => loadTrack(index + 1, true));
audio.addEventListener("timeupdate", () => {
  const percent = audio.duration ? (audio.currentTime / audio.duration) * 100 : 0;
  progress.style.width = `${percent}%`;
});

for (const eventName of ["pointerdown", "keydown"])
  window.addEventListener(eventName, () => { if (!userActivated) { userActivated = true; } }, { once: true });

loadTracks();
