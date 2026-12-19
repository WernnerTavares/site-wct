"""Dados e textos do site da WCT Engenharia.
Edite aqui telefones, e-mail e textos; depois rode `python3 build.py`.
"""

SITE = 'https://www.wct.eng.br'

D = {
    'empresa': 'WCT Engenharia',
    'razao': 'WCT Engenharia Ltda.',
    'cnpj': '69.746.155/0001-78',
    'resp': 'Wernner Castro Tavares',
    'cargo': 'Engenheiro civil e perito',
    'crea': 'CREA-DF 23.896/D · Visto CREA-GO',
    'email': 'wernner.tavares@gmail.com',
    'instagram': 'wct_engenharia',
    'local': 'Goiânia (GO) · Brasília (DF)',
    'descritor': 'Perícias · Laudos · Consultoria condominial',
    # Frase da equipe (pedido do Eng. Wernner, 19/12/2026). Usada no site e no cartão digital.
    'equipe': 'Equipe multidisciplinar para obras e reformas',
    # URL do app da Web do Google Apps Script que recebe o formulário com anexos
    # (ver ../formulario/LEIA-ME.md). Vazio = o formulário abre o WhatsApp, sem anexos.
    'form_url': 'https://script.google.com/macros/s/AKfycbz0Aarv4PZfgYdeKXV8-juSOKLZkaQTGgwdHCsjFSaCo1xtC1IQ3H3kyUalIKpJiT_U/exec',
    'zap': {
        'DF': {'texto': '(61) 98177-8172', 'num': '5561981778172', 'rotulo': 'Brasília (DF)'},
        'GO': {'texto': '(62) 99342-3774', 'num': '5562993423774', 'rotulo': 'Goiânia (GO)'},
    },
}

# Navegação principal: (rótulo, slug)
NAV = [
    ('Perícias e laudos', 'pericias-e-laudos'),
    ('Consultoria condominial', 'consultoria-condominial'),
    ('Obras e reformas', 'obras-e-reformas'),
    ('Projetos', 'projetos-estruturais'),
    ('Fiscalização', 'fiscalizacao-de-obras'),
    ('Sobre', 'sobre'),
]

PUBLICOS = [
    ('Síndicos e administradoras',
     'Inspeção, manutenção e obras do condomínio com orientação técnica e documentação que dá segurança às decisões do síndico.'),
    ('Proprietários',
     'Trinca, infiltração, obra vizinha ou compra de imóvel: diagnóstico claro, em linguagem acessível, e laudo que serve como prova.'),
    ('Advogados',
     'Assistência técnica em perícias judiciais e laudos fundamentados para instruir processos, notificações e acordos.'),
]

ETAPAS = [
    ('Conversa inicial', 'Você descreve o problema e o objetivo: manutenção, acordo, processo ou compra. O escopo, o prazo e o valor seguem em proposta.'),
    ('Vistoria', 'O engenheiro responsável vai ao local, examina o problema e registra tudo em fotos e anotações técnicas.'),
    ('Análise', 'As causas são investigadas à luz das normas técnicas aplicáveis e da experiência em projeto de estruturas e fundações.'),
    ('Laudo', 'Documento conclusivo, com fotos, fundamentação e recomendações, explicado em linguagem que síndicos e proprietários entendem.'),
]

CREDENCIAIS = [
    'Engenheiro civil formado pela Universidade de Brasília (UnB)',
    'Pós-graduado em Auditoria, Avaliação, Patologia e Perícia em Arquitetura e Engenharia (FATEC-PR)',
    'Registro no CREA-DF 23.896/D, com visto no CREA-GO',
    'Inscrito no Cadastro Nacional de Peritos (CNP 024.126)',
]

CURSOS = [
    'Gestão da Manutenção e Reformas em Condomínios',
    'Patologia das Edificações (SENGE)',
    'Patologias (UnB e Infrasolo Engenharia)',
    'Perícia Judicial: Manual de Perícia (Rui Juliano Perícias)',
    'Perícia Judicial e Elaboração de Laudos: Teoria e Prática',
    'Avaliação de Imóveis Urbanos: Metodologias e Normas Técnicas',
    'Arbitragem (OAB/DF)',
    'Master em Fundações (FSC Treinamentos em Engenharia Civil)',
    'Master em Impermeabilização (ML Cursos e Treinamentos)',
    'Proteção Contra Incêndio e Sistema Hidráulico nas Edificações (RTG)',
    'Eberick V9, projeto estrutural (KadPro)',
]

