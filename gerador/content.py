# Conteúdo das páginas de queixas, tratamentos e tecnologias.
# Textos marcados com [briefing] são os "textos sugeridos para publicação" do briefing de 30/11/2026, sem alteração de sentido.

Q_AGENDAR = ('Como agendar a consulta?', 'Pelo WhatsApp. A equipe do Instituto informa os horários disponíveis e as orientações para a consulta.')
Q_CONVENIO = ('O atendimento é por convênio?', 'Não. O atendimento da Dra. Letícia é particular.')
Q_DURACAO = ('Quanto tempo dura a consulta?', 'Aproximadamente 1h30, para que haja tempo de ouvir, examinar e esclarecer as suas dúvidas.')
Q_VALOR = ('Qual é o valor?', 'Os valores são informados pela equipe, pelo WhatsApp. Quando há indicação de procedimento, o orçamento é definido após a avaliação.')
Q_IGUAL = ('O tratamento é o mesmo para todas as pacientes?', 'Não. A conduta é definida após a avaliação, de acordo com a causa da queixa, o histórico e as expectativas de cada paciente.')

AVAL = ['Conversa sobre as queixas, o histórico e as expectativas',
        'Exame realizado com explicação de cada etapa',
        'Alternativas, benefícios esperados, riscos e limitações apresentados antes de qualquer decisão']

NOTA = 'Este conteúdo tem finalidade educativa e não substitui a consulta. Sintomas semelhantes podem ter causas diferentes, e os resultados variam de pessoa para pessoa.'

PILARES = {
    'estetica-e-saude-intima': 'Estética e saúde íntima',
    'mulher-40': 'Mulher 40+',
    'ginecologia': 'Ginecologia',
    'tecnologias': 'Tecnologias',
}

def wa_info(tema):
    return 'Olá! Conheci o site da Dra. Letícia e gostaria de informações sobre %s.' % tema

T = {}

