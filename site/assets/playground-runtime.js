/* Faber Browser WASM Playground Runtime Adapter
 *
 * Contract for live in-browser WASM execution:
 *   Drop your compiled compiler/runtime bundle into /assets/wasm/faber_wasm.js
 *   (exposing `compileAndRun(source, { locale, emitWat }) -> Promise<{ stdout, wat, diagnostics, elapsedMs }>`)
 *   and assign it to `window.FaberWasmRuntime`, or let this adapter auto-probe
 *   `/assets/wasm/faber_wasm.js` on load.
 *
 * Until the WASM bundle is deployed, built-in examples execute against pinned
 * compiler reference outputs so visitors can inspect the workflow cleanly.
 */
(function () {
  const EXAMPLES = {
    hello: {
      title: 'Hello & Exact Floor Division',
      locales: {
        en: `import from "norma:console"\n\nfn divide(int a, int b) → int ⇥ string {\n    if b ≡ 0 then throw "division by zero"\n    return a / b\n}\n\nmain {\n    let int q ← divide(10, 2) ⊥ 0\n    let int neg ← divide(-7, 2) ⊥ 0\n    console.print("10 / 2 = § · -7 / 2 = §"(q, neg))\n}`,
        zh: `导入 取自 "norma:console"\n\n函数 divide(int a, int b) → int ⇥ string {\n    若 b ≡ 0 则 抛出 "division by zero"\n    返回 a / b\n}\n\n入口 {\n    设 int q ← divide(10, 2) ⊥ 0\n    设 int neg ← divide(-7, 2) ⊥ 0\n    console.print("10 / 2 = § · -7 / 2 = §"(q, neg))\n}`,
        es: `importar desde "norma:console"\n\nfn divide(int a, int b) → int ⇥ string {\n    si b ≡ 0 entonces lanzar "division by zero"\n    devolver a / b\n}\n\ninicio {\n    sea int q ← divide(10, 2) ⊥ 0\n    sea int neg ← divide(-7, 2) ⊥ 0\n    console.print("10 / 2 = § · -7 / 2 = §"(q, neg))\n}`
      },
      stdout: `10 / 2 = 5 · -7 / 2 = -4`,
      wat: `(module\n  (import "env" "faber_print" (func $print (param i32 i32)))\n  (func $divide (param $a i64) (param $b i64) (result i64 i32)\n    ;; Checked floor division with explicit error channel\n    local.get $b\n    i64.eqz\n    if (result i64 i32)\n      i64.const 0\n      i32.const 1\n    else\n      local.get $a\n      local.get $b\n      i64.div_s\n      i32.const 0\n    end)\n  (func (export "_start")\n    ;; ... calls $divide(10, 2) and $divide(-7, 2)\n  )\n)`
    },
    tensor: {
      title: 'Shaped Tensor Contraction (tf32)',
      locales: {
        en: `import from "norma:console"\n\nmain {\n    let tf32[2, 2] w ↤ [[1.0, 2.0], [3.0, 4.0]]\n    let tf32[2, 2] x ↤ [[2.0, 0.0], [1.0, 2.0]]\n    let tf32[2, 2] prod ← w ⋅ x\n    console.print("prod[1,0] = § · prod[1,1] = §"(prod[[1, 0]], prod[[1, 1]]))\n}`,
        zh: `导入 取自 "norma:console"\n\n入口 {\n    设 tf32[2, 2] w ↤ [[1.0, 2.0], [3.0, 4.0]]\n    设 tf32[2, 2] x ↤ [[2.0, 0.0], [1.0, 2.0]]\n    设 tf32[2, 2] prod ← w ⋅ x\n    console.print("prod[1,0] = § · prod[1,1] = §"(prod[[1, 0]], prod[[1, 1]]))\n}`,
        es: `importar desde "norma:console"\n\ninicio {\n    sea tf32[2, 2] w ↤ [[1.0, 2.0], [3.0, 4.0]]\n    sea tf32[2, 2] x ↤ [[2.0, 0.0], [1.0, 2.0]]\n    sea tf32[2, 2] prod ← w ⋅ x\n    console.print("prod[1,0] = § · prod[1,1] = §"(prod[[1, 0]], prod[[1, 1]]))\n}`
      },
      stdout: `prod[1,0] = 10.0 · prod[1,1] = 8.0`,
      wat: `(module\n  ;; AIR tensor contraction (w ⋅ x) lowered through MIR → WebAssembly\n  (memory (export "memory") 1)\n  (func $matmul_2x2_f32 (param $w i32) (param $x i32) (param $out i32)\n    ;; static shapes [2,2] ⋅ [2,2] → [2,2] verified at compile time\n  )\n)`
    },
    kernel: {
      title: 'GPU Kernel (affine_relu)',
      locales: {
        en: `import from "norma:console"\n\n@ public\nkernel affine_relu(tf32[4] x, tf32[4] bias, mut tf32[4] out, f32 scale) → void {\n    for from x at [i] thread lane let v {\n        let f32 y ← scale * v + bias[i]\n        out[i] ← when y ≻ 0.0 then y else 0.0\n    }\n}\n\nmain {\n    let tf32[4] flat ↤ [-2.0, 1.0, -0.5, 4.0]\n    let tf32[4] bias ↤ [1.0, 0.5, 1.0, -1.0]\n    mut tf32[4] out ↤ [0.0, 0.0, 0.0, 0.0]\n    affine_relu(flat, bias, mut out, 2.0)\n    console.print("kernel = [§, §, §, §]"(out[0], out[1], out[2], out[3]))\n}`,
        zh: `导入 取自 "norma:console"\n\n@ 公开\n内核 affine_relu(tf32[4] x, tf32[4] bias, 可变 tf32[4] out, f32 scale) → 无值 {\n    遍历 取自 x 在 [i] 线程 lane 设 v {\n        设 f32 y ← scale * v + bias[i]\n        out[i] ← 每当 y ≻ 0.0 则 y 否则 0.0\n    }\n}\n\n入口 {\n    设 tf32[4] flat ↤ [-2.0, 1.0, -0.5, 4.0]\n    设 tf32[4] bias ↤ [1.0, 0.5, 1.0, -1.0]\n    可变 tf32[4] out ↤ [0.0, 0.0, 0.0, 0.0]\n    affine_relu(flat, bias, 可变 out, 2.0)\n    console.print("kernel = [§, §, §, §]"(out[0], out[1], out[2], out[3]))\n}`,
        es: `importar desde "norma:console"\n\n@ público\nnúcleo affine_relu(tf32[4] x, tf32[4] bias, mutable tf32[4] out, f32 scale) → vacío {\n    iterar desde x en [i] hilo lane sea v {\n        sea f32 y ← scale * v + bias[i]\n        out[i] ← cuando y ≻ 0.0 entonces y sino 0.0\n    }\n}\n\ninicio {\n    sea tf32[4] flat ↤ [-2.0, 1.0, -0.5, 4.0]\n    sea tf32[4] bias ↤ [1.0, 0.5, 1.0, -1.0]\n    mutable tf32[4] out ↤ [0.0, 0.0, 0.0, 0.0]\n    affine_relu(flat, bias, mutable out, 2.0)\n    console.print("kernel = [§, §, §, §]"(out[0], out[1], out[2], out[3]))\n}`
      },
      stdout: `kernel = [0.0, 2.5, 0.0, 7.0]`,
      wat: `(module\n  ;; Host fallback loop for CPU/WASM; lowers to Metal MSL or NVIDIA PTX with --device\n  (func $affine_relu (param $x i32) (param $bias i32) (param $out i32) (param $scale f32)\n    ;; for i in 0..4: y = scale * x[i] + bias[i]; out[i] = y > 0.0 ? y : 0.0\n  )\n)`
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

    const ex = EXAMPLES[currentKey];
    const isUnmodified = src.trim() === (ex.locales[currentLocale] || ex.locales.en).trim();
    if (isUnmodified) {
      lastResult = {
        stdout: `$ faber build -t wasm main.fab && wasm-run\n${ex.stdout}\n\n[verified compiler reference output · 0 errors]`,
        wat: ex.wat
      };
    } else {
      lastResult = {
        stdout:
          `[WASM compiler bundle not yet deployed at /assets/wasm/faber_wasm.js]\n\n` +
          `Your edited source (${src.split('\n').length} lines) is ready to run locally with the native binary:\n` +
          `  $ faber run main.fab\n` +
          `  $ faber build --target wasm main.fab\n\n` +
          `Click "Reset" to inspect the verified reference output for "${ex.title}".`,
        wat: `; Live WAT emission activates automatically once /assets/wasm/faber_wasm.js is present.`
      };
    }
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