# Páginas de serviço
SERVICOS = [
    {
        'slug': 'pericias-e-laudos',
        'nav': 'Perícias e laudos',
        'papel': 'Carro-chefe',
        'kicker': 'Perícias e laudos',
        'h1': 'Perícias e laudos técnicos de engenharia',
        'title': 'Perícias e laudos de engenharia em Goiânia e Brasília',
        'desc': 'Perícia judicial e extrajudicial, assistência técnica, laudos de patologias, vistoria cautelar e avaliação de imóveis em Goiânia e Brasília, com engenheiro civil perito.',
        'lead': 'Perícias judiciais e extrajudiciais, assistência técnica e laudos para condomínios, proprietários e advogados, conduzidos e assinados pelo engenheiro responsável.',
        'resumo': 'Perícia judicial e extrajudicial, assistência técnica, laudos de patologias, vistoria cautelar e avaliação de imóveis.',
        'itens': [
            ('Perícia judicial e extrajudicial', 'Análise técnica de danos, falhas e não conformidades em edificações, para processos, acordos e negociações.'),
            ('Assistência técnica pericial', 'Acompanhamento da perícia judicial ao lado do advogado e da parte: quesitos, diligências e parecer técnico sobre o laudo do perito.'),
            ('Laudos de patologias', 'Diagnóstico de trincas, fissuras, infiltrações, umidade e descolamentos, com a causa provável e as recomendações de reparo.'),
            ('Vistoria cautelar de vizinhança', 'Registro do estado dos imóveis vizinhos antes de uma obra, para prevenir e esclarecer disputas sobre danos.'),
            ('Vistoria de imóveis locados', 'Análise do estado do imóvel na entrada e na saída do inquilino e revisão de laudos de vistoria de locação.'),
            ('Laudos de estabilidade e segurança', 'Avaliação das condições de estabilidade e segurança de estruturas e elementos construtivos.'),
            ('Avaliação de imóveis', 'Determinação do valor de mercado de imóveis urbanos, com metodologia e fundamentação técnicas.'),
            ('Arbitragem', 'Atuação técnica em procedimentos de arbitragem que envolvem questões de engenharia civil.'),
        ],
        'quando': [
            'Surgiram trincas, infiltrações ou outros danos e é preciso saber a causa e o responsável.',
            'Uma obra vizinha vai começar ou já causou danos ao imóvel.',
            'Há um processo judicial e a parte precisa de assistente técnico.',
            'O imóvel foi entregue com defeitos ou em desacordo com o contrato.',
            'É preciso conhecer o valor de mercado de um imóvel.',
        ],
        'normas': [
            ('ABNT NBR 13752', 'Perícias de engenharia na construção civil'),
            ('ABNT NBR 14653', 'Avaliação de bens'),
            ('ABNT NBR 16747', 'Inspeção predial'),
            ('Código de Processo Civil', 'Prova pericial (arts. 464 a 480)'),
        ],
        'faq': [
            ('Qual a diferença entre perito e assistente técnico?',
             'O perito judicial é nomeado pelo juiz e atua de forma imparcial. O assistente técnico é indicado por uma das partes para acompanhar a perícia, apresentar quesitos e emitir parecer sobre o laudo do perito.'),
            ('Um laudo particular pode ser usado em processo?',
             'Sim, como documento técnico de apoio. Ele não substitui a perícia determinada pelo juiz, mas ajuda a fundamentar pedidos, notificações e acordos.'),
            ('O que separar para a vistoria?',
             'Projetos e plantas, fotos antigas, contratos, notificações e o histórico do problema, se houver. Tudo isso ajuda a chegar à causa com mais segurança.'),
        ],
    },
    {
        'slug': 'consultoria-condominial',
        'nav': 'Consultoria condominial',
        'papel': 'Carro-chefe',
        'kicker': 'Consultoria condominial',
        'h1': 'Consultoria de engenharia para condomínios',
        'title': 'Consultoria condominial e inspeção predial em Goiânia e Brasília',
        'desc': 'Inspeção predial, plano de manutenção, análise de reformas e acompanhamento de obras para condomínios em Goiânia e Brasília, com engenheiro civil responsável.',
        'lead': 'Apoio técnico ao síndico na inspeção, na manutenção e nas obras do condomínio, com documentação que dá segurança às decisões.',
        'resumo': 'Inspeção predial, plano de manutenção, análise de reformas, acompanhamento de obras e execução de reparos.',
        'itens': [
            ('Inspeção predial', 'Avaliação do estado de conservação das áreas comuns, dos sistemas e dos elementos construtivos, com as anomalias classificadas por prioridade.'),
            ('Plano de manutenção', 'Programa de manutenção preventiva com periodicidade, responsáveis e registros, para preservar o edifício e evitar gastos com correções.'),
            ('Reformas nas unidades e áreas comuns', 'Análise dos planos de reforma apresentados pelos condôminos e orientação ao síndico sobre o que pode ser executado com segurança.'),
            ('Assessoria técnica ao síndico', 'Pareceres sobre problemas construtivos e análise técnica de propostas de serviços e obras.'),
            ('Acompanhamento de obras', 'Verificação da execução conforme projeto e normas, com relatórios periódicos ao síndico.'),
            ('Reformas e manutenções', 'Execução de reparos e reformas com equipe multidisciplinar e responsabilidade técnica do engenheiro.'),
        ],
        'quando': [
            'O condomínio não sabe ao certo o estado da fachada, da cobertura ou da estrutura.',
            'Falta um plano de manutenção, ou o atual não é seguido.',
            'Um condômino quer reformar a unidade e o síndico precisa avaliar o plano.',
            'O condomínio vai contratar uma obra e quer apoio técnico na escolha e no acompanhamento.',
            'Apareceram infiltrações, trincas ou desplacamentos nas áreas comuns.',
        ],
        'normas': [
            ('ABNT NBR 16747', 'Inspeção predial'),
            ('ABNT NBR 5674', 'Manutenção de edificações'),
            ('ABNT NBR 16280', 'Reforma em edificações'),
            ('ABNT NBR 14037', 'Manual de uso, operação e manutenção'),
        ],
        'faq': [
            ('O que a inspeção predial entrega ao síndico?',
             'Um laudo com o estado de conservação do edifício, as anomalias encontradas, a classificação por prioridade e as recomendações. Ele serve de base para o plano de manutenção e para o orçamento do condomínio.'),
            ('Por que o síndico deve analisar as reformas das unidades?',
             'A NBR 16280 prevê que reformas em edificações sigam um plano com responsável técnico, avaliado antes do início da obra. A análise protege a estrutura, os sistemas comuns e o próprio síndico.'),
        ],
    },
    {
        'slug': 'obras-e-reformas',
        'nav': 'Obras e reformas',
        'papel': 'Execução',
        'kicker': 'Obras e reformas',
        'h1': 'Obras, reformas e manutenção predial',
        'title': 'Obras, reformas e manutenção predial em Goiânia e Brasília',
        'desc': 'Execução de obras, reformas e manutenção predial em Goiânia e Brasília, com equipe multidisciplinar coordenada pelo engenheiro civil responsável.',
        'lead': 'Execução de obras, reformas e manutenções com equipe multidisciplinar, coordenada e acompanhada pelo engenheiro responsável.',
        'resumo': 'Execução de obras, reformas e manutenções com equipe multidisciplinar e responsabilidade técnica do engenheiro.',
        'itens': [
            ('Reformas', 'Reformas residenciais, comerciais e de áreas comuns de condomínios, do planejamento à entrega.'),
            ('Manutenção predial', 'Manutenções corretivas e preventivas, inclusive as previstas no plano de manutenção do condomínio.'),
            ('Correção de anomalias', 'Reparo de trincas, infiltrações e outras anomalias apontadas em inspeções e laudos, com o método indicado para cada causa.'),
            ('Obras', 'Construções e ampliações executadas conforme o projeto, com acompanhamento técnico em todas as etapas.'),
            ('Equipe multidisciplinar', 'Profissionais de diferentes áreas da construção, coordenados pelo engenheiro responsável.'),
            ('Responsabilidade técnica', 'O engenheiro civil responde tecnicamente pelo serviço, do orçamento à entrega.'),
        ],
        'quando': [
            'Uma inspeção ou um laudo apontou reparos e é preciso executá-los com segurança.',
            'O imóvel precisa de reforma e você quer um engenheiro responsável pela obra.',
            'O condomínio precisa executar as manutenções do seu plano.',
            'Há uma construção ou ampliação a executar conforme o projeto.',
        ],
        'normas': [
            ('ABNT NBR 16280', 'Reforma em edificações'),
            ('ABNT NBR 5674', 'Manutenção de edificações'),
        ],
        'cta': ('Precisa de uma obra ou reforma?', 'Conte o que precisa ser feito. Quem responde é o próprio engenheiro responsável.'),
        'destaque': ('Engenheiro à frente da obra',
                     'A equipe trabalha sob a coordenação do engenheiro civil responsável, que acompanha a execução e responde tecnicamente pelo serviço.'),
    },
    {
        'slug': 'projetos-estruturais',
        'nav': 'Projetos',
        'papel': 'Apoio técnico',
        'kicker': 'Projetos',
        'h1': 'Projetos estruturais e de fundações',
        'title': 'Projeto estrutural e de fundações em Goiânia e Brasília',
        'desc': 'Projeto estrutural em concreto armado e projeto de fundações em Goiânia e Brasília, conforme as normas técnicas, com engenheiro civil responsável.',
        'lead': 'Projetos de estruturas em concreto armado e de fundações para construções e ampliações, elaborados conforme as normas técnicas vigentes.',
        'resumo': 'Projeto estrutural em concreto armado e projeto de fundações.',
        'itens': [
            ('Projeto estrutural em concreto armado', 'Concepção, dimensionamento e detalhamento da estrutura, com foco em segurança, durabilidade e economia na execução.'),
            ('Projeto de fundações', 'Escolha do tipo de fundação e dimensionamento com base nas sondagens do terreno e nas cargas da estrutura.'),
            ('Outras estruturas', 'Estruturas em outros materiais são desenvolvidas com parceiros especializados.'),
        ],
        'destaque': ('A base técnica dos diagnósticos',
                     'Quem dimensiona estruturas e fundações reconhece quando uma trinca indica um problema estrutural e quando é só um defeito de acabamento. Essa visão de projetista orienta cada perícia e cada laudo da WCT.'),
        'normas': [
            ('ABNT NBR 6118', 'Projeto de estruturas de concreto'),
            ('ABNT NBR 6122', 'Projeto e execução de fundações'),
            ('ABNT NBR 6120', 'Ações para o cálculo de estruturas'),
        ],
    },
    {
        'slug': 'fiscalizacao-de-obras',
        'nav': 'Fiscalização',
        'papel': 'Experiência',
        'kicker': 'Fiscalização de obras',
        'h1': 'Fiscalização e acompanhamento de obras',
        'title': 'Fiscalização e acompanhamento de obras em Goiânia e Brasília',
        'desc': 'Fiscalização e acompanhamento técnico de obras e reformas em Goiânia e Brasília, com experiência em obras públicas de segurança viária para a GOINFRA.',
        'lead': 'Acompanhamento técnico de obras e reformas para que a execução siga o projeto, as normas e o contrato.',
        'resumo': 'Acompanhamento técnico de obras e reformas, com experiência em obras públicas para a GOINFRA.',
        'itens': [
            ('Acompanhamento da execução', 'Visitas técnicas para verificar se materiais e serviços seguem o projeto, as normas e o contrato.'),
            ('Relatórios periódicos', 'Registro do andamento da obra, com fotos, pendências e recomendações ao contratante.'),
            ('Apoio na medição e no recebimento', 'Conferência dos serviços executados antes do pagamento e do recebimento da obra.'),
        ],
        'destaque': ('Experiência em obras públicas',
                     'A WCT atua na fiscalização de obras de segurança viária para a GOINFRA (Agência Goiana de Infraestrutura e Transportes), por meio do consórcio contratante.'),
        'normas': [],
    },
]
