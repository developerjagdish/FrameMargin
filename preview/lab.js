/* Local playback experiment. Uses the included MP4 files and in-memory marks. */
const cuts = [
  {file: 'cut-v1-landscape.mp4', x: 0.6, y: 0.4, marks: []},
  {file: 'cut-v2-portrait.mp4', x: 0.3, y: 0.62, marks: []}
];
const el = id => document.getElementById(id);
const video = el('video');
const stage = el('stage');
let selected = 0;
let shown = null;
let seekGeneration = 0;
let cancelWait = null;
function rect() {
  const scale = Math.min(stage.clientWidth / video.videoWidth, stage.clientHeight / video.videoHeight);
  const w = scale * video.videoWidth, h = scale * video.videoHeight;
  return {w, h, x: (stage.clientWidth - w) / 2, y: (stage.clientHeight - h) / 2};
}
function renderMark() {
  const dot = el('mark');
  dot.hidden = !shown || !video.videoWidth;
  if (dot.hidden) return;
  const r = rect();
  dot.style.left = (r.x + shown.x * r.w) + 'px';
  dot.style.top = (r.y + shown.y * r.h) + 'px';
}
function resetSeek() {
  seekGeneration++;
  if (cancelWait) { cancelWait(); cancelWait = null; }
}
function seek(time, after) {
  resetSeek();
  const id = seekGeneration;
  video.pause();
  shown = null; renderMark();
  if (!video.videoWidth || !Number.isFinite(video.duration)) return;
  const target = Math.min(time, video.duration);
  if (!video.seeking && Math.abs(video.currentTime - target) < 0.001) { after?.(); return; }
  const finish = () => {
    if (id !== seekGeneration || video.seeking || Math.abs(video.currentTime - target) > 0.1) return;
    cancelWait?.(); cancelWait = null; after?.();
  };
  video.addEventListener('seeked', finish);
  cancelWait = () => video.removeEventListener('seeked', finish);
  video.currentTime = target;
}
function renderList() {
  el('list').replaceChildren();
  for (const mark of cuts[selected].marks) {
    const li = document.createElement('li'), btn = document.createElement('button');
    btn.textContent = 'Replay ' + (mark.ms / 1000).toFixed(3) + ' s';
    btn.addEventListener('click', () => seek(mark.ms / 1000, () => {
      shown = mark; renderMark(); el('status').textContent = 'Showing saved mark.';
    }));
    li.append(btn); el('list').append(li);
  }
}
function add(x, y) {
  if (!video.videoWidth || video.seeking) return;
  if (!video.paused) { video.pause(); el('status').textContent = 'Paused. Choose the point to mark.'; return; }
  resetSeek();
  shown = {ms: Math.round(video.currentTime * 1000), x, y};
  cuts[selected].marks.push(shown); renderList(); renderMark();
  el('status').textContent = 'Mark saved at (' + x.toFixed(3) + ', ' + y.toFixed(3) + ').';
}
function clock() {
  el('clock').value = video.currentTime.toFixed(3) + ' s'; el('scrub').value = video.currentTime;
}
function loadCut() {
  resetSeek(); selected = Number(el('cut').value); shown = null;
  video.pause(); video.src = '../fixtures/' + cuts[selected].file;
  el('status').textContent = ''; renderMark(); renderList(); clock();
}
stage.addEventListener('click', e => {
  if (!video.videoWidth) return;
  const r = rect(), canvas = stage.getBoundingClientRect();
  const x = (e.clientX - canvas.left - r.x) / r.w, y = (e.clientY - canvas.top - r.y) / r.h;
  if (x >= 0 && x <= 1 && y >= 0 && y <= 1) add(x, y);
});
el('cut').addEventListener('change', loadCut);
el('toggle').addEventListener('click', async () => {
  if (!video.paused) { video.pause(); return; }
  try { await video.play(); } catch { el('status').textContent = 'Cannot play this clip. Check MP4 support and the fixtures folder.'; }
});
video.addEventListener('play', () => {
  resetSeek(); shown = null; renderMark(); el('toggle').textContent = 'Pause';
});
video.addEventListener('pause', () => { el('toggle').textContent = 'Play'; });
video.addEventListener('error', () => { el('status').textContent = 'Video unavailable. Extract the entire ZIP and reopen this page in a browser with MP4 playback.'; });
video.addEventListener('timeupdate', clock);
video.addEventListener('seeked', clock);
video.addEventListener('loadedmetadata', () => { el('scrub').max = video.duration; clock(); });
el('scrub').addEventListener('input', e => seek(Number(e.target.value)));
el('jump').addEventListener('click', () => seek(12));
el('place').addEventListener('click', () => add(cuts[selected].x, cuts[selected].y));
el('resize').addEventListener('click', () => {
  const narrow = stage.classList.toggle('narrow');
  el('resize').setAttribute('aria-pressed', String(narrow)); renderMark();
});
new ResizeObserver(renderMark).observe(stage);
loadCut();
