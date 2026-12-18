# Formulário de contato com anexos (Google Apps Script)

O site é estático (GitHub Pages) e não tem servidor. O formulário envia a mensagem e os anexos para um
pequeno programa no Google da própria WCT (Apps Script), que:
- cria a pasta "Site WCT - Contatos" no Google Drive e, dentro dela, uma pasta por contato (data + nome)
  com os anexos e um mensagem.txt;
- manda um e-mail de aviso para wernner.tavares@gmail.com com os dados, a mensagem e os links dos arquivos
  (responder ao e-mail responde ao cliente, quando ele informa o e-mail).

Custo zero. Limites do formulário: 5 arquivos e 15 MB por envio (fotos são reduzidas no navegador antes do envio).
Sem o endereço configurado, o formulário abre o WhatsApp (sem anexos).

## Instalação (uma vez, uns 5 minutos, no computador)
1. Entre em https://script.google.com com a conta wernner.tavares@gmail.com e clique em "Novo projeto".
2. Apague o texto que aparece, cole todo o conteúdo de Codigo.gs e salve (ícone de disquete).
   Dê o nome "Formulário site WCT" ao projeto (clique em "Projeto sem título").
3. Na barra de cima, escolha a função "autorizar" e clique em "Executar". O Google pede permissão:
   Revisar permissões > escolha a conta > Avançado > "Acessar Formulário site WCT (não seguro)" > Permitir.
   O aviso aparece porque o programa é seu e não passou por verificação do Google; ele só mexe na pasta
   "Site WCT - Contatos" e envia o e-mail de aviso para você.
4. Clique em Implantar > Nova implantação > engrenagem "Selecionar tipo" > App da Web.
   Executar como: Eu. Quem pode acessar: Qualquer pessoa. Clique em Implantar.
5. Copie o "URL do app da Web" (termina em /exec) e mande para o Claude, ou cole em
   site/fonte/conteudo.py, no campo 'form_url', e rode o gerador.

## Para mudar algo depois
Edite o código no script.google.com e use Implantar > Gerenciar implantações > editar (lápis) > Versão: Nova versão.
Assim o endereço /exec continua o mesmo.
