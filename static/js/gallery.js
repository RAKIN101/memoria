import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.171.0/build/three.module.js";
import { getMemories } from "./api.js";
import { createLayout, seededRandom } from "./layout.js";

const canvas = document.getElementById("gallery-canvas");
const loading = document.getElementById("loading");
const label = document.getElementById("memory-label");
const overlay = document.getElementById("detail-overlay");
let renderer, scene, camera, raycaster, pointer;
let memories = [];
let meshes = [];
let target = { x: 0, y: 0, z: 800 };
let cameraVelocity = { x: 0, y: 0 };
let dragging = false;
let moved = false;
let last = { x: 0, y: 0, time: 0 };
let hovered = null;
let detailOpen = false;
let pinchDistance = 0;
let activeParams = {};
let previousFrameTime = performance.now();

function placeholderTexture(index) {
  const c = document.createElement("canvas"); c.width = 800; c.height = 600;
  const ctx = c.getContext("2d");
  ctx.fillStyle = index % 2 ? "#3a3a35" : "#252934"; ctx.fillRect(0, 0, 800, 600);
  ctx.fillStyle = "rgba(198,164,119,.45)";
  ctx.beginPath(); ctx.arc(300 + (index % 4) * 70, 270, 130, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = "#9a9a91"; ctx.fillRect(120, 450, 560, 2);
  return new THREE.CanvasTexture(c);
}

function init() {
  if (!window.WebGLRenderingContext) return fallback();
  scene = new THREE.Scene(); scene.fog = new THREE.Fog(0x090B10, 900, 2100);
  camera = new THREE.PerspectiveCamera(42, innerWidth / innerHeight, 1, 3000);
  camera.position.set(0, 0, 800);
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 1.8)); renderer.setSize(innerWidth, innerHeight);
  renderer.setClearColor(0x090B10);
  raycaster = new THREE.Raycaster(); pointer = new THREE.Vector2(2, 2);
  window.addEventListener("resize", resize);
  bindControls();
  loadGallery();
}

async function loadGallery(params = {}) {
  activeParams = params;
  try { memories = await getMemories(params); } catch (error) { memories = []; }
  if (!memories.length) {
    memories = [{ id: 0, title: "Your life, in fragments", memory_date: "", location: "", category: "Welcome", description: "Upload your first memory from the admin archive.", thumbnail_path: "", image_path: "", tags: [] }];
  }
  rebuildMemories();
  document.getElementById("memory-count").textContent = `${memories.length} ${memories.length === 1 ? "memory" : "memories"}`;
  renderArchive();
}

function rebuildMemories() {
  meshes.forEach(mesh => { scene.remove(mesh); mesh.geometry.dispose(); mesh.material.map?.dispose(); mesh.material.dispose(); });
  meshes = [];
  const slots = createLayout(Math.max(memories.length * 3, 18));
  for (let i = 0; i < slots.length; i++) {
    const memory = memories[i % memories.length];
    const slot = slots[i];
    const geometry = new THREE.PlaneGeometry(260 * slot.scale, 190 * slot.scale);
    const material = new THREE.MeshBasicMaterial({ map: placeholderTexture(i), side: THREE.DoubleSide, transparent: true });
    const mesh = new THREE.Mesh(geometry, material);
    mesh.position.set(slot.x, slot.y, slot.z);
    mesh.userData = { memory, anchorX: slot.x, anchorY: slot.y, anchorZ: slot.z, index: i, scale: slot.scale };
    mesh.renderOrder = 1;
    scene.add(mesh); meshes.push(mesh);
    if (memory.thumbnail_path) loadTexture(mesh, memory.thumbnail_path);
  }
  setTimeout(() => loading.classList.add("done"), 500);
}

function loadTexture(mesh, path) {
  const url = `/media/${path}`;
  new THREE.TextureLoader().load(url, texture => {
    texture.colorSpace = THREE.SRGBColorSpace;
    const image = texture.image;
    if (image?.width && image?.height) {
      const ratio = image.width / image.height;
      const height = 190 * mesh.userData.scale;
      mesh.geometry.dispose();
      mesh.geometry = new THREE.PlaneGeometry(height * ratio, height);
    }
    mesh.material.map?.dispose(); mesh.material.map = texture; mesh.material.needsUpdate = true;
  });
}

