const $ = (id) => document.getElementById(id);
const RATE = 16000;
const MAX_SECONDS = 30; // Audio-Grenze von Gemma 4
let recorder = null;

function add(kind, text) {
  const div = document.createElement("div");
  div.className = `msg ${kind}`;
  div.textContent = text;
  $("log").append(div);
  $("log").scrollTop = $("log").scrollHeight;
}

function busy(label) {
  $("status").textContent = label || "Bereit";
  for (const el of document.querySelectorAll("button, #input")) el.disabled = Boolean(label);
}

async function post(path, body) {
  const response = await fetch(path, { method: "POST", headers: { "X-Jarvis": "1" }, body });
  const data = await response.json();
  if (!response.ok) throw new Error(data.error);
  return data;
}

async function loadFiles() {
  const data = await (await fetch("/api/files")).json();
  $("root").textContent = data.root;
  $("files").textContent = data.files;
}

// Nur lokale Stimmen, damit kein Text an Online-Dienste geht.
function speak(text) {
  const voice = speechSynthesis.getVoices().find((v) => v.localService && v.lang.startsWith("de"));
  if (!$("speak").checked || !voice) return;
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.voice = voice;
  speechSynthesis.cancel();
  speechSynthesis.speak(utterance);
}

async function send(text) {
  add("user", text);
  busy("Denkt nach …");
  try {
    const data = await post("/api/chat", JSON.stringify({ message: text }));
    add("jarvis", data.answer);
    speak(data.answer);
    for (const call of data.tools) {
      const item = document.createElement("li");
      item.textContent = `${call.ok ? "✓" : "✗"} ${call.tool} ${Object.values(call.arguments).join(" ")}`;
      $("actions").prepend(item);
    }
    await loadFiles();
  } catch (error) {
    add("error", error.message);
  }
  busy();
  $("input").focus();
}

async function toWav(blob) {
  const context = new AudioContext();
  const audio = await context.decodeAudioData(await blob.arrayBuffer());
  await context.close();
  const length = Math.min(Math.ceil(audio.duration * RATE), MAX_SECONDS * RATE);
  const offline = new OfflineAudioContext(1, length, RATE);
  const source = offline.createBufferSource();
  source.buffer = audio;
  source.connect(offline.destination);
  source.start();
  const samples = (await offline.startRendering()).getChannelData(0);
  const view = new DataView(new ArrayBuffer(44 + samples.length * 2));
  const tag = (pos, s) => [...s].forEach((c, i) => view.setUint8(pos + i, c.charCodeAt(0)));
  tag(0, "RIFF"); view.setUint32(4, 36 + samples.length * 2, true); tag(8, "WAVE");
  tag(12, "fmt "); view.setUint32(16, 16, true); view.setUint16(20, 1, true);
  view.setUint16(22, 1, true); view.setUint32(24, RATE, true);
  view.setUint32(28, RATE * 2, true); view.setUint16(32, 2, true); view.setUint16(34, 16, true);
  tag(36, "data"); view.setUint32(40, samples.length * 2, true);
  samples.forEach((s, i) => view.setInt16(44 + i * 2, Math.max(-1, Math.min(1, s)) * 32767, true));
  return view.buffer;
}

async function transcribe(chunks) {
  busy("Hört zu …");
  let text = "";
  try {
    ({ text } = await post("/api/transcribe", await toWav(new Blob(chunks))));
    if (!text) add("error", "Nichts verstanden.");
  } catch (error) {
    add("error", error.message);
  }
  busy();
  if (text) await send(text);
}

$("mic").onclick = async () => {
  if (recorder) return recorder.stop();
  speechSynthesis.cancel();
  $("mic").disabled = true;
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const chunks = [];
    recorder = new MediaRecorder(stream);
    recorder.ondataavailable = (event) => chunks.push(event.data);
    const timer = setTimeout(() => recorder?.stop(), MAX_SECONDS * 1000);
    recorder.onstop = () => {
      clearTimeout(timer);
      stream.getTracks().forEach((track) => track.stop());
      recorder = null;
      $("mic").classList.remove("recording");
      $("mic").textContent = "Sprechen";
      transcribe(chunks);
    };
    recorder.start();
    $("mic").classList.add("recording");
    $("mic").textContent = "Stopp";
  } catch (error) {
    add("error", `Mikrofon nicht verfügbar: ${error.message}`);
  }
  $("mic").disabled = false;
};

$("form").onsubmit = (event) => {
  event.preventDefault();
  const text = $("input").value.trim();
  if (!text || recorder) return;
  $("input").value = "";
  send(text);
};

$("reset").onclick = async () => {
  await post("/api/reset");
  $("log").replaceChildren();
  $("actions").replaceChildren();
};

speechSynthesis.getVoices(); // Stimmenliste früh laden
loadFiles();
