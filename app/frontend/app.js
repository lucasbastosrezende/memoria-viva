(() => {
  "use strict";

  const state = {
    system: null,
    reunioes: [],
    currentReuniao: null,
    currentSubtab: "transcricao",
    atasRef: [],
    drafts: new Map(),
    // Gravação ao vivo
    recording: false,
    paused: false,
    mediaStream: null,
    fullRecorder: null,
    fullChunks: [],
    liveJobs: new Set(),
    saving: false,
    starting: false,
    liveRecorder: null,
    liveChunkOffset: 0,
    recStartMs: 0,
    recElapsedSec: 0,
    timerInterval: null,
    audioCtx: null,
    analyser: null,
    waveRaf: null,
  };

  // ==================== HELPERS ====================
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function fmtTime(sec) {
    const t = Math.max(0, Math.floor(Number(sec) || 0));
    const h = Math.floor(t / 3600);
    const m = Math.floor((t % 3600) / 60);
    const s = t % 60;
    if (h > 0) return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
    return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  }

  function fmtStatus(st) {
    const map = {
      rascunho: "Rascunho",
      audio_salvo: "Áudio salvo",
      transcrita: "Transcrita",
      ata_gerada: "Ata gerada (revisar)",
      revisada: "Revisada e aprovada",
    };
    return map[st] || st;
  }

  let toastTimer = null;
  function toast(msg, type = "") {
    const el = $("#toast");
    el.textContent = msg;
    el.className = "toast" + (type ? " " + type : "");
    el.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { el.hidden = true; }, 4200);
  }

  async function api(url, opts = {}) {
    const resp = await fetch(url, opts);
    if (!resp.ok) {
      let detail = `Erro HTTP ${resp.status}`;
      try {
        const j = await resp.json();
        detail = j.detail || j.message || detail;
      } catch {}
      throw new Error(detail);
    }
    const ct = resp.headers.get("content-type") || "";
    if (ct.includes("application/json")) return resp.json();
    return resp.text();
  }

  function selectedLlm() {
    const val = $("#globalLlmSelect")?.value || "auto";
    return val === "auto" ? null : val;
  }

  // ==================== NAVEGAÇÃO ====================
  function switchTab(tab) {
    $$("#mainNav button").forEach(b => b.classList.toggle("active", b.dataset.tab === tab));
    ["reunioes", "atas-ref", "busca", "hardware", "auditoria"].forEach(t => {
      const el = $(`#tab-${t}`);
      if (el) el.hidden = t !== tab;
    });
    if (tab === "atas-ref") loadAtasRef();
    if (tab === "hardware") loadSystemStatus();
    if (tab === "auditoria") loadAuditoria();
  }

  function openModal(id) {
    const m = $(`#${id}`);
    if (m) m.hidden = false;
  }

  function closeModal(id) {
    const m = $(`#${id}`);
    if (m) m.hidden = true;
  }

  // ==================== SISTEMA & HARDWARE ====================
  async function loadSystemStatus() {
    try {
      const data = await api("/api/system/status");
      state.system = data;
      renderHwStrip(data);
      renderGlobalLlmSelect(data);
      renderHardwareTab(data);
    } catch (err) {
      $("#hwStrip").innerHTML = `<span class="dot err"></span><span>Backend offline</span>`;
    }
  }

  function renderHwStrip(data) {
    const hw = data.hardware;
    const ol = data.ollama;
    const gpuTxt = hw.gpu_disponivel ? `${hw.gpu_nome} (${hw.vram_total_gb} GB)` : `CPU (${hw.cpu_cores_logicos} threads)`;
    const olTxt = ol.online ? `Ollama OK (${ol.modelos_instalados.length} modelos)` : "Ollama offline";
    const dotCls = ol.online ? "" : "warn";
    $("#hwStrip").innerHTML = `<span class="dot ${dotCls}"></span><span>${esc(gpuTxt)} · ${esc(olTxt)}</span>`;
  }

  function renderGlobalLlmSelect(data) {
    const sel = $("#globalLlmSelect");
    const prev = sel.value;
    const installed = (data.ollama?.modelos_instalados || []).map(m => m.name);
    let html = `<option value="auto">LLM: Automático (${esc(data.hardware?.llm_sugerido || "padrão")})</option>`;
    for (const m of installed) {
      html += `<option value="${esc(m)}">${esc(m)} (instalado)</option>`;
    }
    sel.innerHTML = html;
    if (prev && [...sel.options].some(o => o.value === prev)) sel.value = prev;
  }

  function renderHardwareTab(data) {
    const hw = data.hardware;
    const ol = data.ollama;
    const wh = data.whisper;

    $("#hwKpis").innerHTML = `
      <div class="kpi">
        <small>Placa de Vídeo (GPU)</small>
        <b>${hw.gpu_disponivel ? hw.vram_total_gb + " GB" : "Sem GPU"}</b>
        <span>${esc(hw.gpu_nome || "Modo CPU")} ${hw.gpu_disponivel ? `· ${hw.vram_livre_gb} GB livres` : ""}</span>
      </div>
      <div class="kpi">
        <small>Processador &amp; RAM</small>
        <b>${hw.cpu_cores_fisicos}C / ${hw.cpu_cores_logicos}T</b>
        <span>RAM: ${hw.ram_total_gb} GB (${hw.ram_disponivel_gb} GB livres)</span>
      </div>
      <div class="kpi">
        <small>Perfil Recomendado</small>
        <b>${esc(hw.perfil_sugerido.toUpperCase())}</b>
        <span>Whisper: ${esc(hw.whisper_sugerido)} · LLM: ${esc(hw.llm_sugerido)}</span>
      </div>
      <div class="kpi">
        <small>Serviços Locais</small>
        <b>${ol.online ? "Ollama Online" : "Ollama Offline"}</b>
        <span>FFmpeg: ${data.ffmpeg_disponivel ? "OK" : "Não encontrado"}</span>
      </div>
    `;

    $("#whisperStatusBox").innerHTML = wh.carregado
      ? `Whisper carregado em memória: <b>${esc(wh.modelo)}</b> (${esc(wh.device)} / ${esc(wh.compute_type)})`
      : `Whisper não está ocupando memória no momento (carrega sob demanda).`;

    const installedNames = new Set((ol.modelos_instalados || []).map(m => m.name));
    $("#ollamaStatusText").innerHTML = ol.online
      ? `Ollama conectado em <code>${esc(ol.base_url)}</code>. Modelos instalados: <b>${installedNames.size}</b>.`
      : `<span style="color:var(--rd);font-weight:600">Ollama não detectado em ${esc(ol.base_url)}.</span> Instale em <a href="https://ollama.com" target="_blank">ollama.com</a> para ativar resumo e geração de atas com IA local.`;

    $("#llmCatalogBody").innerHTML = (data.catalogo_llm || []).map(m => {
      const isInst = installedNames.has(m.id);
      const fits = !hw.gpu_disponivel || hw.vram_total_gb >= m.vram_gb;
      return `
        <tr>
          <td><b>${esc(m.nome)}</b><div class="mono muted">${esc(m.id)}</div></td>
          <td><b>${m.vram_gb} GB</b>${fits ? "" : ' <span class="badge sigiloso">Excede GPU atual</span>'}</td>
          <td>${esc(m.tier)}</td>
          <td>${esc(m.recomendado_para)}</td>
          <td>${esc(m.velocidade_esperada)}</td>
          <td>
            ${isInst
              ? `<span class="badge revisada">Instalado</span>`
              : `<button class="btn sm pri" data-pull="${esc(m.id)}" ${ol.online ? "" : "disabled"}>Baixar</button>`}
          </td>
        </tr>
      `;
    }).join("");

    $$("[data-pull]").forEach(btn => {
      btn.addEventListener("click", async () => {
        const model = btn.dataset.pull;
        btn.disabled = true;
        btn.textContent = "Baixando...";
        toast(`Baixando ${model} no Ollama (pode levar alguns minutos)...`);
        try {
          await api("/api/system/ollama/pull", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ model }),
          });
          toast(`Modelo ${model} baixado com sucesso!`, "ok");
          loadSystemStatus();
        } catch (err) {
          toast(err.message, "err");
          btn.disabled = false;
          btn.textContent = "Baixar";
        }
      });
    });
  }

  // ==================== REUNIÕES ====================
  async function loadReunioes(selectId = null) {
    try {
      state.reunioes = await api("/api/reunioes");
      renderMeetingList();
      if (selectId) {
        await selectReuniao(selectId);
      } else if (state.currentReuniao) {
        const exists = state.reunioes.find(r => r.id === state.currentReuniao.id);
        if (exists) await selectReuniao(exists.id);
        else if (state.reunioes.length) await selectReuniao(state.reunioes[0].id);
      } else if (state.reunioes.length) {
        await selectReuniao(state.reunioes[0].id);
      }
    } catch (err) {
      toast("Erro ao carregar reuniões: " + err.message, "err");
    }
  }

  function renderMeetingList() {
    const box = $("#meetingList");
    if (!state.reunioes.length) {
      box.innerHTML = `<p class="muted">Nenhuma reunião cadastrada ainda.</p>`;
      return;
    }
    box.innerHTML = state.reunioes.map(r => `
      <button class="meeting-item ${state.currentReuniao?.id === r.id ? "active" : ""}" data-rid="${r.id}">
        <b>${esc(r.titulo)}</b>
        <div class="meta-row">
          <span>${esc(r.data_reuniao)}</span>
          <span class="badge ${esc(r.nivel_acesso)}">${esc(r.nivel_acesso)}</span>
          <span class="badge ${esc(r.status)}">${esc(fmtStatus(r.status))}</span>
        </div>
      </button>
    `).join("");

    $$(".meeting-item", box).forEach(el => {
      el.addEventListener("click", () => selectReuniao(Number(el.dataset.rid)));
    });
  }

  async function selectReuniao(id, jumpToSec = null) {
    if (state.recording || state.starting || state.saving) return toast("Encerre e salve a gravação primeiro.");
    try {
      const data = await api(`/api/reunioes/${id}`);
      if (state.recording || state.starting || state.saving) return;
      state.currentReuniao = data;
      renderMeetingList();
      renderMeetingDetail();
      if (jumpToSec !== null) {
        setTimeout(() => seekAudio(jumpToSec), 200);
      }
    } catch (err) {
      toast(err.message, "err");
    }
  }

  function renderMeetingDetail() {
    const r = state.currentReuniao;
    if (!r) return;

    const whisperOptions = (state.system?.catalogo_whisper || [
      { id: "large-v3-turbo", nome: "Large V3 Turbo" },
      { id: "large-v3", nome: "Large V3" },
      { id: "medium", nome: "Medium" },
      { id: "small", nome: "Small" },
      { id: "tiny", nome: "Tiny" },
    ]).map(w => `<option value="${esc(w.id)}">${esc(w.nome)} (${w.vram_gb || "?"} GB)</option>`).join("");

    const hasAudio = Boolean(r.audio_path);
    const previousWhisper = $("#whisperModelSelect")?.value;
    const segs = r.segmentos || [];

    $("#meetingDetailArea").innerHTML = `
      <div class="card">
        <div class="row-between">
          <div>
            <div class="row-gap">
              <h2 style="font-family:var(--f-disp)">${esc(r.titulo)}</h2>
              <span class="badge ${esc(r.nivel_acesso)}">${esc(r.nivel_acesso.toUpperCase())}</span>
              <span class="badge ${esc(r.status)}">${esc(fmtStatus(r.status))}</span>
            </div>
            <p class="muted" style="margin-top:4px">
              ${esc(r.setor)} · ${esc(r.data_reuniao)} · ${esc(r.local || "Sala de Reuniões")}
              ${r.numero_ata ? ` · Ata nº ${esc(r.numero_ata)}` : ""}
            </p>
          </div>
          <div class="row-gap">
            <button class="btn sm" id="btnToggleMeta">Editar Metadados</button>
            <button class="btn sm danger" id="btnDeleteReuniao">Excluir</button>
          </div>
        </div>

        <div id="metaEditBox" hidden class="mt-12" style="padding-top:12px;border-top:1px solid var(--line)">
          <form id="formEditMeta" class="form-grid">
            <div class="field"><label>Título</label><input class="input" name="titulo" value="${esc(r.titulo)}"></div>
            <div class="field"><label>Setor</label><input class="input" name="setor" value="${esc(r.setor)}"></div>
            <div class="field"><label>Data</label><input class="input" type="date" name="data_reuniao" value="${esc(r.data_reuniao)}"></div>
            <div class="field"><label>Local</label><input class="input" name="local" value="${esc(r.local || "")}"></div>
            <div class="field"><label>Número da Ata</label><input class="input" name="numero_ata" value="${esc(r.numero_ata || "")}"></div>
            <div class="field">
              <label>Nível de Acesso</label>
              <select class="select" name="nivel_acesso">
                <option value="publico" ${r.nivel_acesso === "publico" ? "selected" : ""}>Público</option>
                <option value="restrito" ${r.nivel_acesso === "restrito" ? "selected" : ""}>Restrito</option>
                <option value="sigiloso" ${r.nivel_acesso === "sigiloso" ? "selected" : ""}>Sigiloso</option>
              </select>
            </div>
            <div class="field full"><label>Participantes</label><input class="input" name="participantes" value="${esc(r.participantes || "")}"></div>
            <div class="field full"><label>Pauta</label><textarea class="textarea" name="pauta">${esc(r.pauta || "")}</textarea></div>
            <div class="field full"><button class="btn pri sm" type="submit">Salvar Alterações</button></div>
          </form>
        </div>

        <!-- PAINEL DE GRAVAÇÃO E UPLOAD -->
        <div class="rec-box ${state.recording ? "recording" : ""}" id="recBox">
          <div class="rec-top">
            <div class="rec-timer" id="recTimer">${fmtTime(state.recElapsedSec)}</div>
            <div class="row-gap">
              <button class="btn danger" id="btnRecMic" ${state.recording ? "disabled" : ""}>● Gravar Reunião (Microfone)</button>
              <button class="btn" id="btnRecScreen" ${state.recording ? "disabled" : ""}>Gravar Reunião Online (Aba + Mic)</button>
              <button class="btn warn" id="btnRecPause" ${state.recording ? "" : "hidden"}>${state.paused ? "Retomar" : "Pausar"}</button>
              <button class="btn ok" id="btnRecStop" ${state.recording ? "" : "hidden"}>■ Encerrar e Salvar Áudio</button>
            </div>
            <label class="row-gap" style="margin-left:auto;font-size:13px;cursor:pointer">
              <input type="checkbox" id="chkLiveTranscribe" checked>
              Transcrever ao vivo (a cada 20s)
            </label>
          </div>

          <canvas class="wave" id="waveCanvas" width="900" height="48"></canvas>

          <div class="rec-controls">
            <label class="btn sm" style="cursor:pointer">
              Enviar gravação existente (MP3, WAV, M4A, MP4, WebM...)
              <input type="file" id="audioUploadInput" accept="audio/*,video/*" hidden>
            </label>

            <select class="select" id="whisperModelSelect" style="width:auto">
              <option value="auto">Whisper: Automático (${esc(state.system?.hardware?.whisper_sugerido || "small")})</option>
              ${whisperOptions}
            </select>

            <label class="row-gap" style="font-size:12.5px;cursor:pointer" title="Libera VRAM da GPU após transcrever para rodar LLMs 24B–32B">
              <input type="checkbox" id="chkUnloadAfter">
              Liberar VRAM após transcrever
            </label>

            <button class="btn pri sm" id="btnTranscribeFull" ${hasAudio ? "" : "disabled"}>
              Transcrever Áudio Completo
            </button>
          </div>

          ${hasAudio ? `
            <div class="audio-player-wrap">
              <audio id="audioPlayer" controls src="/api/reunioes/${r.id}/audio?t=${Date.now()}"></audio>
              <span class="muted">Duração: <b>${fmtTime(r.duracao_segundos)}</b></span>
            </div>
            <div class="mono muted mt-12">
              Integridade SHA-256: ${esc(r.audio_sha256 || "-")} · Arquivo: ${esc(r.audio_original_name || "-")}
              ${r.whisper_model ? ` · STT: ${esc(r.whisper_model)}` : ""}
            </div>
          ` : `<p class="muted mt-12">Nenhum áudio salvo ainda. Inicie uma gravação ao vivo ou envie um arquivo de áudio/vídeo.</p>`}
        </div>

        <!-- SUB-ABAS -->
        <div class="subtabs" id="meetingSubtabs">
          <button class="${state.currentSubtab === "transcricao" ? "active" : ""}" data-sub="transcricao">
            1. Transcrição (${segs.length})
          </button>
          <button class="${state.currentSubtab === "resumo" ? "active" : ""}" data-sub="resumo">
            2. Resumo (IA Local)
          </button>
          <button class="${state.currentSubtab === "ata" ? "active" : ""}" data-sub="ata">
            3. Ata Oficial (Baseada nas Atas Anteriores)
          </button>
        </div>

        <div id="subtabContent"></div>
      </div>
    `;

    if (previousWhisper) $("#whisperModelSelect").value = previousWhisper;
    if (hasAudio) {
      $("#btnRecMic").disabled = $("#btnRecScreen").disabled = true;
      $("#audioUploadInput").parentElement.hidden = true;
    }
    bindMeetingEvents(r);
    renderSubtabContent(r);
  }

  function bindMeetingEvents(r) {
    $("#btnToggleMeta").addEventListener("click", () => {
      $("#metaEditBox").hidden = !$("#metaEditBox").hidden;
    });

    $("#formEditMeta").addEventListener("submit", async (e) => {
      e.preventDefault();
      const fd = new FormData(e.target);
      const body = Object.fromEntries(fd.entries());
      try {
        state.currentReuniao = await api(`/api/reunioes/${r.id}`, {
          method: "PATCH",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(body),
        });
        toast("Metadados atualizados!", "ok");
        loadReunioes(r.id);
      } catch (err) {
        toast(err.message, "err");
      }
    });

    $("#btnDeleteReuniao").addEventListener("click", async () => {
      if (state.recording || state.starting || state.saving) return toast("Finalize a gravação primeiro.");
      if (!confirm(`Excluir a reunião "${r.titulo}" e sua gravação?`)) return;
      try {
        await api(`/api/reunioes/${r.id}`, { method: "DELETE" });
        state.drafts.delete(r.id);
        state.currentReuniao = null;
        toast("Reunião excluída.");
        await loadReunioes();
        if (!state.reunioes.length) {
          $("#meetingDetailArea").innerHTML = `<div class="card"><p class="muted">Selecione ou crie uma nova reunião.</p></div>`;
        }
      } catch (err) {
        toast(err.message, "err");
      }
    });

    $("#btnRecMic").addEventListener("click", () => startRecording(false));
    $("#btnRecScreen").addEventListener("click", () => startRecording(true));
    $("#btnRecPause").addEventListener("click", togglePauseRecording);
    $("#btnRecStop").addEventListener("click", stopRecording);

    $("#audioUploadInput").addEventListener("change", async (e) => {
      const file = e.target.files?.[0];
      if (!file) return;
      const fd = new FormData();
      fd.append("file", file);
      toast(`Enviando ${file.name}...`);
      try {
        state.currentReuniao = await api(`/api/reunioes/${r.id}/audio`, { method: "POST", body: fd });
        toast("Áudio salvo com SHA-256! Agora clique em 'Transcrever Áudio Completo'.", "ok");
        renderMeetingDetail();
      } catch (err) {
        toast(err.message, "err");
      }
    });

    $("#btnTranscribeFull").addEventListener("click", async () => {
      if (r.segmentos?.some(s => s.editado) && !confirm("A nova transcrição substituirá as falas editadas. Continuar?")) return;
      const btn = $("#btnTranscribeFull");
      const whisper_model = $("#whisperModelSelect").value;
      const unload_after = $("#chkUnloadAfter").checked;
      btn.disabled = true;
      btn.textContent = "Transcrevendo (aguarde)...";
      toast(`Iniciando transcrição com Whisper (${whisper_model})...`);
      try {
        const res = await api(`/api/reunioes/${r.id}/transcribe`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ whisper_model, language: "pt", unload_after }),
        });
        state.currentReuniao = res;
        const m = res.transcricao_meta || {};
        toast(`Transcrição pronta! ${m.total_segmentos || 0} falas em ${m.tempo_processamento_s || 0}s (${m.modelo} / ${m.device}).`, "ok");
        state.currentSubtab = "transcricao";
        renderMeetingDetail();
        loadReunioes(r.id);
      } catch (err) {
        toast(err.message, "err");
        btn.disabled = false;
        btn.textContent = "Transcrever Áudio Completo";
      }
    });

    $$("#meetingSubtabs button").forEach(b => {
      b.addEventListener("click", () => {
        state.currentSubtab = b.dataset.sub;
        $$("#meetingSubtabs button").forEach(x => x.classList.toggle("active", x === b));
        renderSubtabContent(state.currentReuniao);
      });
    });

    const player = $("#audioPlayer");
    if (player) {
      player.addEventListener("timeupdate", () => highlightCurrentSegment(player.currentTime));
    }
  }

  function renderSubtabContent(r) {
    const box = $("#subtabContent");
    if (state.currentSubtab === "transcricao") {
      renderTranscricaoSubtab(box, r);
    } else if (state.currentSubtab === "resumo") {
      renderResumoSubtab(box, r);
    } else {
      renderAtaSubtab(box, r);
    }
  }

  function renderTranscricaoSubtab(box, r) {
    const segs = r.segmentos || [];
    if (!segs.length) {
      box.innerHTML = `<p class="muted">Nenhuma fala transcrita ainda. Grave ao vivo (com transcrição automática) ou clique em <b>Transcrever Áudio Completo</b>.</p>`;
      return;
    }

    const speakers = [...new Set(segs.map(s => s.locutor))];
    box.innerHTML = `
      <div class="row-between" style="margin-bottom:10px">
        <p class="muted">Clique no minuto para saltar o áudio. Edite o nome do locutor ou o texto diretamente (salva ao sair do campo).</p>
        <div class="row-gap">
          <select class="select" id="renameFrom" style="width:auto">
            ${speakers.map(sp => `<option value="${esc(sp)}">${esc(sp)}</option>`).join("")}
          </select>
          <input class="input" id="renameTo" style="width:170px" placeholder="Novo nome do locutor">
          <button class="btn sm" id="btnRenameSpeaker">Renomear em lote</button>
        </div>
      </div>
      <div class="seg-list" id="segList">
        ${segs.map(s => `
          <div class="seg-row" data-seg-id="${s.id}" data-start="${s.inicio}" data-end="${s.fim}">
            <button class="seg-time" title="Ir para ${fmtTime(s.inicio)}">${fmtTime(s.inicio)}</button>
            <input class="seg-speaker" value="${esc(s.locutor)}" aria-label="Locutor">
            <textarea class="seg-text" rows="2" aria-label="Texto da fala">${esc(s.texto)}</textarea>
            <span class="muted" style="font-size:11px">${s.editado ? "editado" : ""}</span>
          </div>
        `).join("")}
      </div>
    `;

    $("#btnRenameSpeaker").addEventListener("click", async () => {
      const nome_antigo = $("#renameFrom").value;
      const nome_novo = $("#renameTo").value.trim();
      if (!nome_novo) return toast("Informe o novo nome do locutor.", "err");
      try {
        await api(`/api/reunioes/${r.id}/segmentos/renomear-locutor`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ nome_antigo, nome_novo }),
        });
        toast("Locutor renomeado!", "ok");
        selectReuniao(r.id);
      } catch (err) {
        toast(err.message, "err");
      }
    });

    $$(".seg-row", box).forEach(row => {
      const segId = Number(row.dataset.segId);
      const start = Number(row.dataset.start);
      $(".seg-time", row).addEventListener("click", () => seekAudio(start));

      const saveSeg = async () => {
        const locutor = $(".seg-speaker", row).value;
        const texto = $(".seg-text", row).value;
        try {
          const saved = await api(`/api/segmentos/${segId}`, {
            method: "PATCH",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ locutor, texto }),
          });
          const original = r.segmentos.find(seg => seg.id === segId);
          if (original && (original.locutor !== saved.locutor || original.texto !== saved.texto)) {
            Object.assign(original, saved);
            Object.assign(r, { resumo: null, revisada_por: null, revisada_em: null, status: "transcrita" });
          }
        } catch (err) {
          toast("Erro ao salvar trecho: " + err.message, "err");
        }
      };
      $(".seg-speaker", row).addEventListener("change", saveSeg);
      $(".seg-text", row).addEventListener("change", saveSeg);
    });
  }

  function renderResumoSubtab(box, r) {
    const res = r.resumo;
    box.innerHTML = `
      <div class="row-between" style="margin-bottom:12px">
        <p class="muted">Gera resumo executivo, tópicos com timestamps, decisões e encaminhamentos usando LLM local (Ollama).</p>
        <button class="btn pri" id="btnGerarResumo">Gerar / Atualizar Resumo</button>
      </div>
      ${res ? `
        <div class="ai-notice">
          <b>Resumo automático gerado por IA local (${esc(r.llm_model || "Ollama")})</b> — sempre confira nos trechos da gravação antes de oficializar.
        </div>
        <div class="box-soft">
          <h4>Resumo Executivo</h4>
          <p>${esc(res.resumo_executivo || "Não disponível.")}</p>
        </div>
        <div class="resumo-grid">
          <div class="box-soft">
            <h4>Principais Tópicos</h4>
            <ul>${(res.topicos_principais || []).map(t => `<li>${esc(t)}</li>`).join("") || "<li class='muted'>Nenhum tópico listado.</li>"}</ul>
          </div>
          <div class="box-soft">
            <h4>Decisões Tomadas</h4>
            <ul>${(res.decisoes || []).map(d => `<li>${esc(d)}</li>`).join("") || "<li class='muted'>Nenhuma decisão registrada.</li>"}</ul>
          </div>
          <div class="box-soft">
            <h4>Encaminhamentos</h4>
            <ul>${(res.encaminhamentos || []).map(e => `<li><b>${esc(e.acao || e)}</b>${e.responsavel ? ` — Resp.: ${esc(e.responsavel)}` : ""}${e.prazo ? ` (Prazo: ${esc(e.prazo)})` : ""}</li>`).join("") || "<li class='muted'>Nenhum encaminhamento listado.</li>"}</ul>
          </div>
          <div class="box-soft">
            <h4>Pendências / Pontos em Aberto</h4>
            <ul>${(res.pendencias || []).map(p => `<li>${esc(p)}</li>`).join("") || "<li class='muted'>Nenhuma pendência listada.</li>"}</ul>
          </div>
        </div>
      ` : `<p class="muted">Nenhum resumo gerado ainda para esta reunião.</p>`}
    `;

    $("#btnGerarResumo").addEventListener("click", async () => {
      const btn = $("#btnGerarResumo");
      btn.disabled = true;
      btn.textContent = "Gerando resumo com IA...";
      try {
        const updated = await api(`/api/reunioes/${r.id}/resumo`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ llm_model: selectedLlm() }),
        });
        state.currentReuniao = updated;
        const m = updated.llm_meta || {};
        toast(`Resumo gerado em ${m.elapsed_s || 0}s (${m.model}, ${m.tokens_por_segundo || 0} t/s)!`, "ok");
        renderResumoSubtab(box, updated);
      } catch (err) {
        toast(err.message, "err");
        btn.disabled = false;
        btn.textContent = "Gerar / Atualizar Resumo";
      }
    });
  }

  async function renderAtaSubtab(box, r) {
    if (!state.atasRef.length) {
      try { state.atasRef = await api("/api/atas-referencia"); } catch {}
    }

    const levels = ["publico", "restrito", "sigiloso"];
    const checksHtml = state.atasRef.filter(a => levels.indexOf(a.nivel_acesso) <= levels.indexOf(r.nivel_acesso)).map(a => `
      <label class="ref-check">
        <input type="checkbox" class="ata-ref-chk" value="${a.id}">
        <span>${esc(a.titulo)}</span>
      </label>
    `).join("");

    box.innerHTML = `
      <div class="ai-notice">
        ${r.revisada_por
          ? `<b>Ata revisada e aprovada</b> por <b>${esc(r.revisada_por)}</b> em ${esc(r.revisada_em)}.`
          : `<b>Revisão humana obrigatória:</b> a IA redige a minuta seguindo o estilo das atas anteriores, mas um servidor deve revisar antes de aprovar e exportar.`}
      </div>

      <div class="box-soft" style="margin-bottom:12px">
        <h4>Atas anteriores usadas como modelo de estrutura e estilo</h4>
        <p class="muted">Marque até três atas que deseja usar como referência ou deixe desmarcado para seleção automática por similaridade:</p>
        <div class="ref-checks">${checksHtml || "<span class='muted'>Nenhuma ata de referência cadastrada.</span>"}</div>
        <div class="row-gap mt-12">
          <input class="input" id="ataExtraInstr" style="flex:1;min-width:240px" placeholder="Instruções extras opcionais (ex.: destacar o encaminhamento para a SMTI)">
          <button class="btn pri" id="btnGerarAta">Gerar Ata com Base nas Atas Anteriores</button>
        </div>
      </div>

      <textarea class="ata-editor" id="ataEditor" placeholder="A minuta da ata aparecerá aqui após a geração (ou você pode redigir/editar manualmente)...">${esc(r.ata_texto || "")}</textarea>

      <div class="row-between mt-12">
        <div class="row-gap">
          <button class="btn" id="btnSalvarAta">Salvar Rascunho</button>
          <a class="btn" href="/api/reunioes/${r.id}/export/docx" target="_blank">Exportar Word (.docx)</a>
          <a class="btn" href="/api/reunioes/${r.id}/export/md" target="_blank">Exportar Markdown (.md)</a>
        </div>
        <div class="row-gap">
          <input class="input" id="revisorInput" style="width:210px" placeholder="Nome do servidor revisor" value="${esc(r.revisada_por || "")}">
          <button class="btn ok" id="btnAprovarAta">Aprovar Revisão Humana</button>
        </div>
      </div>
    `;

    // O fim da gravação redesenha a tela. Preserve o texto digitado durante a reunião.
    if (state.drafts.has(r.id)) $("#ataEditor").value = state.drafts.get(r.id);
    $("#ataEditor").addEventListener("input", e => state.drafts.set(r.id, e.target.value));
    const refreshExports = () => {
      const approved = r.status === "revisada" && r.revisada_em && $("#ataEditor").value === r.ata_texto;
      $$("a[href*='/export/']", box).forEach(a => { a.hidden = !approved; });
      if (!approved) $(".ai-notice", box).textContent = "Revise e aprove esta versão para liberar a exportação.";
    };
    $("#ataEditor").addEventListener("input", refreshExports);
    refreshExports();
    $("#btnGerarAta").addEventListener("click", async () => {
      if ($("#ataEditor").value.trim() && !confirm("A nova minuta substituirá o texto atual. Continuar?")) return;
      const btn = $("#btnGerarAta");
      const checked = $$(".ata-ref-chk:checked", box).map(c => Number(c.value));
      if (checked.length > 3) return toast("Selecione até três referências.", "err");
      const instrucoes_extras = $("#ataExtraInstr").value.trim();
      btn.disabled = true;
      btn.textContent = "Redigindo ata com IA local...";
      try {
        const updated = await api(`/api/reunioes/${r.id}/gerar-ata`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            llm_model: selectedLlm(),
            referencia_ids: checked.length ? checked : null,
            instrucoes_extras,
          }),
        });
        state.drafts.delete(r.id);
        state.currentReuniao = updated;
        const m = updated.llm_meta || {};
        toast(`Minuta de ata gerada em ${m.elapsed_s || 0}s (${m.model}, ${m.tokens_por_segundo || 0} t/s)!`, "ok");
        renderMeetingDetail();
      } catch (err) {
        toast(err.message, "err");
        btn.disabled = false;
        btn.textContent = "Gerar Ata com Base nas Atas Anteriores";
      }
    });

    $("#btnSalvarAta").addEventListener("click", async () => {
      try {
        state.currentReuniao = await api(`/api/reunioes/${r.id}`, {
          method: "PATCH",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ ata_texto: $("#ataEditor").value }),
        });
        state.drafts.delete(r.id);
        renderMeetingDetail();
        toast("Ata salva!", "ok");
      } catch (err) {
        toast(err.message, "err");
      }
    });

    $("#btnAprovarAta").addEventListener("click", async () => {
      const revisada_por = $("#revisorInput").value.trim();
      if (!revisada_por) return toast("Informe o nome do servidor que revisou a ata.", "err");
      try {
        state.currentReuniao = await api(`/api/reunioes/${r.id}/aprovar`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ revisada_por, ata_texto: $("#ataEditor").value }),
        });
        state.drafts.delete(r.id);
        toast("Ata aprovada e registrada na auditoria!", "ok");
        renderMeetingDetail();
        loadReunioes(r.id);
      } catch (err) {
        toast(err.message, "err");
      }
    });
  }

  function seekAudio(sec) {
    const player = $("#audioPlayer");
    if (!player) return;
    player.currentTime = Math.max(0, Number(sec) || 0);
    player.play().catch(() => {});
  }

  function highlightCurrentSegment(t) {
    $$(".seg-row").forEach(row => {
      const s = Number(row.dataset.start);
      const e = Number(row.dataset.end);
      row.classList.toggle("playing", t >= s && t <= e + 0.3);
    });
  }

  // ==================== GRAVAÇÃO AO VIVO (MediaRecorder) ====================
  async function startRecording(includeSystemAudio = false) {
    const r = state.currentReuniao;
    if (!r || r.audio_path || state.recording || state.starting || state.saving) return;
    state.starting = true;
    state.extraStreams = [];
    state.recordingId = r.id;
    const live = $("#chkLiveTranscribe").checked;
    const liveModel = $("#whisperModelSelect").value;
    try {
      let stream;
      if (includeSystemAudio) {
        const displayStream = await navigator.mediaDevices.getDisplayMedia({ video: true, audio: true });
        state.extraStreams.push(displayStream);
        if (!displayStream.getAudioTracks().length) throw new Error("Marque Compartilhar áudio da aba.");
        const micStream = await navigator.mediaDevices.getUserMedia({ audio: true });
        state.extraStreams.push(micStream);
        const ctx = state.mixCtx = new AudioContext();
        const dest = ctx.createMediaStreamDestination();
        if (displayStream.getAudioTracks().length) {
          ctx.createMediaStreamSource(displayStream).connect(dest);
        }
        ctx.createMediaStreamSource(micStream).connect(dest);
        stream = dest.stream;
        state.extraStreams = [displayStream, micStream];
      } else {
        stream = await navigator.mediaDevices.getUserMedia({
          audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true },
        });
        state.extraStreams = [];
      }

      state.mediaStream = stream;
      state.recording = true;
      state.paused = false;
      state.fullChunks = [];
      state.recElapsedSec = 0;
      state.liveChunkOffset = 0;

      const mime = MediaRecorder.isTypeSupported("audio/webm;codecs=opus")
        ? "audio/webm;codecs=opus"
        : "audio/webm";

      state.fullRecorder = new MediaRecorder(stream, { mimeType: mime });
      state.fullRecorder.ondataavailable = (ev) => {
        if (ev.data && ev.data.size > 0) state.fullChunks.push(ev.data);
      };
      state.fullRecorder.start(1000);

      // Visualizador de onda
      setupWaveform(stream);

      // Cronômetro
      state.timerInterval = setInterval(() => {
        if (!state.paused) {
          state.recElapsedSec += 1;
          const tEl = $("#recTimer");
          if (tEl) tEl.textContent = fmtTime(state.recElapsedSec);
        }
      }, 1000);

      // Transcrição ao vivo em blocos de 20s (gera arquivo WebM independente por bloco)
      if (live) {
        startLiveChunkCycle(r.id, stream, mime, liveModel);
      }

      updateRecUI(true);
      toast("Gravação iniciada!", "ok");
    } catch (err) {
      state.recording = false;
      releaseStreams();
      toast("Não foi possível acessar o microfone/áudio: " + err.message, "err");
    } finally {
      state.starting = false;
    }
  }

  function releaseStreams() {
    state.mediaStream?.getTracks().forEach(t => t.stop());
    (state.extraStreams || []).forEach(s => s.getTracks().forEach(t => t.stop()));
    state.mixCtx?.close();
    state.audioCtx?.close();
    state.mixCtx = state.audioCtx = null;
  }

  window.addEventListener("beforeunload", event => {
    if (state.recording || state.saving || state.drafts.size) {
      event.preventDefault();
      event.returnValue = "";
    }
  });

  function startLiveChunkCycle(reuniaoId, stream, mime, liveModel) {
    const recordOneBlock = () => {
      if (!state.recording || state.paused) return;
      const offsetAtStart = state.recElapsedSec;
      const parts = [];
      const rec = new MediaRecorder(stream, { mimeType: mime });
      state.liveRecorder = rec;
      rec.ondataavailable = (ev) => { if (ev.data && ev.data.size > 0) parts.push(ev.data); };
      // Cada bloco é independente. Abrir o próximo antes de esperar a IA evita lacunas.
      let done;
      const job = new Promise(resolve => { done = resolve; });
      state.liveJobs.add(job);
      const send = async () => {
        if (!parts.length) return;
        const blob = new Blob(parts, { type: mime });
        if (blob.size < 1200) return;
        const fd = new FormData();
        fd.append("file", blob, "chunk.webm");
        fd.append("offset_seconds", String(offsetAtStart));
        fd.append("whisper_model", liveModel);
        try {
          const res = await api(`/api/reunioes/${reuniaoId}/chunk`, { method: "POST", body: fd });
          if (res.segmentos_novos?.length && state.currentReuniao?.id === reuniaoId) {
            const refreshed = await api(`/api/reunioes/${reuniaoId}`);
            state.currentReuniao = refreshed;
            if (state.currentSubtab === "transcricao") {
              renderTranscricaoSubtab($("#subtabContent"), refreshed);
              const tabBtn = $("#meetingSubtabs button[data-sub='transcricao']");
              if (tabBtn) tabBtn.textContent = `1. Transcrição (${refreshed.segmentos.length})`;
            }
          }
        } catch (err) {
          toast("Prévia incompleta. Transcreva o áudio completo ao terminar.", "err");
        }
      };
      rec.onstop = () => {
        clearTimeout(rec.timer);
        if (state.liveRecorder === rec && state.recording && !state.paused) recordOneBlock();
        send().finally(() => { state.liveJobs.delete(job); done(); });
      };
      rec.start();
      rec.timer = setTimeout(() => {
        if (rec.state === "recording") rec.stop();
      }, 20000);
    };
    state.nextBlock = recordOneBlock;
    recordOneBlock();
  }

  function togglePauseRecording() {
    if (!state.fullRecorder) return;
    if (state.paused) {
      state.fullRecorder.resume();
      state.paused = false;
      state.nextBlock?.();
      $("#btnRecPause").textContent = "Pausar";
      toast("Gravação retomada.");
    } else {
      state.fullRecorder.pause();
      state.paused = true;
      if (state.liveRecorder?.state === "recording") state.liveRecorder.stop();
      $("#btnRecPause").textContent = "Retomar";
      toast("Gravação pausada.");
    }
  }

  async function stopRecording() {
    if (!state.recording || !state.fullRecorder) return;
    const r = { id: state.recordingId };
    state.saving = true;
    state.recording = false;
    state.paused = false;
    clearInterval(state.timerInterval);
    state.nextBlock = null;
    if (state.liveRecorder && state.liveRecorder.state === "recording") {
      try { state.liveRecorder.stop(); } catch {}
    }
    if (state.waveRaf) cancelAnimationFrame(state.waveRaf);

    const blobPromise = new Promise((resolve) => {
      state.fullRecorder.onstop = () => {
        const blob = new Blob(state.fullChunks, { type: "audio/webm" });
        resolve(blob);
      };
    });

    state.fullRecorder.stop();
    releaseStreams();
    $("#btnRecStop").disabled = true;
    $("#btnRecPause").disabled = true;
    toast("Finalizando a transcrição ao vivo e salvando...");
    const blob = await blobPromise;
    // A gravação integral tem prioridade se o computador atrasar na prévia.
    const jobs = [...state.liveJobs];
    if (jobs.length) await Promise.race([Promise.all(jobs), new Promise(resolve => setTimeout(resolve, 15000))]);

    const fd = new FormData();
    fd.append("file", blob, `reuniao_${r.id}_${Date.now()}.webm`);
    try {
      state.currentReuniao = await api(`/api/reunioes/${r.id}/audio`, { method: "POST", body: fd });
      state.saving = false;
      toast("Gravação salva com SHA-256! Você pode revisar a transcrição ou rodar a transcrição completa.", "ok");
      renderMeetingDetail();
      loadReunioes(r.id);
    } catch (err) {
      const link = document.createElement("a");
      link.href = URL.createObjectURL(blob);
      link.download = `recuperacao-reuniao-${r.id}.webm`;
      link.click();
      setTimeout(() => URL.revokeObjectURL(link.href), 60000);
      toast("Falha ao salvar. Confira a cópia baixada. " + err.message, "err");
      renderMeetingDetail();
    } finally {
      state.saving = false;
      state.fullChunks = [];
    }
  }

  function updateRecUI(isRec) {
    const box = $("#recBox");
    if (!box) return;
    box.classList.toggle("recording", isRec);
    $("#audioUploadInput").disabled = isRec;
    $("#whisperModelSelect").disabled = $("#chkLiveTranscribe").disabled = isRec;
    $("#btnRecMic").disabled = isRec;
    $("#btnRecScreen").disabled = isRec;
    $("#btnRecPause").hidden = !isRec;
    $("#btnRecStop").hidden = !isRec;
  }

  function setupWaveform(stream) {
    try {
      const canvas = $("#waveCanvas");
      if (!canvas) return;
      const ctx2d = canvas.getContext("2d");
      const audioCtx = state.audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      const src = audioCtx.createMediaStreamSource(stream);
      const analyser = audioCtx.createAnalyser();
      analyser.fftSize = 256;
      src.connect(analyser);
      const data = new Uint8Array(analyser.frequencyBinCount);

      const draw = () => {
        if (!state.recording) return;
        state.waveRaf = requestAnimationFrame(draw);
        analyser.getByteTimeDomainData(data);
        ctx2d.fillStyle = "#EEF3FA";
        ctx2d.fillRect(0, 0, canvas.width, canvas.height);
        ctx2d.lineWidth = 2;
        ctx2d.strokeStyle = state.paused ? "#7C889E" : "#1F4494";
        ctx2d.beginPath();
        const slice = canvas.width / data.length;
        let x = 0;
        for (let i = 0; i < data.length; i++) {
          const y = (data[i] / 128.0) * (canvas.height / 2);
          if (i === 0) ctx2d.moveTo(x, y);
          else ctx2d.lineTo(x, y);
          x += slice;
        }
        ctx2d.lineTo(canvas.width, canvas.height / 2);
        ctx2d.stroke();
      };
      draw();
    } catch {}
  }

  // ==================== ATAS DE REFERÊNCIA ====================
  async function loadAtasRef() {
    try {
      state.atasRef = await api("/api/atas-referencia");
      const body = $("#atasRefBody");
      if (!state.atasRef.length) {
        body.innerHTML = `<tr><td colspan="6" class="muted">Nenhuma ata cadastrada.</td></tr>`;
        return;
      }
      body.innerHTML = state.atasRef.map(a => `
        <tr>
          <td>
            <b>${esc(a.titulo)}</b>
            ${a.eh_exemplo ? '<span class="badge exemplo">Exemplo</span>' : ""}
            <div class="muted">${esc(a.numero_ata || "")}</div>
          </td>
          <td>${esc(a.setor)}</td>
          <td>${esc(a.data_reuniao || "-")}</td>
          <td><span class="badge ${esc(a.nivel_acesso)}">${esc(a.nivel_acesso)}</span></td>
          <td>${esc(a.arquivo_original || "Texto colado")}</td>
          <td>
            <div class="row-gap">
              <button class="btn sm" data-view-ref="${a.id}">Ver</button>
              <button class="btn sm danger" data-del-ref="${a.id}">Excluir</button>
            </div>
          </td>
        </tr>
      `).join("");

      $$("[data-view-ref]").forEach(b => {
        b.addEventListener("click", () => {
          const item = state.atasRef.find(x => x.id === Number(b.dataset.viewRef));
          if (!item) return;
          $("#viewAtaTitle").textContent = item.titulo;
          $("#viewAtaContent").textContent = item.conteudo;
          openModal("modalViewAta");
        });
      });

      $$("[data-del-ref]").forEach(b => {
        b.addEventListener("click", async () => {
          if (!confirm("Remover esta ata de referência?")) return;
          try {
            await api(`/api/atas-referencia/${b.dataset.delRef}`, { method: "DELETE" });
            toast("Ata removida.");
            loadAtasRef();
          } catch (err) {
            toast(err.message, "err");
          }
        });
      });
    } catch (err) {
      toast(err.message, "err");
    }
  }

  // ==================== BUSCA ====================
  async function runSearch() {
    const query = $("#searchInput").value.trim();
    if (!query) return;
    const perfil = $("#searchPerfil").value;
    const usar_ia = $("#searchUseAi").checked;
    const out = $("#searchResults");
    out.innerHTML = `<p class="muted">Pesquisando no acervo...</p>`;

    try {
      const res = await api("/api/busca", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query, perfil, usar_ia, llm_model: selectedLlm() }),
      });

      let html = "";
      if (res.resposta_ia) {
        html += `
          <div class="box-soft" style="margin-bottom:14px;background:${res.resposta_ia.encontrado ? "var(--amt)" : "var(--tint)"};border-color:${res.resposta_ia.encontrado ? "var(--am)" : "var(--line)"}">
            <h4>Resposta do Memória Viva ${res.resposta_ia.meta?.model ? `(${esc(res.resposta_ia.meta.model)})` : ""}</h4>
            <p style="white-space:pre-wrap;font-size:15.5px">${esc(res.resposta_ia.resposta)}</p>
          </div>
        `;
      }

      if (res.fontes?.length) {
        html += `<h4 style="margin-bottom:8px;color:var(--mut)">FONTES ENCONTRADAS (${res.fontes.length})</h4>`;
        html += res.fontes.map((f, idx) => `
          <div class="card" style="padding:12px 14px;margin-bottom:8px">
            <div class="row-between">
              <div>
                <b>[${idx + 1}] ${esc(f.titulo)}</b>
                <span class="badge ${esc(f.nivel_acesso)}">${esc(f.nivel_acesso)}</span>
                <span class="muted"> · ${esc(f.referencia)} ${f.data_reuniao ? `(${esc(f.data_reuniao)})` : ""}</span>
              </div>
              ${f.reuniao_id ? `<button class="btn sm pri" data-open-res="${f.reuniao_id}" data-open-sec="${f.inicio ?? ""}">Abrir na reunião</button>` : ""}
            </div>
            <p class="muted" style="margin-top:6px;color:var(--ink)">${esc(f.texto)}</p>
          </div>
        `).join("");
      } else {
        html += `<p class="muted">Nenhum documento encontrado para este perfil de acesso.</p>`;
      }

      out.innerHTML = html;
      $$("[data-open-res]", out).forEach(btn => {
        btn.addEventListener("click", () => {
          const rid = Number(btn.dataset.openRes);
          const sec = btn.dataset.openSec !== "" ? Number(btn.dataset.openSec) : null;
          state.currentSubtab = sec !== null ? "transcricao" : "ata";
          switchTab("reunioes");
          selectReuniao(rid, sec);
        });
      });
    } catch (err) {
      out.innerHTML = `<p style="color:var(--rd)">${esc(err.message)}</p>`;
    }
  }

  // ==================== AUDITORIA ====================
  async function loadAuditoria() {
    try {
      const rows = await api("/api/auditoria");
      $("#auditBody").innerHTML = rows.map(a => `
        <tr>
          <td class="mono">${esc(a.criado_em)}</td>
          <td><b>${esc(a.acao)}</b></td>
          <td>${esc(a.usuario)}</td>
          <td><span class="badge ${esc(a.perfil)}">${esc(a.perfil)}</span></td>
          <td>${esc(a.detalhes)}</td>
        </tr>
      `).join("") || `<tr><td colspan="5" class="muted">Nenhum evento registrado.</td></tr>`;
    } catch (err) {
      toast(err.message, "err");
    }
  }

  // ==================== INICIALIZAÇÃO ====================
  function init() {
    const today = new Date().toISOString().slice(0, 10);
    if ($("#novaDataInput")) $("#novaDataInput").value = today;

    $$("#mainNav button").forEach(b => b.addEventListener("click", () => switchTab(b.dataset.tab)));
    $$("[data-close]").forEach(b => b.addEventListener("click", () => closeModal(b.dataset.close)));

    ["#btnNovaReuniaoTop", "#btnNovaReuniaoSide", "#btnNovaReuniaoEmpty"].forEach(id => {
      $(id)?.addEventListener("click", () => openModal("modalNovaReuniao"));
    });

    $("#formNovaReuniao").addEventListener("submit", async (e) => {
      e.preventDefault();
      const body = Object.fromEntries(new FormData(e.target).entries());
      try {
        const created = await api("/api/reunioes", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(body),
        });
        closeModal("modalNovaReuniao");
        e.target.reset();
        $("#novaDataInput").value = today;
        toast("Reunião criada!", "ok");
        switchTab("reunioes");
        await loadReunioes(created.id);
      } catch (err) {
        toast(err.message, "err");
      }
    });

    $("#btnOpenUploadAta").addEventListener("click", () => openModal("modalUploadAta"));
    $("#btnOpenPasteAta").addEventListener("click", () => openModal("modalPasteAta"));

    $("#formUploadAta").addEventListener("submit", async (e) => {
      e.preventDefault();
      const fd = new FormData(e.target);
      try {
        await api("/api/atas-referencia/upload", { method: "POST", body: fd });
        closeModal("modalUploadAta");
        e.target.reset();
        toast("Ata anterior importada!", "ok");
        loadAtasRef();
      } catch (err) {
        toast(err.message, "err");
      }
    });

    $("#formPasteAta").addEventListener("submit", async (e) => {
      e.preventDefault();
      const body = Object.fromEntries(new FormData(e.target).entries());
      try {
        await api("/api/atas-referencia", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(body),
        });
        closeModal("modalPasteAta");
        e.target.reset();
        toast("Ata de referência salva!", "ok");
        loadAtasRef();
      } catch (err) {
        toast(err.message, "err");
      }
    });

    $("#btnBuscar").addEventListener("click", runSearch);
    $("#searchInput").addEventListener("keydown", (e) => { if (e.key === "Enter") runSearch(); });

    $("#btnRefreshHw").addEventListener("click", loadSystemStatus);
    $("#btnUnloadWhisper").addEventListener("click", async () => {
      await api("/api/system/whisper/unload", { method: "POST" });
      toast("Whisper descarregado da memória/VRAM.", "ok");
      loadSystemStatus();
    });
    $("#btnRefreshAudit").addEventListener("click", loadAuditoria);

    loadSystemStatus();
    loadAtasRef();
    loadReunioes();
  }

  document.addEventListener("DOMContentLoaded", init);
})();