function fallback() {
  canvas.hidden = true;
  const fallback = document.getElementById("gallery-fallback"); fallback.hidden = false;
  fallback.style.cssText = "position:fixed;inset:0;padding:100px 8vw;background:#090B10;display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:24px;overflow:auto";
  getMemories().then(items => { items.forEach(item => { const card = document.createElement("article"); card.innerHTML = `<strong>${escapeHtml(item.title)}</strong>`; fallback.append(card); }); }).finally(() => loading.classList.add("done"));
}

function escapeHtml(value) { const div = document.createElement("div"); div.textContent = value || ""; return div.innerHTML; }

function bindControls() {
  const isTouch = matchMedia("(pointer: coarse)").matches;
  const dragSensitivity = isTouch ? 0.78 : 1.15;
  const activePointers = new Map();

  canvas.addEventListener("pointerdown", event => {
    activePointers.set(event.pointerId, { x: event.clientX, y: event.clientY });
    dragging = true;
    moved = false;
    canvas.setPointerCapture(event.pointerId);
    last = { x: event.clientX, y: event.clientY, time: performance.now() };
    pinchDistance = activePointers.size === 2 ? pointerDistance() : 0;
    document.body.classList.add("dragging");
  });

  canvas.addEventListener("pointermove", event => {
    pointer.x = (event.clientX / innerWidth) * 2 - 1;
    pointer.y = -(event.clientY / innerHeight) * 2 + 1;
    if (!dragging) return;

    if (activePointers.has(event.pointerId)) activePointers.set(event.pointerId, { x: event.clientX, y: event.clientY });

    if (activePointers.size === 2) {
      const distance = pointerDistance();
      if (pinchDistance) target.z -= (distance - pinchDistance) * (isTouch ? 1.1 : 0.8);
      pinchDistance = distance;
      moved = true;
      return;
    }

    const dx = event.clientX - last.x;
    const dy = event.clientY - last.y;
    if (Math.abs(dx) + Math.abs(dy) > (isTouch ? 2 : 3)) moved = true;
    const now = performance.now();
    const dt = Math.max(8, now - last.time);
    const stepX = dx * dragSensitivity;
    const stepY = dy * dragSensitivity;
    target.x -= stepX;
    target.y += stepY;
    cameraVelocity.x = THREE.MathUtils.lerp(cameraVelocity.x, -stepX / dt * 16.67, 0.55);
    cameraVelocity.y = THREE.MathUtils.lerp(cameraVelocity.y, stepY / dt * 16.67, 0.55);
    last = { x: event.clientX, y: event.clientY, time: now };
  });

  function finishPointer(event) {
    activePointers.delete(event.pointerId);
    if (activePointers.size === 0) {
      dragging = false;
      pinchDistance = 0;
      document.body.classList.remove("dragging");
      if (!moved) selectAtPointer(event);
    } else {
      const remaining = [...activePointers.values()][0];
      last = { x: remaining.x, y: remaining.y, time: performance.now() };
    }
  }

  function pointerDistance() {
    const points = [...activePointers.values()];
    if (points.length < 2) return 0;
    return Math.hypot(points[0].x - points[1].x, points[0].y - points[1].y);
  }

  canvas.addEventListener("pointerup", finishPointer);
  canvas.addEventListener("pointercancel", finishPointer);
  canvas.addEventListener("lostpointercapture", event => activePointers.delete(event.pointerId));
  canvas.addEventListener("wheel", event => {
    event.preventDefault();
    target.z = Math.max(430, Math.min(1100, target.z + event.deltaY * (isTouch ? 0.35 : 0.55)));
  }, { passive: false });
  document.getElementById("zoom-in").onclick = () => target.z = Math.max(430, target.z - 110);
  document.getElementById("zoom-out").onclick = () => target.z = Math.min(1100, target.z + 110);
  document.getElementById("reset-view").onclick = () => { target.x = 0; target.y = 0; target.z = 800; };
  document.getElementById("fullscreen").onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
}

function selectAtPointer(event) {
  if (!hovered || detailOpen) return;
  openDetail(hovered.userData.memory);
}

