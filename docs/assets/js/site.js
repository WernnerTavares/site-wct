/* WCT Engenharia: menu e formulário de contato */
{
  const btn = document.querySelector('.burger');
  const menu = document.getElementById('menu');
  if (btn && menu) {
    btn.addEventListener('click', () => {
      const open = menu.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && menu.classList.contains('open')) {
        menu.classList.remove('open');
        btn.setAttribute('aria-expanded', 'false');
        btn.focus();
      }
    });
  }

  // Formulário. Com o endereço do Google Apps Script (data-endpoint): envia a mensagem e os anexos
  // para o Drive e o e-mail da WCT. Sem endereço: monta a mensagem e abre o WhatsApp (sem anexos).
  const form = document.getElementById('form-contato');
  if (form) {
    const endpoint = form.dataset.endpoint;
    const demo = form.dataset.demo === '1';
    const comAnexos = Boolean(endpoint) || demo;
    const $ = id => document.getElementById(id);
    const status = $('form-ok');
    const send = $('f-enviar');
    const fileInput = $('f-arq');
    const lista = $('f-lista');
    const MAX_FILES = 5, MAX_BYTES = 15 * 1024 * 1024;
    const v = id => ($(id).value || '').trim();
    const kb = n => n < 1048576 ? Math.max(1, Math.round(n / 1024)) + ' KB' : (n / 1048576).toFixed(1).replace('.', ',') + ' MB';

    if (comAnexos) $('f-anexos').hidden = false;
    else send.textContent = 'Enviar pelo WhatsApp';

    const show = (parts, err) => {
      status.textContent = '';
      status.append(...parts);
      status.classList.add('on');
      status.classList.toggle('err', Boolean(err));
    };
    const zapLink = (num, txt) => 'https://wa.me/' + num + '?text=' + encodeURIComponent(txt);
    const numero = () => v('f-cidade').startsWith('Goiânia') ? form.dataset.go : form.dataset.df;
    const opt = (val, label) => val ? label + val : null;
    const texto = () => [
      'Olá! Vim pelo site da WCT Engenharia.',
      'Nome: ' + v('f-nome'),
      opt(v('f-tel'), 'Telefone: '),
      opt(v('f-email'), 'E-mail: '),
      opt(v('f-perfil'), 'Sou: '),
      opt(v('f-assunto'), 'Assunto: '),
      opt(v('f-cidade'), 'Local do imóvel: '),
      '',
      v('f-msg'),
    ].filter(l => l !== null).join('\n');

    // "Prefiro o WhatsApp" leva o número certo e o texto já digitado
    const zapBtn = $('f-zap');
    form.addEventListener('input', () => { zapBtn.href = zapLink(numero(), texto()); });

    const info = $('f-info');
    if (fileInput) fileInput.addEventListener('change', () => {
      const n = fileInput.files.length;
      info.textContent = n ? n + (n > 1 ? ' arquivos escolhidos' : ' arquivo escolhido') : 'Nenhum arquivo escolhido';
      lista.textContent = '';
      [...fileInput.files].forEach((f, i) => {
        const li = document.createElement('li');
        const a = document.createElement('span');
        const b = document.createElement('span');
        a.textContent = f.name;
        b.textContent = i < MAX_FILES ? kb(f.size) : 'fora do limite de 5';
        li.append(a, b);
        lista.append(li);
      });
    });

    // reduz fotos grandes (até 2000 px, JPEG) para o envio ficar rápido no celular
    const prepara = async f => {
      if (/^image\/(jpeg|png|webp|heic|heif)$/i.test(f.type) && f.size > 700 * 1024 && 'createImageBitmap' in window) {
        try {
          const bmp = await createImageBitmap(f);
          const k = Math.min(1, 2000 / Math.max(bmp.width, bmp.height));
          const cv = document.createElement('canvas');
          cv.width = Math.round(bmp.width * k);
          cv.height = Math.round(bmp.height * k);
          cv.getContext('2d').drawImage(bmp, 0, 0, cv.width, cv.height);
          const blob = await new Promise(r => cv.toBlob(r, 'image/jpeg', 0.82));
          if (blob && blob.size < f.size) return { nome: f.name.replace(/\.[^.]+$/, '') + '.jpg', tipo: 'image/jpeg', blob };
        } catch (err) { /* segue com o arquivo original */ }
      }
      return { nome: f.name, tipo: f.type || 'application/octet-stream', blob: f };
    };
    const base64 = blob => new Promise((ok, no) => {
      const r = new FileReader();
      r.onload = () => ok(String(r.result).split(',')[1] || '');
      r.onerror = no;
      r.readAsDataURL(blob);
    });
    const linkZap = label => {
      const a = document.createElement('a');
      a.href = zapLink(numero(), texto());
      a.textContent = label;
      a.rel = 'noopener';
      return a;
    };

    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (!form.reportValidity()) return;

      if (!comAnexos) {
        show(['Mensagem pronta. Se o WhatsApp não abriu, ', linkZap('abra por aqui'), '.']);
        window.location.href = zapLink(numero(), texto());
        return;
      }
      if (!v('f-tel') && !v('f-email')) {
        show(['Informe um WhatsApp/telefone ou um e-mail para o retorno.'], true);
        $('f-tel').focus();
        return;
      }
      const files = fileInput ? [...fileInput.files].slice(0, MAX_FILES) : [];
      const rotulo = send.textContent;
      send.disabled = true;
      send.textContent = files.length ? 'Preparando anexos…' : 'Enviando…';
      try {
        const prontos = await Promise.all(files.map(prepara));
        const total = prontos.reduce((s, p) => s + p.blob.size, 0);
        if (total > MAX_BYTES) {
          show(['Os anexos somam ' + kb(total) + ', acima de 15 MB. Envie menos arquivos e mande o restante pelo WhatsApp.'], true);
          return;
        }
        if (demo) {
          show(['Prévia: a mensagem e ' + prontos.length + ' anexo(s) (' + kb(total) + ') iriam para o e-mail e o Google Drive da WCT. O envio real só funciona no site publicado.']);
          return;
        }
        send.textContent = 'Enviando…';
        const arquivos = await Promise.all(prontos.map(async p => ({ nome: p.nome, tipo: p.tipo, dados: await base64(p.blob) })));
        const payload = {
          nome: v('f-nome'), telefone: v('f-tel'), email: v('f-email'), perfil: v('f-perfil'),
          cidade: v('f-cidade'), assunto: v('f-assunto'), mensagem: v('f-msg'), site: v('f-site'), arquivos,
        };
        // corpo em texto simples: o Apps Script aceita sem pré-verificação de CORS
        const res = await fetch(endpoint, { method: 'POST', body: JSON.stringify(payload) });
        const out = await res.json();
        if (!out.ok) throw new Error(out.erro || 'falha');
        form.reset();
        lista.textContent = '';
        info.textContent = 'Nenhum arquivo escolhido';
        show(['Mensagem enviada. O engenheiro responde pelo telefone ou e-mail informado.']);
      } catch (err) {
        show(['Não foi possível enviar agora. Tente de novo ou ', linkZap('envie pelo WhatsApp'), ' e anexe os arquivos na conversa.'], true);
      } finally {
        send.disabled = false;
        send.textContent = rotulo;
      }
    });
  }
}
