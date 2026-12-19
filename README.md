# Site WCT Engenharia (www.wct.eng.br)

Situação (18/12/2026): v1 APROVADA pelo Eng. Wernner para publicação no GitHub Pages (repositório WernnerTavares/site-wct). Aguardando criação do repositório e DNS.
Prévia (privada): https://claude.ai/artifact/Pq4azbRxms4863GCMQqunS

## Estrutura
- `fonte/`: gerador do site. Textos e dados em `conteudo.py`; páginas em `build.py`; estilo em `static/css/site.css`; script em `static/js/site.js`.
- `docs/`: site pronto (o que vai para a hospedagem). Não editar à mão: rode o gerador.

Páginas: início, /pericias-e-laudos/, /consultoria-condominial/, /projetos-estruturais/, /fiscalizacao-de-obras/, /sobre/, /contato/, 404 e o cartão digital /cartao/.
Inclui sitemap.xml, robots.txt, CNAME (www.wct.eng.br), dados estruturados (schema.org), imagem de compartilhamento (assets/img/og-wct.png),
ícones e o logo da assinatura de e-mail em assets/email/ (endereço final: https://www.wct.eng.br/assets/email/wct_assinatura_logo@2x.png).

## Como atualizar
1. Edite `fonte/conteudo.py` (telefones, e-mail, textos).
2. `cd fonte && python3 build.py` (gera ../docs). Prévia sem servidor: `python3 build.py --previa <pasta>`.
3. Publique a pasta `docs/` (GitHub Pages: branch main, pasta /docs).

## Cartão digital (/cartao/)
Página leve para enviar pelo WhatsApp (www.wct.eng.br/cartao): retrato, nome, cargo e CREA; botão **Salvar na agenda**
(`cartao/wernner-castro-tavares.vcf`, vCard 3.0 com foto, gerado pelo build.py a partir de conteudo.py); WhatsApp DF e GO
com mensagem pronta; e-mail, site, Instagram, serviços; **Enviar cartão** (compartilhar do celular) e **QR code** para mostrar na tela.
Fica fora do sitemap e com `noindex` (é um cartão, não uma página de conteúdo). Ao colar o link no WhatsApp aparece a arte `assets/img/og-cartao.png`.
- Mudou telefone ou e-mail: edite conteudo.py e rode build.py (página e .vcf se atualizam juntos).
- Mudou o retrato, o endereço do cartão ou a arte do link: `python3 fonte/cartao_extras.py` (requer Pillow, segno e Playwright) e depois build.py.
- Imagem vertical do cartão (1080 x 1350) para enviar como foto: `python3 fonte/cartao_extras.py --imagem <arquivo.png>`.

## Padrões
- Marca oficial 2026 (marca/logo-oficial-2026), cores #BC1924, #414142, #939598 (não usar em texto), #3D1217; fonte Ubuntu (woff2 recortada para português).
- Silhueta de edifícios oficial da papelaria (skyline.py, semente 42), usada como transição entre seções; sobe ao rolar a página (desligada para quem pede menos movimento).
- Formulário de contato com anexos (pedido de 18/12/2026): envia para o Google Drive e o e-mail da WCT por um Google Apps Script (ver formulario/LEIA-ME.md). Enquanto 'form_url' estiver vazio em conteudo.py, o formulário abre o WhatsApp (Goiânia -> 62; demais -> 61). O site não usa cookies; aviso de privacidade na página de contato.
- IBAPE fora de todos os materiais: os cursos feitos no IBAPE aparecem sem o nome do instituto.

## Verificação (18/12/2026)
Lighthouse (celular, servidor local): desempenho 98, acessibilidade 100, boas práticas 100, SEO 100. Sem rolagem lateral em 390 px.

## Hospedagem (proposta)
GitHub Pages: grátis, HTTPS automático, domínio próprio. Exige repositório público na conta gratuita.
DNS no Registro.br (após aprovação): A de wct.eng.br para 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153;
CNAME de www para <usuario>.github.io; TXT de verificação do domínio no GitHub.
Alternativa: Cloudflare Pages (grátis, repositório pode ser privado; exige conta Cloudflare e troca dos servidores DNS).
Descartadas: Wix grátis (não aceita domínio próprio); Vercel Hobby (uso pessoal e não comercial).
