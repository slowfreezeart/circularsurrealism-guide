/* Tiny WebAudio cues. No files, no music. Off until the visitor turns it on. */
var ctx = null;
var last = 0;

function context() {
  if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
  if (ctx.state === "suspended") ctx.resume();
  return ctx;
}

export function enable() { context(); }

export function tick() {
  var now = performance.now();
  if (now - last < 70) return;
  last = now;
  var audio = context();
  var osc = audio.createOscillator();
  var gain = audio.createGain();
  osc.type = "sine";
  osc.frequency.value = 740;
  gain.gain.setValueAtTime(0.0001, audio.currentTime);
  gain.gain.exponentialRampToValueAtTime(0.02, audio.currentTime + 0.01);
  gain.gain.exponentialRampToValueAtTime(0.0001, audio.currentTime + 0.06);
  osc.connect(gain);
  gain.connect(audio.destination);
  osc.start();
  osc.stop(audio.currentTime + 0.07);
}

export function whoosh() {
  var audio = context();
  var osc = audio.createOscillator();
  var gain = audio.createGain();
  osc.type = "triangle";
  osc.frequency.setValueAtTime(520, audio.currentTime);
  osc.frequency.exponentialRampToValueAtTime(180, audio.currentTime + 0.18);
  gain.gain.setValueAtTime(0.03, audio.currentTime);
  gain.gain.exponentialRampToValueAtTime(0.0001, audio.currentTime + 0.2);
  osc.connect(gain);
  gain.connect(audio.destination);
  osc.start();
  osc.stop(audio.currentTime + 0.21);
}
