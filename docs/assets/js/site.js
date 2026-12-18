/* WCT Engenharia: menu e formulário de contato (sem armazenamento de dados) */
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

  // Formulário: monta a mensagem e abre o WhatsApp (ou o e-mail) já preenchido.
  const form = document.getElementById('form-contato');
  if (form) {
    const nums = { GO: form.dataset.go, DF: form.dataset.df };
    const email = form.dataset.email;
    const sent = document.getElementById('form-ok');
    const go = document.getElementById('form-link');
    const text = () => {
      const v = id => (document.getElementById(id).value || '').trim();
      const linhas = [
        'Olá! Vim pelo site da WCT Engenharia.',
        'Nome: ' + v('f-nome'),
        v('f-perfil') && 'Sou: ' + v('f-perfil'),
        v('f-assunto') && 'Assunto: ' + v('f-assunto'),
        v('f-cidade') && 'Local do imóvel: ' + v('f-cidade'),
        '',
        v('f-msg'),
      ];
      return linhas.filter(l => l !== false && l !== undefined).join('\n');
    };
    const open = url => {
      go.href = url;
      sent.classList.add('on');
      go.focus();
      window.location.href = url;
    };
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const city = document.getElementById('f-cidade').value;
      const num = city.startsWith('Goiânia') ? nums.GO : nums.DF;
      go.textContent = 'Abrir o WhatsApp';
      open('https://wa.me/' + num + '?text=' + encodeURIComponent(text()));
    });
    const mail = document.getElementById('form-email');
    if (mail) mail.addEventListener('click', () => {
      if (!form.reportValidity()) return;
      const subj = 'Contato pelo site: ' + (document.getElementById('f-assunto').value || 'atendimento');
      go.textContent = 'Abrir o e-mail';
      open('mailto:' + email + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(text()));
    });
  }
}
