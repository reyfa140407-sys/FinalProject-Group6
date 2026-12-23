import streamlit as st

_JS = """
<script>
(() => {
  window.__sfxOn = __ON__;
  if (window.__sfxReady) return;   // pasang listener sekali saja
  window.__sfxReady = true;

  let ctx, last = 0;

  // Satu nada pendek: frekuensi awal -> akhir
  function tone(from, to, dur, type, delay = 0, vol = 0.12) {
    const t = ctx.currentTime + delay;
    const osc = ctx.createOscillator(), gain = ctx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(from, t);
    osc.frequency.exponentialRampToValueAtTime(to, t + dur);
    gain.gain.setValueAtTime(vol, t);
    gain.gain.exponentialRampToValueAtTime(0.001, t + dur);
    osc.connect(gain).connect(ctx.destination);
    osc.start(t);
    osc.stop(t + dur);
  }

  const sounds = {
    click:  () => tone(700, 420, 0.09, "triangle"),
    nav:    () => { tone(520, 520, 0.09, "sine"); tone(780, 780, 0.13, "sine", 0.07); },
    toggle: () => tone(900, 1200, 0.06, "square", 0, 0.05),
    done:   () => [523, 659, 784].forEach((f, i) => tone(f, f, 0.14, "sine", i * 0.08))
  };

  function play(name) {
    if (!window.__sfxOn || Date.now() - last < 60) return;  // cegah bunyi dobel
    last = Date.now();
    ctx = ctx || new (window.AudioContext || window.webkitAudioContext)();
    ctx.resume();
    sounds[name]();
  }

  document.addEventListener("click", (e) => {
    const el = e.target.closest(
      'button, summary, label[data-baseweb], [role="option"], [data-baseweb="select"]'
    );
    if (!el) return;
    if (el.closest('[data-testid="stDownloadButton"]')) play("done");
    else if (el.closest('[data-testid="stSidebar"] .stButton')) play("nav");
    else if (el.matches("label")) play("toggle");
    else play("click");
  }, true);

  // Slider: bunyi saat dilepas
  let sliding = false;
  document.addEventListener("pointerdown", (e) => {
    sliding = !!e.target.closest('[data-testid="stSlider"]');
  }, true);
  document.addEventListener("pointerup", () => {
    if (sliding) play("toggle");
    sliding = false;
  }, true);
})();
</script>
"""


def add_click_sounds():
    on = st.sidebar.toggle("🔊 Efek suara", value=True, key="sfx_on")
    st.html(_JS.replace("__ON__", "true" if on else "false"), unsafe_allow_javascript=True)
