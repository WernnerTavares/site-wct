/**
 * WCT Engenharia: recebe o formulário de contato do site (www.wct.eng.br).
 * Guarda a mensagem e os anexos numa pasta do Google Drive e avisa por e-mail.
 *
 * Instalação (uma vez): script.google.com > Novo projeto > cole este código > Salvar >
 * Implantar > Nova implantação > Tipo: App da Web > Executar como: Eu >
 * Quem pode acessar: Qualquer pessoa > Implantar > autorize > copie o URL do app da Web.
 */
const EMAIL_AVISO = 'wernner.tavares@gmail.com';   // quem recebe o aviso
const PASTA_RAIZ = 'Site WCT - Contatos';          // pasta criada no seu Google Drive
const MAX_ARQUIVOS = 5;
const MAX_BYTES = 15 * 1024 * 1024;                // soma dos anexos (15 MB)
const FUSO = 'America/Sao_Paulo';

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    if (d.site) return resposta({ ok: true });     // campo-isca: robôs preenchem, pessoas não

    const c = {
      nome: limpa(d.nome, 120),
      telefone: limpa(d.telefone, 40),
      email: limpa(d.email, 120),
      perfil: limpa(d.perfil, 60),
      cidade: limpa(d.cidade, 60),
      assunto: limpa(d.assunto, 80),
      mensagem: limpa(d.mensagem, 5000),
    };
    if (!c.nome || !c.mensagem || (!c.telefone && !c.email)) return resposta({ ok: false, erro: 'campos' });

    const quando = Utilities.formatDate(new Date(), FUSO, 'yyyy-MM-dd HH-mm');
    const pasta = pastaRaiz().createFolder(quando + ' - ' + c.nome);

    const anexos = [];
    let total = 0;
    (d.arquivos || []).slice(0, MAX_ARQUIVOS).forEach(function (a) {
      const bytes = Utilities.base64Decode(String(a.dados || ''));
      total += bytes.length;
      if (!bytes.length || total > MAX_BYTES) return;
      const nome = limpa(a.nome, 120).replace(/[\\/:*?"<>|]/g, '_') || 'anexo';
      const f = pasta.createFile(Utilities.newBlob(bytes, String(a.tipo || 'application/octet-stream'), nome));
      anexos.push(nome + ': ' + f.getUrl());
    });

    const texto = [
      'Novo contato pelo site da WCT Engenharia (' + Utilities.formatDate(new Date(), FUSO, 'dd/MM/yyyy HH:mm') + ')',
      '',
      'Nome: ' + c.nome,
      'WhatsApp/telefone: ' + (c.telefone || '-'),
      'E-mail: ' + (c.email || '-'),
      'Perfil: ' + (c.perfil || '-'),
      'Local do imóvel: ' + (c.cidade || '-'),
      'Assunto: ' + (c.assunto || '-'),
      '',
      'Mensagem:',
      c.mensagem,
      '',
      'Anexos (' + anexos.length + '):',
      anexos.length ? anexos.join('\n') : '-',
      '',
      'Pasta no Drive: ' + pasta.getUrl(),
    ].join('\n');
    pasta.createFile('mensagem.txt', texto, MimeType.PLAIN_TEXT);

    const opcoes = { to: EMAIL_AVISO, subject: 'Site WCT: ' + (c.assunto || 'novo contato') + ' - ' + c.nome, body: texto, name: 'Site WCT Engenharia' };
    if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(c.email)) opcoes.replyTo = c.email;
    MailApp.sendEmail(opcoes);

    return resposta({ ok: true, anexos: anexos.length });
  } catch (err) {
    console.error(err);
    return resposta({ ok: false, erro: 'interno' });
  }
}

function doGet() {
  return resposta({ ok: true, servico: 'formulario WCT' });
}

function pastaRaiz() {
  const it = DriveApp.getFoldersByName(PASTA_RAIZ);
  return it.hasNext() ? it.next() : DriveApp.createFolder(PASTA_RAIZ);
}

function limpa(v, max) {
  return String(v == null ? '' : v).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, max);
}

function resposta(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

/** Rode uma vez pelo editor (botão Executar) para autorizar o acesso ao Drive e ao e-mail. */
function autorizar() {
  pastaRaiz();
  MailApp.getRemainingDailyQuota();
}