T['cirurgia-intima'] = dict(
    pilar='estetica-e-saude-intima', rotulo='Cirurgia íntima a laser', curto='Cirurgia íntima',
    title='Cirurgia íntima a laser em Lucas do Rio Verde | Dra. Letícia Fernandes',
    desc='Cirurgia íntima a laser com a Dra. Letícia Fernandes, em Lucas do Rio Verde – MT: consulta de cerca de 1h30, planejamento individual e acompanhamento.',
    h1='Cirurgia íntima a laser: cuidado individualizado para o <em>conforto</em> e a <em>autoestima</em>.',
    lead='A cirurgia íntima pode ser indicada para mulheres que apresentam desconforto físico ou incômodo com a aparência da região íntima.',
    foto=('laser.webp', 'Dra. Letícia Fernandes ao lado do equipamento de laser de CO₂, no Instituto', 'center 35%'),
    h2a='Quando a cirurgia <em>pode ser indicada</em>.',
    corpo=['Em uma consulta de aproximadamente 1h30, a Dra. Letícia examina toda a vulva, compreende as queixas e identifica se existe indicação cirúrgica.',
           'A abordagem a laser é planejada considerando as particularidades de cada paciente. O cuidado continua após o procedimento, com acompanhamento e protocolo de recuperação que pode incluir tecnologias complementares, conforme indicação, com foco no conforto e na cicatrização.'],
    gloss=[('Vulva', 'a parte externa da região íntima feminina.')],
    extra=('pioneirismo', 'Pioneirismo e experiência em cirurgia íntima', ['Pioneira na utilização de tecnologias voltadas à saúde íntima feminina em Lucas do Rio Verde, a Dra. Letícia Fernandes tornou-se referência em cirurgia íntima a laser.', 'Com técnica própria e um atendimento humanizado e individualizado, sua abordagem vai além da estética. Cada detalhe é cuidadosamente planejado, desde a primeira consulta até o acompanhamento pós-operatório, com tecnologias que auxiliam no conforto e na recuperação da paciente.']),
    sem_aviso=True,
    h2b='O que faz parte <em>do cuidado</em>.',
    aval=['Avaliação completa da vulva', 'Orientações sobre anestesia e controle da dor', 'Planejamento do pós-operatório', 'Acompanhamento da evolução'],
    nota='Como todo procedimento cirúrgico, a cirurgia íntima tem riscos e contraindicações. Na consulta, a Dra. Letícia explica cada um deles, apresenta as alternativas e conversa sobre o que se pode esperar do resultado, que varia de pessoa para pessoa.',
    tec=[('laser-intimo', 'Laser íntimo', 'Tecnologia utilizada na abordagem cirúrgica do Instituto.', 'laser-b.webp'),
         ('ledterapia', 'LEDterapia', 'Pode integrar o protocolo de recuperação, quando indicada.', 'led.webp')],
    faq=[('Como saber se preciso de cirurgia?', 'A indicação depende da avaliação da aparência, dos sintomas e das expectativas.'),
         ('A cirurgia dói?', 'A equipe planeja anestesia e controle da dor conforme o procedimento.'),
         ('Quanto tempo dura a recuperação?', 'Varia conforme a técnica e a resposta individual; a médica orienta cada etapa.'),
         ('Quando posso voltar às relações?', 'Após avaliação da cicatrização e liberação médica.'),
         ('Como funciona o pós-operatório?', 'Inclui orientações, acompanhamento e recursos complementares quando indicados.'),
         ('Qual o valor?', 'O orçamento é definido após avaliação, de acordo com o planejamento cirúrgico.')],
    wa='Olá! Conheci o site da Dra. Letícia e gostaria de informações sobre a consulta para cirurgia íntima.',
    botao='Agende sua consulta para cirurgia íntima',
    cta=('Agende a sua consulta para <em>cirurgia íntima</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['flacidez-vaginal', 'clareamento-intimo', 'laser-intimo'],
)

T['clareamento-intimo'] = dict(
    pilar='estetica-e-saude-intima', rotulo='Clareamento íntimo', curto='Clareamento íntimo',
    title='Clareamento íntimo em Lucas do Rio Verde | Dra. Letícia Fernandes',
    desc='O escurecimento da região íntima pode ter diferentes causas. Consulta com a Dra. Letícia Fernandes e tratamento definido conforme cada caso.',
    h1='Clareamento <em>íntimo</em>',
    lead='O escurecimento da região íntima pode ter diferentes causas.',
    h2a='Antes do tratamento, <em>entender a causa</em>.',
    corpo=['Durante a consulta, a Dra. Letícia avalia a mancha e define se há indicação de tratamento.',
           'O Instituto trabalha com microagulhamento, peeling e laser, conforme as características da pele e de cada caso.'],
    h2b='Como é <em>a consulta</em>.',
    aval=['Conversa sobre a queixa, o histórico e as expectativas', 'Avaliação da pele e da mancha', 'Definição do recurso mais adequado, quando há indicação de tratamento'],
    tec=[('laser-intimo', 'Laser íntimo', 'Um dos recursos disponíveis, ao lado do microagulhamento e do peeling, conforme cada caso.', 'laser-b.webp')],
    faq=[('O que causa o escurecimento da região íntima?', 'As causas são variadas. Por isso, a avaliação vem antes de qualquer tratamento.'),
         ('Quais tratamentos o Instituto oferece?', 'Microagulhamento, peeling e laser, indicados conforme as características da pele e de cada caso.'),
         ('Quantas sessões são necessárias?', 'O número de sessões depende do recurso indicado e da resposta de cada pele. A Dra. Letícia orienta após a avaliação.'),
         Q_AGENDAR, Q_VALOR],
    wa=wa_info('a consulta para clareamento íntimo'), botao='Agende sua consulta para clareamento íntimo',
    cta=('Agende a sua consulta para <em>clareamento íntimo</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['flacidez-vaginal', 'cirurgia-intima', 'laser-intimo'],
)

T['flacidez-vaginal'] = dict(
    pilar='estetica-e-saude-intima', rotulo='Flacidez vaginal e rejuvenescimento', curto='Flacidez vaginal',
    title='Flacidez vaginal e rejuvenescimento íntimo | Dra. Letícia Fernandes',
    desc='Mudanças na região íntima podem ocorrer ao longo da vida. Consulta com a Dra. Letícia Fernandes, em Lucas do Rio Verde – MT.',
    h1='Flacidez vaginal e <em>rejuvenescimento íntimo</em>',
    lead='Mudanças na região íntima podem ocorrer ao longo da vida, inclusive após gestações ou na menopausa.',
    foto=('flacidez.webp', 'Dra. Letícia Fernandes diante de modelos anatômicos didáticos, no Instituto', 'center 70%'),
    h2a='Mudanças que <em>merecem ser ouvidas</em>.',
    corpo=['A avaliação permite compreender a queixa e discutir opções de cuidado, considerando a função, o conforto e as expectativas da paciente.'],
    extra=('rejuvenescimento', 'Rejuvenescimento íntimo', 'O termo reúne os cuidados voltados às alterações da região íntima ao longo da vida. O ponto de partida é sempre o mesmo: entender o que incomoda e o que a paciente espera do tratamento.'),
    h2b='Como é <em>a consulta</em>.', aval=AVAL,
    faq=[('Sentir frouxidão depois do parto é comum?', 'Mudanças na região íntima podem ocorrer após gestações. A avaliação ajuda a compreender a queixa e a discutir as opções de cuidado.'),
         Q_IGUAL, Q_DURACAO, Q_AGENDAR, Q_VALOR],
    wa=wa_info('a consulta para flacidez vaginal e rejuvenescimento íntimo'), botao='Agende sua consulta para flacidez vaginal',
    cta=('Agende a sua consulta para <em>flacidez vaginal</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['saude-pelvica', 'ressecamento-intimo', 'menopausa'],
)

T['ressecamento-intimo'] = dict(
    pilar='estetica-e-saude-intima', rotulo='Ressecamento íntimo', curto='Ressecamento íntimo',
    title='Ressecamento íntimo: consulta e tratamento | Dra. Letícia Fernandes',
    desc='Falta de lubrificação, ardência e desconforto nas relações podem ter diversas causas. Consulta com a Dra. Letícia Fernandes.',
    h1='Ressecamento <em>íntimo</em>',
    lead='A falta de lubrificação, ardência e desconforto nas relações podem ter diversas causas.',
    h2a='Um desconforto que <em>merece avaliação</em>.',
    corpo=['A Dra. Letícia realiza uma avaliação individualizada para identificar os fatores envolvidos e orientar o tratamento adequado.'],
    h2b='Como é <em>a consulta</em>.', aval=AVAL,
    faq=[('O ressecamento acontece só na menopausa?', 'Não necessariamente. A falta de lubrificação pode ter diversas causas, e a avaliação identifica os fatores envolvidos em cada caso.'),
         ('Sentir desconforto nas relações é normal?', 'É uma queixa que merece avaliação. Na consulta, a Dra. Letícia investiga as causas e orienta o tratamento adequado.'),
         Q_IGUAL, Q_AGENDAR, Q_VALOR],
    wa=wa_info('a consulta para ressecamento íntimo'), botao='Agende sua consulta para ressecamento íntimo',
    cta=('Agende a sua consulta para <em>ressecamento íntimo</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['menopausa', 'flacidez-vaginal', 'infeccoes-recorrentes'],
)

T['incontinencia-urinaria'] = dict(
    pilar='estetica-e-saude-intima', rotulo='Perda de urina', curto='Perda de urina',
    title='Perda de urina (incontinência urinária) | Dra. Letícia Fernandes',
    desc='Perder urina ao tossir, espirrar ou fazer exercícios merece atenção. Consulta e opções de tratamento com a Dra. Letícia Fernandes, em Lucas do Rio Verde.',
    h1='Perda de urina <em>(incontinência urinária)</em>',
    lead='Perder urina ao tossir, espirrar ou fazer exercícios merece atenção.',
    h2a='Entender o tipo é <em>o primeiro passo</em>.',
    gloss=[('Incontinência urinária', 'a perda involuntária de urina.'), ('Assoalho pélvico', 'o conjunto de músculos que sustenta a bexiga, o útero e o intestino.')],
    corpo=['A avaliação médica ajuda a identificar o tipo de incontinência e as opções de tratamento, que podem incluir cuidados com o assoalho pélvico e outras abordagens.'],
    h2b='Como é <em>a consulta</em>.',
    aval=['Conversa sobre quando e como os escapes acontecem', 'Exame realizado com explicação de cada etapa', 'Identificação do tipo de incontinência e das opções de tratamento'],
    tec=[('emsella', 'Cadeira EMSella', 'Pode auxiliar em determinados casos de incontinência urinária e enfraquecimento muscular, conforme a avaliação.', 'emsella.webp'),
         ('laser-intimo', 'Laser íntimo', 'Atua na mucosa, enquanto a cadeira EMSella atua na musculatura.', 'laser-b.webp')],
    faq=[('Perder urina ao espirrar é normal?', 'É uma queixa frequente, mas merece atenção. A avaliação identifica o tipo de incontinência e as opções de tratamento.'),
         ('Toda perda de urina é tratada da mesma forma?', 'Não. Existem tipos diferentes de incontinência, e o tratamento depende do tipo identificado na avaliação.'),
         ('A cadeira EMSella resolve a perda de urina?', 'A EMSella pode auxiliar em determinados casos. A indicação e o número de sessões dependem de avaliação individual.'),
         Q_AGENDAR, Q_VALOR],
    wa=wa_info('a consulta para perda de urina'), botao='Agende sua consulta para perda de urina',
    cta=('Agende a sua consulta para <em>perda de urina</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['saude-pelvica', 'emsella', 'flacidez-vaginal'],
)

T['saude-pelvica'] = dict(
    pilar='estetica-e-saude-intima', rotulo='Saúde pélvica pós-parto', curto='Saúde íntima pós-parto',
    title='Saúde pélvica pós-parto | Dra. Letícia Fernandes',
    desc='Após a gestação, algumas mulheres apresentam alterações na musculatura pélvica. Consulta e orientação com a Dra. Letícia Fernandes.',
    h1='Saúde pélvica <em>pós-parto</em>',
    lead='Após a gestação, algumas mulheres apresentam alterações na musculatura pélvica.',
    h2a='O corpo muda, e <em>o cuidado acompanha</em>.',
    gloss=[('Musculatura pélvica (assoalho pélvico)', 'o conjunto de músculos que sustenta a bexiga, o útero e o intestino.')],
    corpo=['A avaliação orienta o momento adequado para iniciar cuidados e recursos de fortalecimento, quando indicados.'],
    h2b='Como é <em>a consulta</em>.',
    aval=['Conversa sobre a gestação, o parto e as queixas atuais', 'Exame realizado com explicação de cada etapa', 'Orientação sobre o momento adequado para iniciar os cuidados'],
    tec=[('emsella', 'Cadeira EMSella', 'Recurso de fortalecimento do assoalho pélvico, utilizado quando há indicação.', 'emsella.webp')],
    faq=[('Quando posso procurar a consulta depois do parto?', 'A própria avaliação orienta o momento adequado para iniciar os cuidados. Na dúvida, fale com a equipe pelo WhatsApp.'),
         Q_IGUAL, Q_AGENDAR, Q_VALOR],
    wa=wa_info('a consulta de saúde pélvica pós-parto'), botao='Agende sua consulta de saúde pélvica',
    cta=('Agende a sua consulta de <em>saúde pélvica</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['incontinencia-urinaria', 'flacidez-vaginal', 'emsella'],
)

WA_40 = 'Olá! Gostaria de informações sobre a consulta de saúde hormonal.'
T['menopausa'] = dict(
    pilar='mulher-40', rotulo='Menopausa e reposição hormonal', curto='Menopausa e saúde hormonal',
    title='Menopausa e reposição hormonal | Dra. Letícia Fernandes',
    desc='Ondas de calor, alterações do sono, baixa libido e cansaço: avaliação de sintomas, histórico e exames com a Dra. Letícia Fernandes.',
    h1='Menopausa e <em>reposição hormonal</em>',
    lead='Ondas de calor, alterações do sono, baixa libido e cansaço podem ocorrer durante as mudanças hormonais da vida.',
    foto=('sobre.webp', 'Dra. Letícia Fernandes', 'center 20%'),
    h2a='Uma fase que pede <em>escuta e critério</em>.',
    corpo=['A Dra. Letícia avalia sintomas, histórico e exames para definir as possibilidades de cuidado, incluindo reposição hormonal quando indicada, considerando benefícios, riscos e alternativas.'],
    h2b='Como é <em>a consulta</em>.',
    aval=['Conversa sobre os sintomas e o impacto no dia a dia', 'Análise do histórico de saúde e dos exames', 'Possibilidades de cuidado apresentadas com benefícios, riscos e alternativas'],
    faq=[('Quais são os sinais mais comuns dessa fase?', 'Ondas de calor, alterações do sono, baixa libido e cansaço estão entre as queixas frequentes. Como esses sintomas também podem ter outras causas, a avaliação é o primeiro passo.'),
         ('Toda mulher precisa de reposição hormonal?', 'Não. A reposição é considerada quando há indicação, depois da avaliação de sintomas, histórico e exames, e sempre com a conversa sobre benefícios, riscos e alternativas.'),
         Q_DURACAO, Q_AGENDAR, Q_VALOR],
    wa=WA_40, botao='Agende sua consulta de saúde hormonal',
    cta=('Agende a sua consulta de <em>saúde hormonal</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['soroterapia', 'ressecamento-intimo', 'flacidez-vaginal'],
)

T['soroterapia'] = dict(
    pilar='mulher-40', rotulo='Soroterapia e vitaminas', curto='Soroterapia e vitaminas',
    title='Soroterapia e reposição de vitaminas | Instituto Letícia Fernandes',
    desc='Sala exclusiva para terapias injetáveis e reposição de vitaminas quando clinicamente indicadas, com conforto e privacidade, em Lucas do Rio Verde.',
    h1='Soroterapia e <em>vitaminas</em>',
    lead='O Instituto conta com sala exclusiva para administração de terapias injetáveis e reposição de vitaminas quando clinicamente indicadas, com conforto e privacidade.',
    h2a='Indicação <em>antes de tudo</em>.',
    corpo=['Os protocolos dependem da avaliação médica e das necessidades individuais.'],
    h2b='Como <em>funciona</em>.',
    aval=['Avaliação médica antes de qualquer indicação', 'Protocolo definido conforme as necessidades individuais', 'Aplicação em sala exclusiva, com conforto e privacidade'],
    faq=[('Posso fazer soroterapia sem consulta?', 'Não. As terapias injetáveis e a reposição de vitaminas são realizadas somente quando há indicação clínica, definida em avaliação médica.'),
         ('O protocolo é igual para todas?', 'Não. Os protocolos dependem da avaliação médica e das necessidades de cada paciente.'),
         Q_AGENDAR, Q_VALOR],
    wa=WA_40, botao='Agende sua consulta de saúde hormonal',
    cta=('Agende a sua consulta de <em>saúde hormonal</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['menopausa', 'ginecologia', 'instituto'],
)

T['contracepcao'] = dict(
    pilar='ginecologia', rotulo='DIU e Implanon', curto='Contracepção',
    title='DIU e Implanon em Lucas do Rio Verde | Dra. Letícia Fernandes',
    desc='Escolha do método contraceptivo, DIU e Implanon: avaliação, esclarecimento de dúvidas, inserção e acompanhamento com a Dra. Letícia Fernandes.',
    h1='Contracepção: <em>DIU e Implanon</em>',
    lead='A escolha do método contraceptivo considera a saúde e a rotina de cada paciente.',
    h2a='O método certo é <em>o que combina com você</em>.',
    gloss=[('DIU', 'dispositivo intrauterino: um método contraceptivo colocado dentro do útero.'), ('Implanon', 'implante contraceptivo colocado sob a pele do braço.')],
    corpo=['Durante a consulta, a Dra. Letícia avalia qual método contraceptivo é mais adequado à saúde e à rotina da paciente, esclarece dúvidas, explica o procedimento de inserção e orienta sobre os cuidados, incluindo acompanhamento após a inserção.'],
    h2b='Como é <em>a consulta</em>.',
    aval=['Avaliação do método mais adequado à saúde e à rotina', 'Explicação do procedimento de inserção', 'Orientação sobre os cuidados e acompanhamento após a inserção'],
    faq=[('DIU ou Implanon: qual é melhor?', 'Não existe um método melhor para todas. Na consulta, a Dra. Letícia avalia qual é o mais adequado à saúde e à rotina de cada paciente.'),
         ('Como é a inserção?', 'O procedimento é explicado em detalhes na consulta, junto com as orientações sobre os cuidados.'),
         ('Existe acompanhamento depois da inserção?', 'Sim. O cuidado inclui acompanhamento após a inserção.'),
         Q_AGENDAR, Q_VALOR],
    wa=wa_info('a consulta para contracepção (DIU ou Implanon)'), botao='Agende sua consulta de contracepção',
    cta=('Agende a sua consulta de <em>contracepção</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['ginecologia', 'infeccoes-recorrentes', 'consulta-online'],
)

T['infeccoes-recorrentes'] = dict(
    pilar='ginecologia', rotulo='Infecções recorrentes', curto='Infecções recorrentes',
    title='Infecções ginecológicas recorrentes | Dra. Letícia Fernandes',
    desc='Coceira, corrimento e desconfortos frequentes podem ter diferentes causas. Consulta ginecológica com a Dra. Letícia Fernandes, em Lucas do Rio Verde.',
    h1='Infecções <em>recorrentes</em>',
    lead='Coceira, corrimento e desconfortos frequentes podem ter diferentes causas.',
    h2a='Tratar bem começa por <em>investigar bem</em>.',
    corpo=['A avaliação ginecológica permite investigar os sintomas e orientar o tratamento de acordo com o diagnóstico.'],
    h2b='Como é <em>a consulta</em>.',
    aval=['Conversa sobre os sintomas e a frequência com que aparecem', 'Exame realizado com explicação de cada etapa', 'Tratamento orientado de acordo com o diagnóstico'],
    faq=[('Toda coceira é candidíase?', 'Não. Coceira e corrimento podem ter diferentes causas, e o tratamento depende do diagnóstico feito na avaliação.'),
         ('Por que os sintomas voltam?', 'As causas variam de pessoa para pessoa. A avaliação ginecológica investiga os sintomas para orientar o tratamento adequado.'),
         Q_DURACAO, Q_AGENDAR, Q_VALOR],
    wa=wa_info('a consulta para infecções recorrentes'), botao='Agende sua consulta ginecológica',
    cta=('Agende a sua <em>consulta ginecológica</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['ginecologia', 'ressecamento-intimo', 'consulta-online'],
)

T['consulta-online'] = dict(
    pilar='ginecologia', rotulo='Consulta online', curto='Consulta online',
    title='Consulta ginecológica online | Dra. Letícia Fernandes',
    desc='Consulta online de aproximadamente 1h30 com a Dra. Letícia Fernandes: escuta, histórico e plano de cuidado, respeitando os limites do atendimento a distância.',
    h1='Consulta <em>online</em>',
    lead='Atendimento de aproximadamente 1h30 para ouvir suas queixas, entender seu histórico e orientar um plano de cuidado individualizado, respeitando os limites da consulta a distância.',
    ficha=[('Duração', 'Cerca de 1h30'), ('Formato', 'Atendimento a distância'), ('Atendimento', 'Particular, com hora marcada'), ('Agendamento', 'Pelo WhatsApp')],
    h2a='O mesmo tempo de escuta, <em>de onde você estiver</em>.',
    corpo=['A consulta online segue o mesmo princípio do atendimento presencial: tempo para ouvir, compreender o histórico e esclarecer dúvidas.',
           'Quando o exame físico é necessário, a Dra. Letícia orienta a continuidade do cuidado em consulta presencial.'],
    h2b='Como <em>funciona</em>.',
    aval=['Agendamento pelo WhatsApp, com as orientações da equipe', 'Conversa sobre as queixas e o histórico', 'Plano de cuidado individualizado, dentro dos limites da consulta a distância'],
    faq=[('A consulta online substitui a presencial?', 'Nem sempre. O atendimento a distância tem limites, e a Dra. Letícia orienta quando a avaliação presencial é necessária.'),
         ('Quanto tempo dura a consulta online?', 'Aproximadamente 1h30.'),
         ('Como a consulta online é realizada?', 'A equipe informa pelo WhatsApp, no agendamento, como a consulta será realizada.'),
         Q_VALOR],
    wa='Olá! Conheci o site da Dra. Letícia e gostaria de agendar uma consulta online.', botao='Agende sua consulta online',
    cta=('Agende a sua <em>consulta online</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['ginecologia', 'menopausa', 'contracepcao'],
)

# ---------------- Tecnologias ----------------
T['emsella'] = dict(
    pilar='tecnologias', rotulo='Cadeira EMSella', curto='EMSella',
    title='Cadeira EMSella em Lucas do Rio Verde | Instituto Letícia Fernandes',
    desc='EMSella: tecnologia não invasiva para o assoalho pélvico. Sessões de cerca de 28 minutos, com a roupa do corpo. Indicação por avaliação individual.',
    h1='Cadeira <em>EMSella</em>',
    lead='A EMSella é uma tecnologia não invasiva que estimula contrações da musculatura do assoalho pélvico e pode auxiliar em determinados casos de incontinência urinária e enfraquecimento muscular.',
    foto=('emsella.webp', 'Dra. Letícia Fernandes sentada na cadeira EMSella, ao lado do equipamento', 'center 45%'),
    h2a='Como é <em>a sessão</em>.',
    gloss=[('Assoalho pélvico', 'o conjunto de músculos que sustenta a bexiga, o útero e o intestino.'), ('Não invasiva', 'realizada sem cortes e sem agulhas.')],
    corpo=['As sessões duram aproximadamente 28 minutos e são realizadas com a roupa do corpo. A indicação e o número de sessões dependem de avaliação individual.'],
    foto2=('emsella-b.webp', 'Dra. Letícia Fernandes sentada na cadeira EMSella', 'center 30%'),
    video=('emsella.mp4', 'emsella-video.webp', 'Vídeo: a Dra. Letícia Fernandes apresenta a cadeira EMSella', 'A Dra. Letícia apresenta a cadeira EMSella. Vídeo com som e legendas.'),
    h2b='O que <em>saber antes</em>.',
    aval=['Tecnologia não invasiva', 'Sessões de aproximadamente 28 minutos', 'Realizada com a roupa do corpo', 'Indicação e número de sessões definidos em avaliação individual'],
    nota='A EMSella é um recurso dentro de um plano médico e não substitui, em todos os casos, a fisioterapia pélvica ou outras alternativas. Contraindicações, possíveis desconfortos e limitações são explicados pela Dra. Letícia na consulta.',
    faq=[('Quanto tempo dura a sessão?', 'Aproximadamente 28 minutos.'),
         ('Preciso tirar a roupa?', 'Não. As sessões são realizadas com a roupa do corpo.'),
         ('Quantas sessões são necessárias?', 'O número de sessões depende de avaliação individual.'),
         ('A EMSella serve para qualquer caso de perda de urina?', 'Não. Ela pode auxiliar em determinados casos de incontinência urinária e enfraquecimento muscular. A avaliação identifica se há indicação.'),
         Q_VALOR],
    wa='Olá! Gostaria de saber mais sobre o atendimento com a cadeira EMSella.', botao='Agende sua consulta para EMSella',
    cta=('Saiba se a EMSella é <em>indicada para você</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['incontinencia-urinaria', 'saude-pelvica', 'laser-intimo'],
)

T['laser-intimo'] = dict(
    pilar='tecnologias', rotulo='Laser íntimo', curto='Laser íntimo',
    title='Laser íntimo de CO₂ em Lucas do Rio Verde | Dra. Letícia Fernandes',
    desc='Laser de CO₂ DEKA MonaLisa Touch para procedimentos e protocolos de saúde íntima. Alternativas, benefícios, riscos e limitações explicados em consulta.',
    h1='Laser <em>íntimo</em>',
    lead='O Instituto dispõe de laser de CO₂ DEKA MonaLisa Touch para procedimentos e protocolos selecionados de saúde íntima.',
    foto=('laser-b.webp', 'Dra. Letícia Fernandes ao lado do equipamento de laser de CO₂', 'center 30%'),
    h2a='Tecnologia com <em>indicação médica</em>.',
    corpo=['A Dra. Letícia avalia as queixas, apresenta as alternativas e explica os benefícios esperados, riscos e limitações antes de indicar qualquer procedimento.'],
    foto2=('laser-c.webp', 'Sala de procedimentos do Instituto, com o equipamento de laser de CO₂', 'center', 'x-a32', 1500, 1000),
    h2b='O que <em>saber antes</em>.',
    aval=['Equipamento: laser de CO₂ DEKA MonaLisa Touch', 'Utilizado em procedimentos e protocolos selecionados de saúde íntima', 'Alternativas apresentadas antes de qualquer indicação', 'Benefícios esperados, riscos e limitações explicados em consulta'],
    nota='O laser é um recurso dentro de um plano médico, não uma solução para todos os casos. A indicação depende da avaliação, e os resultados variam de pessoa para pessoa.',
    faq=[('Para quais queixas o laser é indicado?', ('É utilizado em diferentes procedimentos e protocolos de saúde e estética íntima, como:', ['Cirurgia íntima a laser;', 'Ressecamento vaginal;', 'Perda involuntária de urina;', 'Flacidez vaginal;', 'Clareamento íntimo.'])),
         ('Quantas sessões são necessárias?', 'O protocolo é definido caso a caso, depois da avaliação.'),
         ('O laser é usado na cirurgia íntima?', 'Sim. A cirurgia íntima realizada pela Dra. Letícia tem abordagem a laser, planejada conforme as particularidades de cada paciente.'),
         Q_VALOR],
    wa=wa_info('os tratamentos com laser íntimo'), botao='Agende sua consulta para laser íntimo',
    cta=('Saiba se o laser é <em>indicado para você</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['cirurgia-intima', 'clareamento-intimo', 'emsella'],
)

T['ledterapia'] = dict(
    pilar='tecnologias', rotulo='LEDterapia', curto='LEDterapia',
    title='LEDterapia | Instituto Letícia Fernandes',
    desc='A LEDterapia pode integrar protocolos complementares de cuidado e recuperação de tecidos, quando indicada pela Dra. Letícia Fernandes.',
    h1='<em>LED</em>terapia',
    lead='A LEDterapia pode integrar protocolos complementares de cuidado e recuperação de tecidos, quando indicada pela Dra. Letícia.',
    foto=('led.webp', 'Dra. Letícia Fernandes com o aplicador de LED, no Instituto', 'center 30%'),
    h2a='Um recurso <em>complementar</em>.',
    gloss=[('LEDterapia', 'terapia que utiliza luz de LED.')],
    corpo=['Sua utilização é definida de acordo com as necessidades de cada paciente.'],
    h2b='O que <em>saber antes</em>.',
    aval=['Integra protocolos complementares de cuidado', 'Utilizada na recuperação de tecidos, quando indicada', 'Uso definido conforme as necessidades de cada paciente'],
    nota='A LEDterapia é um recurso complementar dentro de um plano médico. A indicação depende da avaliação, e os resultados variam de pessoa para pessoa.',
    faq=[('Quando a LEDterapia é utilizada?', 'Quando indicada pela Dra. Letícia, como parte de protocolos complementares de cuidado e recuperação de tecidos.'),
         ('A LEDterapia faz parte do pós-operatório da cirurgia íntima?', 'O protocolo de recuperação pode incluir tecnologias complementares, conforme a indicação de cada caso.'),
         Q_VALOR],
    wa=wa_info('a LEDterapia'), botao='Agende sua consulta para LEDterapia',
    cta=('Agende a sua consulta para <em>LEDterapia</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.'),
    rel=['cirurgia-intima', 'laser-intimo', 'emsella'],
)

# Cards "Como podemos ajudar você?" (ordem e textos do briefing)
QUEIXAS = [
    ('Cirurgia íntima', 'Incômodo com a aparência ou desconforto na região íntima.', 'cirurgia-intima', None),
    ('Perda de urina', 'Escapes ao tossir, espirrar ou praticar exercícios.', 'incontinencia-urinaria', None),
    ('Flacidez vaginal', 'Sensação de frouxidão ou mudanças na região íntima.', 'flacidez-vaginal', None),
    ('Ressecamento íntimo', 'Falta de lubrificação, ardência ou desconforto nas relações.', 'ressecamento-intimo', None),
    ('Clareamento íntimo', 'Escurecimento da pele da região íntima.', 'clareamento-intimo', None),
    ('Rejuvenescimento íntimo', 'Alterações da região íntima ao longo da vida.', 'flacidez-vaginal', 'rejuvenescimento'),
    ('Menopausa e saúde hormonal', 'Ondas de calor, alterações do sono, libido e indisposição.', 'menopausa', None),
    ('Saúde íntima pós-parto', 'Alterações íntimas ou enfraquecimento do assoalho pélvico.', 'saude-pelvica', None),
    ('Infecções recorrentes', 'Coceira, corrimento ou desconfortos frequentes.', 'infeccoes-recorrentes', None),
    ('Contracepção', 'Escolha do método, DIU e Implanon.', 'contracepcao', None),
]

BLOG = [
    ('Quando a cirurgia íntima é indicada?', 'cirurgia-intima', 'Cirurgia íntima'),
    ('Como funciona a recuperação da ninfoplastia?', 'cirurgia-intima', 'Cirurgia íntima'),
    ('Perder urina ao espirrar é normal?', 'incontinencia-urinaria', 'Perda de urina'),
    ('O que é EMSella?', 'emsella', 'Tecnologias'),
    ('O que causa o escurecimento íntimo?', 'clareamento-intimo', 'Clareamento íntimo'),
    ('Primeiros sinais da menopausa', 'menopausa', 'Mulher 40+'),
    ('Quando a reposição hormonal é indicada?', 'menopausa', 'Mulher 40+'),
    ('Nem tudo que coça é candidíase', 'infeccoes-recorrentes', 'Ginecologia'),
    ('DIU ou Implanon?', 'contracepcao', 'Ginecologia'),
    ('O que pode causar dor nas relações?', 'ressecamento-intimo', 'Saúde íntima'),
]

AVALIACOES = [
    ('“A Dra. Letícia Fernandes é uma profissional excepcional! Muito atenciosa, delicada e humana. […]”', 'Camila O.', True),
    ('“Atendimento de qualidade, a Dra. Letícia é uma excelente profissional, muito atenciosa, humana, e a equipe é muito dedicada […]”', 'Maria Eduarda A.', True),
    ('“É um lugar muito bem organizado e acolhedor, com uma equipe maravilhosa, a doutora atende muito bem, explica tudo certinho é uma excelente profissional, super indico.”', 'Mariana S.', False),
    ('“O atendimento com a Dra. Letícia foi INCRÍVEL! Não tenho palavras para descrever. Desde o atendimento pelo WhatsApp, já senti segurança e acolhimento. […]”', 'Sarah P.', True),
    ('“Atendimento especializado, muito humanizado. Desde a recepção até a consulta me senti muito satisfeita […]”', 'Fabiane O.', True),
]
