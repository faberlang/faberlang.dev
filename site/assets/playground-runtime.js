/* Faber Browser WASM Playground Runtime Adapter
 *
 * Contract for live in-browser WASM execution:
 *   Drop your compiled compiler/runtime bundle into /assets/wasm/faber_wasm.js
 *   (exposing `compileAndRun(source, { locale, emitWat }) -> Promise<{ stdout, wat, diagnostics, elapsedMs }>`)
 *   and assign it to `window.FaberWasmRuntime`, or let this adapter auto-probe
 *   `/assets/wasm/faber_wasm.js` on load.
 *
 * Until the WASM bundle is deployed, execution and WAT output are unavailable.
 */
(function () {
  const EXAMPLES = {
    hello: {
      title: "Hello & Exact Floor Division",
      locales: {
        "en": "import from \"faber:console\"\n\nfn divide(signed a, signed b) → signed ⇥ string {\n    if b ≡ 0 then throw \"division by zero\"\n    return a / b\n}\n\nmain {\n    let signed q ← divide(10, 2) ⊥ 0\n    let signed neg ← divide(-7, 2) ⊥ 0\n    console.out ⇇ \"10 / 2 = § · -7 / 2 = §\\n\"(q, neg)\n}\n",
        "zh-Hans": "+++ toml\nlocale = \"zh-Hans\"\n\n+++ faber\n导入 取自 \"faber:console\"\n\n函数 divide(有符号 a, 有符号 b) → 有符号 ⇥ 文本 {\n    如果 b ≡ 0 则 抛错 \"division by zero\"\n    返回 a / b\n}\n\n入口 {\n    设 有符号 q ← divide(10, 2) ⊥ 0\n    设 有符号 neg ← divide(-7, 2) ⊥ 0\n    console.out ⇇ \"10 / 2 = § · -7 / 2 = §\\n\"(q, neg)\n}\n",
        "es": "+++ toml\nlocale = \"es\"\n\n+++ faber\nimportar desde \"faber:console\"\n\nfunción divide(signado a, signado b) → signado ⇥ texto {\n    si b ≡ 0 entonces lanzar \"division by zero\"\n    devolver a / b\n}\n\ninicio {\n    sea signado q ← divide(10, 2) ⊥ 0\n    sea signado neg ← divide(-7, 2) ⊥ 0\n    console.out ⇇ \"10 / 2 = § · -7 / 2 = §\\n\"(q, neg)\n}\n"
      }
    },
    tensor: {
      title: "Shaped Tensor Contraction (tf32)",
      locales: {
        "en": "import from \"faber:console\"\n\nmain {\n    let tf32[2, 2] w ↤ [[1.0, 2.0], [3.0, 4.0]]\n    let tf32[2, 2] x ↤ [[2.0, 0.0], [1.0, 2.0]]\n    let tf32[2, 2] prod ← w ⋅ x\n    console.out ⇇ \"prod[1,0] = § · prod[1,1] = §\\n\"(prod[[1, 0]], prod[[1, 1]])\n}\n",
        "zh-Hans": "+++ toml\nlocale = \"zh-Hans\"\n\n+++ faber\n导入 取自 \"faber:console\"\n\n入口 {\n    设 tf32[2, 2] w ↤ [[1.0, 2.0], [3.0, 4.0]]\n    设 tf32[2, 2] x ↤ [[2.0, 0.0], [1.0, 2.0]]\n    设 tf32[2, 2] prod ← w ⋅ x\n    console.out ⇇ \"prod[1,0] = § · prod[1,1] = §\\n\"(prod[[1, 0]], prod[[1, 1]])\n}\n",
        "es": "+++ toml\nlocale = \"es\"\n\n+++ faber\nimportar desde \"faber:console\"\n\ninicio {\n    sea tf32[2, 2] w ↤ [[1.0, 2.0], [3.0, 4.0]]\n    sea tf32[2, 2] x ↤ [[2.0, 0.0], [1.0, 2.0]]\n    sea tf32[2, 2] prod ← w ⋅ x\n    console.out ⇇ \"prod[1,0] = § · prod[1,1] = §\\n\"(prod[[1, 0]], prod[[1, 1]])\n}\n"
      }
    },
    kernel: {
      title: "GPU Kernel (affine_relu)",
      locales: {
        "en": "import from \"faber:console\"\n\n@ public\nkernel affine_relu(tf32[4] x, tf32[4] bias, mut tf32[4] out, f32 scale) → void {\n    for from x at [i] thread lane let v {\n        let f32 y ← scale * v + bias[i]\n        out[i] ← when y ≻ 0.0 then y else 0.0\n    }\n}\n\nmain {\n    let tf32[4] flat ↤ [-2.0, 1.0, -0.5, 4.0]\n    let tf32[4] bias ↤ [1.0, 0.5, 1.0, -1.0]\n    mut tf32[4] out ← empty\n    affine_relu(flat, bias, mut out, 2.0)\n    console.out ⇇ \"kernel = §\\n\"(out.flatten())\n}\n",
        "zh-Hans": "+++ toml\nlocale = \"zh-Hans\"\n\n+++ faber\n导入 取自 \"faber:console\"\n\n@ 公开\n内核 affine_relu(tf32[4] x, tf32[4] bias, 可变 tf32[4] out, f32 scale) → 无值 {\n    遍历 取自 x 在 [i] 线程 lane 设 v {\n        设 f32 y ← scale * v + bias[i]\n        out[i] ← 每当 y ≻ 0.0 则 y 否则 0.0\n    }\n}\n\n入口 {\n    设 tf32[4] flat ↤ [-2.0, 1.0, -0.5, 4.0]\n    设 tf32[4] bias ↤ [1.0, 0.5, 1.0, -1.0]\n    可变 tf32[4] out ← 空集\n    affine_relu(flat, bias, 可变 out, 2.0)\n    console.out ⇇ \"kernel = §\\n\"(out.flatten())\n}\n",
        "es": "+++ toml\nlocale = \"es\"\n\n+++ faber\nimportar desde \"faber:console\"\n\n@ público\nnúcleo affine_relu(tf32[4] x, tf32[4] bias, mutable tf32[4] out, f32 scale) → vacío {\n    iterar desde x en [i] hilo lane sea v {\n        sea f32 y ← scale * v + bias[i]\n        out[i] ← cuando y ≻ 0.0 entonces y sino 0.0\n    }\n}\n\ninicio {\n    sea tf32[4] flat ↤ [-2.0, 1.0, -0.5, 4.0]\n    sea tf32[4] bias ↤ [1.0, 0.5, 1.0, -1.0]\n    mutable tf32[4] out ← vacía\n    affine_relu(flat, bias, mutable out, 2.0)\n    console.out ⇇ \"kernel = §\\n\"(out.flatten())\n}\n"
      }
    }
  };

  const editor = document.getElementById('pg-editor');
  const outEl = document.getElementById('pg-output');
  const exampleSel = document.getElementById('pg-example');
  const localeSel = document.getElementById('pg-locale');
  const runBtn = document.getElementById('pg-run');
  const resetBtn = document.getElementById('pg-reset');
  const statusEl = document.getElementById('pg-status');
  const modeTabs = document.querySelectorAll('[data-out-mode]');

  if (!editor || !outEl) return;

  let currentKey = 'hello';
  let currentLocale = 'en';
  let outMode = 'stdout';
  let lastResult = { stdout: '', wat: '' };
  let wasmReady = false;

  async function probeWasmRuntime() {
    if (window.FaberWasmRuntime && typeof window.FaberWasmRuntime.compileAndRun === 'function') {
      wasmReady = true;
      updateStatus(true);
      return;
    }
    try {
      const resp = await fetch('/assets/wasm/faber_wasm.js', { method: 'HEAD' });
      if (resp.ok) {
        const mod = await import('/assets/wasm/faber_wasm.js');
        if (mod && typeof mod.compileAndRun === 'function') {
          window.FaberWasmRuntime = mod;
          wasmReady = true;
          updateStatus(true);
          return;
        }
      }
    } catch (_) {
      // Expected until the WASM compiler bundle is deployed.
    }
    updateStatus(false);
  }

  function updateStatus(live) {
    if (!statusEl) return;
    statusEl.innerHTML = live
      ? '<span class="status-dot"></span>WASM runtime loaded (live in-browser execution)'
      : '<span class="status-dot warn"></span>In-browser WASM execution coming soon';
  }

  function loadExample() {
    const ex = EXAMPLES[currentKey];
    editor.value = ex.locales[currentLocale] || ex.locales.en;
    runCode();
  }

  function renderOutput() {
    outEl.textContent = outMode === 'wat' ? lastResult.wat : lastResult.stdout;
  }

  async function runCode() {
    const src = editor.value;
    if (wasmReady && window.FaberWasmRuntime) {
      outEl.textContent = 'Compiling to WebAssembly…';
      try {
        const res = await window.FaberWasmRuntime.compileAndRun(src, {
          locale: currentLocale,
          emitWat: true
        });
        lastResult = {
          stdout: (res.stdout || '') + (res.diagnostics ? '\n' + res.diagnostics : ''),
          wat: res.wat || '; No WAT returned'
        };
      } catch (err) {
        lastResult = { stdout: 'WASM runtime error: ' + err.message, wat: '' };
      }
      renderOutput();
      return;
    }

    lastResult = {
      stdout: 'WASM compiler bundle is not available. Save the source and run it locally with `faber run main.fab`.',
      wat: '; WAT output requires a compatible WASM compiler bundle.'
    };
    renderOutput();
  }

  exampleSel.addEventListener('change', () => { currentKey = exampleSel.value; loadExample(); });
  localeSel.addEventListener('change', () => { currentLocale = localeSel.value; loadExample(); });
  runBtn.addEventListener('click', runCode);
  resetBtn.addEventListener('click', loadExample);
  modeTabs.forEach((btn) => {
    btn.addEventListener('click', () => {
      outMode = btn.getAttribute('data-out-mode');
      modeTabs.forEach((b) => {
        const active = b === btn;
        b.setAttribute('aria-selected', String(active));
        b.setAttribute('data-active', String(active));
      });
      renderOutput();
    });
  });

  editor.addEventListener('keydown', (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key === 'Enter') {
      e.preventDefault();
      runCode();
    }
  });

  const shell = document.querySelector('.pg-shell');
  if (shell && shell.classList.contains('is-disabled')) {
    updateStatus(false);
    loadExample();
  } else {
    probeWasmRuntime();
    loadExample();
  }
})();