function openDetail(memory) {
  if (!memory.id) return;
  detailOpen = true;
  document.getElementById("detail-title").textContent = memory.title || "Untitled";
  document.getElementById("detail-meta").textContent = [memory.category, memory.memory_date, memory.location].filter(Boolean).join(" · ");
  document.getElementById("detail-story").textContent = memory.description || "";
  const tags = document.getElementById("detail-tags"); tags.innerHTML = "";
  (memory.tags || []).forEach(tag => { const span = document.createElement("span"); span.textContent = tag; tags.append(span); });
  const image = document.getElementById("detail-image");
  image.onload = () => overlay.hidden = false;
  image.src = memory.image_path ? `/media/${memory.image_path}` : "";
  if (!memory.image_path) overlay.hidden = false;
}

function closeDetail() { detailOpen = false; overlay.hidden = true; }
document.getElementById("detail-close").onclick = closeDetail;
document.addEventListener("keydown", event => { if (event.key === "Escape") closeDetail(); });

function renderArchive() {
  const list = document.getElementById("archive-list"); list.innerHTML = "";
  memories.forEach(memory => { const article = document.createElement("article"); article.innerHTML = `<span>${escapeHtml(memory.memory_date || "Undated")}</span><strong>${escapeHtml(memory.title)}</strong>`; list.append(article); });
}

function resize() {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  const isTouch = matchMedia("(pointer: coarse)").matches;
  renderer.setPixelRatio(Math.min(devicePixelRatio, isTouch ? 1.35 : 1.8));
  renderer.setSize(innerWidth, innerHeight, false);
}

function animate(time) {
  requestAnimationFrame(animate);
  const deltaSeconds = Math.min((time - previousFrameTime) / 1000, 0.05);
  previousFrameTime = time;
  const isTouch = matchMedia("(pointer: coarse)").matches;
  const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (!detailOpen && !dragging && !reducedMotion) {
    target.x += cameraVelocity.x * deltaSeconds;
    target.y += cameraVelocity.y * deltaSeconds;
    const velocityDecay = Math.pow(isTouch ? 0.82 : 0.88, deltaSeconds * 60);
    cameraVelocity.x *= velocityDecay;
    cameraVelocity.y *= velocityDecay;
  }
  const damping = 1 - Math.pow(reducedMotion ? 0.0005 : (isTouch ? 0.006 : 0.001), deltaSeconds);
  camera.position.x += (target.x-camera.position.x)*damping;
  camera.position.y += (target.y-camera.position.y)*damping;
  camera.position.z += (target.z-camera.position.z)*damping;

  meshes.forEach(mesh => {
    const spanX = 1980, spanY = 1680;
    const x = camera.position.x + ((mesh.userData.anchorX-camera.position.x+spanX/2)%spanX+spanX)%spanX-spanX/2;
    const y = camera.position.y + ((mesh.userData.anchorY-camera.position.y+spanY/2)%spanY+spanY)%spanY-spanY/2;
    mesh.position.x = x; mesh.position.y = y;
  });

  raycaster.setFromCamera(pointer,camera);
  const hits = raycaster.intersectObjects(meshes);
  const nextHovered = !detailOpen && hits.length ? hits[0].object : null;
  if (nextHovered !== hovered) {
    if (hovered) hovered.scale.set(1,1,1);
    hovered = nextHovered;
    if (hovered) { hovered.scale.set(1.035,1.035,1.035); label.classList.add("visible"); } else label.classList.remove("visible");
  }
  if (hovered) { label.innerHTML = `<strong>${escapeHtml(hovered.userData.memory.title)}</strong><span>${escapeHtml(hovered.userData.memory.memory_date || hovered.userData.memory.location || "")}</span>`; label.style.left=`${(pointer.x+1)*innerWidth/2}px`; label.style.top=`${(-pointer.y+1)*innerHeight/2}px`; }
  renderer.render(scene,camera);
}

init();
if (renderer) requestAnimationFrame(animate);

const archiveButton=document.getElementById("archive-button"), archivePanel=document.getElementById("archive-panel");
archiveButton.onclick=()=>{archivePanel.hidden=!archivePanel.hidden}; document.querySelector("[data-close-archive]").onclick=()=>archivePanel.hidden=true;
const filterButton=document.getElementById("filter-button"), filterPanel=document.getElementById("filter-panel");
filterButton.onclick=()=>filterPanel.hidden=!filterPanel.hidden; document.querySelector("[data-close-filter]").onclick=()=>filterPanel.hidden=true;
document.getElementById("apply-filter").onclick=()=>{const year=document.getElementById("year-filter").value.trim(),category=document.getElementById("category-filter").value.trim();loading.classList.remove("done");loadGallery({year,category}).finally(()=>filterPanel.hidden=true);};
