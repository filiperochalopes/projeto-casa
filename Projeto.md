# Casa de sítio · Bahia

**R17  /  28 de dezembro de 2026  /  Estudo preliminar**

Abra [Abrir.html](Abrir.html) na pasta do projeto. A consulta é offline. O arquivo de trabalho é [Casa-Sitio.blend](Casa-Sitio.blend) e o [caderno A3](Plantas.pdf) reúne as 31 folhas. As subpastas R10 e R11 preservam as revisões anteriores.

## O que mudou na R17

A [R16](https://github.com/filiperochalopes/projeto-casa/tree/c0e29b34a06ed91dc7c92fe5838240e8aaed6b71) já ligava o patamar à cobertura. A R17 leva até ali água fria pressurizada e uma tomada externa, e reúne o estudo elétrico nas folhas **24 a 31**. Veja [o conjunto na torre](Perspectivas/F56.jpg), [a posição do quadro](Perspectivas/F57.jpg), [os pontos isolados](Perspectivas/S33.jpg), [a identificação do quadro](Perspectivas/S34.jpg) e [os trajetos de serviço](Perspectivas/S35.jpg).

### Manutenção da torre

- **H17** fica a 0,90 m do piso metálico. Como a caixa de 1.000 L está próxima da altura de uso, a proposta inclui uma pressurizadora B4 submersível na reserva potável P1 de 5.000 L. B1 continua enchendo a caixa. B4 tem alimentação própria C18 e uma linha fria exclusiva. Não há ligação com a cisterna de chuva nem com o boiler. Ver [08](Plantas.pdf#page=8), [11](Plantas.pdf#page=11) e [24](Plantas.pdf#page=24).
- Prever registro acessível, controle de pressão, proteção contra retorno de água contaminada compatível com o risco da mangueira, drenagem e bloqueio por nível baixo antes de prejudicar o abastecimento da casa. Determinar vazão e pressão de serviço no engate, desnível no nível mínimo, perdas e pressão máxima admissível antes de escolher a bomba. Avaliar partida, ciclos curtos e golpe de aríete. A retenção da bomba sozinha não resolve o risco de retrossifonagem no engate.
- **E17** tem centro da caixa a 1,39 m do piso, tampa da tomada a cerca de 1,28 m, comando local, cobertura, anteparo e eletroduto próprio. Os eixos de H17 e E17 estão a 1,01 m na horizontal. É uma posição de estudo. Verificar respingos com a mangueira em uso, escoamento do patamar, alcance seguro, abertura da porta, proteção mecânica e contra UV e grau IP também **com o plugue inserido**. Relocar E17 se a zona molhada não puder ser separada. Prever seccionamento bloqueável em local seco e protegido, PE contínuo e disjuntor diferencial residual (DDR) exclusivo de sensibilidade de até 30 mA no C17. Confirmar tensão, plugue, corrente e partida do equipamento.
- **Limpeza das placas**. Preferir trabalho a partir do solo. Usar água a baixa pressão e acessórios aceitos pelo fabricante do módulo efetivamente escolhido. Excluir lava-jato das placas, tomadas, caixas e conectores. O ponto é de apoio à manutenção geral. Evitar cabos e mangueiras na circulação, conectores molhados e qualquer operação simultânea que exponha a parte elétrica à água. Serviço em altura ou em equipamentos elétricos exige profissional habilitado, análise de risco e método seguro. Os módulos iluminados podem manter tensão em CC mesmo após desligar a rede.

### Distribuição e proteção

A hipótese de implantação coloca a medição na testada da Rua Norte, o quadro geral (QDG) no corredor do térreo junto à despensa e o conjunto inversor e quadro solar (QFV) na face oeste, em área técnica protegida. Confirmar acesso, insolação, ventilação, umidade, inundação, afastamentos, portas e espaço livre para manutenção. Compatibilizar eletrodutos e tubulações hidráulicas em percursos independentes. As rotas tracejadas e a maquete são indicativas. As plantas elétricas correspondem à arquitetura principal C + I. Revisar pontos, circuitos, cargas e zonas molhadas antes de usar qualquer alternativa.

| Desenho | Conteúdo |
|---|---|
| [25](Plantas.pdf#page=25) · [26](Plantas.pdf#page=26) · [27](Plantas.pdf#page=27) | Subsolo, térreo e mezanino. Pontos de luz, comandos, tomadas e cargas específicas |
| [28](Plantas.pdf#page=28) | Entrada, portão, casa, bombas, jardim e criação |
| [29](Plantas.pdf#page=29) · [30](Plantas.pdf#page=30) | Unifilar funcional e quadro de circuitos. Os blocos agrupam funções e cada saída pede sua própria proteção |
| [31](Plantas.pdf#page=31) | Fotovoltaica e alimentação de emergência da B3 |

**Surtos e descargas atmosféricas.** Estudar DPS em derivação na origem e no QDG, coordenados entre si e com os dispositivos junto aos equipamentos distantes, incluindo Q3, inversor e linhas externas de controle e dados. Verificar se a origem e o QDG coincidem eletricamente para evitar duplicação sem função. Avaliar risco e necessidade de SPDA. Onde houver corrente parcial de raio, especificar tipo 1 ou combinado 1+2 conforme cálculo. Prever tipo 2 coordenado nos quadros conforme a exposição e tipo 3 perto de equipamento sensível se necessário. Definir topologia, Uc, Up, In, Imax ou Iimp, suportabilidade ao curto e proteção de retaguarda pelo esquema de rede e fichas dos fabricantes. Minimizar comprimentos de ligação e prever indicação de estado e acesso para troca.

**Choque e sobrecorrente.** Dimensionar seccionamento, proteção geral e por circuito contra curto e sobrecarga. Prever proteção diferencial de alta sensibilidade nos casos exigidos, inclusive tomadas externas, com divisão que preserve a continuidade dos serviços críticos. Selecionar tipo de DR segundo corrente residual e eletrônica de cada carga. Não compartilhar neutro após DR distintos. Prever barramento de equipotencialização principal (BEP), PE contínuo, identificação dos condutores e ligação das massas aplicáveis. Avaliar torre, patamar, passarelas, suportes solares e estruturas metálicas em conjunto com o SPDA. Definir esquema de aterramento com a distribuidora. Não unir novamente N e PE após a separação.

**Geração.** A potência nominal prevista é de 30,6 kWp em corrente contínua para 51 módulos. A potência do inversor está em aberto. Projetar agrupamento por MPPT, polaridade, tensão máxima a frio e proteção por série quando necessária. Prever seccionamento e DPS específicos para CC fotovoltaica, proteção CA no ramal de geração e DPS coordenado com o QDG, proteção anti-ilhamento, sinalização de múltiplas fontes e procedimento de emergência. Avaliar detecção de arco, desligamento rápido, distâncias e exigências de incêndio vigentes. Validar compatibilidade do inversor com o DR, inclusive componente contínua. A geração conectada à rede não assegura energia durante apagão.

**Drenagem.** C21 alimenta o painel Q3 da B3, com proteção própria, comando de nível e alarme independente com bateria. C17, C18 e C21 não compartilham DR terminal. Validar seletividade a montante. A fonte auxiliar e a transferência intertravada ainda dependem de dimensionamento e ensaio, inclusive partida do motor, autonomia, neutro, aterramento e desligamento automático nas duas fontes. Impedir paralelismo e retorno à rede. Manter a via passiva e a restrição de descarga a destino livre e autorizado.

### Relação de circuitos do QDG

As 36 posições funcionais incluem 10 previsões. A quantidade de símbolos representa grupos de uso, não o mínimo de tomadas ou a quantidade de módulos DIN. A [planilha de levantamento](CAD/Circuitos.csv) traz campos vazios para projeto executivo. Salve uma cópia de trabalho antes de regerar o guia. Considerar EX1 em C05 e EX2 em C14. Rever iluminação, interruptores paralelos da escada, comandos, pontos por área e perímetro, bancadas, distâncias de banhos, motores, cargas dedicadas e equipamentos de cozinha após definir modelos.

| Circuito | Uso | Estado | Folha | Perfil de proteção |
|---|---|---|---|---|
| C01 | Luz do subsolo | Proposto | 25 | B · Sobrecorrente, PE e DR até 30 mA |
| C02 | Escritório | Proposto | 25 | B · Sobrecorrente, PE e DR até 30 mA |
| C03 | Bancada da oficina | Proposto | 25 | B · Sobrecorrente, PE e DR até 30 mA |
| C04 | Garagem e apoio técnico | Proposto | 25 | B · Sobrecorrente, PE e DR até 30 mA |
| C05 | Luz do térreo e escada | Proposto | 26 | B · Sobrecorrente, PE e DR até 30 mA |
| C06 | Quartos 1 e 2 | Proposto | 26 | A · Sobrecorrente, PE e DR conforme uso |
| C07 | Quarto 3 e salão | Proposto | 26 | A · Sobrecorrente, PE e DR conforme uso |
| C08 | Lavatórios do térreo | Proposto | 26 | B · Sobrecorrente, PE e DR até 30 mA |
| C09 | Bancada da cozinha | Proposto | 26 | B · Sobrecorrente, PE e DR até 30 mA |
| C10 | Cooktop a confirmar | A confirmar | 26 | B · Sobrecorrente, PE e DR até 30 mA |
| C11 | Lavanderia e apoio | Proposto | 26 | B · Sobrecorrente, PE e DR até 30 mA |
| C12 | Varanda gourmet | Proposto | 26 | B · Sobrecorrente, PE e DR até 30 mA |
| C13 | Lavadora de roupas | Proposto | 26 | B · Sobrecorrente, PE e DR até 30 mA |
| C14 | Luz do mezanino | Proposto | 27 | B · Sobrecorrente, PE e DR até 30 mA |
| C15 | Suíte e galeria | Proposto | 27 | A · Sobrecorrente, PE e DR conforme uso |
| C16 | Lavatórios superiores | Proposto | 27 | B · Sobrecorrente, PE e DR até 30 mA |
| C17 | E17 · tomada da torre | Proposto | 24 | C · DDR exclusivo até 30 mA, PE e corte local |
| C18 | B4 · pressão para H17 | Proposto | 28 | M · Motor, comando, PE, DR aplicável e seccionamento |
| C19 | B1 · caixa superior | Proposto | 28 | M · Motor, comando, PE, DR aplicável e seccionamento |
| C20 | B2 · água de chuva | Proposto | 28 | M · Motor, comando, PE, DR aplicável e seccionamento |
| C21 | Q3 e B3 · emergência | Proposto | 28 | E · Q3, proteção de motor e transferência independente |
| C22 | Iluminação do caminho | Proposto | 28 | B · Sobrecorrente, PE e DR até 30 mA |
| C23 | Portão e controle | Proposto | 28 | M · Motor, comando, PE, DR aplicável e seccionamento |
| C24 | Lago · apoio a estudar | A confirmar | 28 | X · Área especial. Estudar zonas e proteção específica |
| C25 | Tilápias · aeração | Proposto | 28 | X · Área especial. Estudar zonas e proteção específica |
| C26 | Praça · chafariz | Proposto | 28 | X · Área especial. Estudar zonas e proteção específica |
| C27 | Boiler · apoio opcional | A confirmar | 24 | B · Sobrecorrente, PE e DR até 30 mA |
| C28 | Refrigerador | Proposto | 26 | B · Sobrecorrente, PE e DR até 30 mA |
| C29 | Forno a confirmar | A confirmar | 26 | B · Sobrecorrente, PE e DR até 30 mA |
| C30 | Sala de vídeo | Proposto | 27 | A · Sobrecorrente, PE e DR conforme uso |
| C31 | Climatização Q1 | A confirmar | 26 | A · Sobrecorrente, PE e DR conforme uso |
| C32 | Climatização Q2 | A confirmar | 26 | A · Sobrecorrente, PE e DR conforme uso |
| C33 | Climatização Q3 | A confirmar | 26 | A · Sobrecorrente, PE e DR conforme uso |
| C34 | Climatização master | A confirmar | 27 | A · Sobrecorrente, PE e DR conforme uso |
| C35 | Climatização do salão | A confirmar | 26 | A · Sobrecorrente, PE e DR conforme uso |
| C36 | Apoio aos animais | A confirmar | 28 | X · Área especial. Estudar zonas e proteção específica |

**Antes de executar**, exigir projeto elétrico por profissional habilitado com responsabilidade técnica. Faltam padrão de fornecimento, fases, tensão, potências de placa, demanda, simultaneidade, equilíbrio entre fases, método de instalação, temperatura, agrupamento, comprimentos, seções, queda de tensão, curto presumido, poder de interrupção, tempos de atuação, seletividade, esquema de aterramento, cálculo de DPS e SPDA e reserva térmica e física. Prever inspeção e ensaios de continuidade, isolamento, DR, aterramento, fontes, bombas e alarmes. A prancha e a frente 3D do quadro não servem para compra ou montagem.

### Referências para o projeto executivo

Conferir edições vigentes das ABNT NBR 5410, 5419, 16690, 17193 e 5626, normas de produto, requisitos da distribuidora local e do Corpo de Bombeiros. Confirmar município e concessionária.

- [Instalações de baixa tensão · cópia de consulta, seção 5.1.3.2.2](https://ipaam.am.gov.br/wp-content/uploads/2021/01/NBR-05410-05-Instala%C3%A7%C3%B5es-El%C3%A9tricas-de-baixa-Tens%C3%A3o.pdf)
- [Neoenergia Bahia · entrada e geração distribuída](https://www.neoenergia.com/web/bahia/sua-casa/normas-tecnicas)
- [ABB · proteção de sistemas fotovoltaicos](https://library.e.abb.com/public/97ae120e31014fb7a8b510d85062341b/Technical%20Application%20Paper%20-%20Centrais%20Fotovoltaicas.pdf)
- [Sunova · exemplo de restrição a lavadoras de alta pressão](https://genyx.com.br/novo-site/wp-content/uploads/2021/11/MANUAL-PORTUGUES-MODULO-SUNOVA.pdf#page=9). A marca dos módulos ainda está em aberto.

## Acesso à cobertura e drenagem das revisões anteriores


O patamar da [R15](https://github.com/filiperochalopes/projeto-casa/tree/da12282f809f3d3773d77910b5f464adcd0c65e7) terminava em um guarda-corpo. Na R16, passa de **2,94 para 5,50 m de comprimento**, com os mesmos 1,49 m de profundidade. A porta da caixa permanece independente. Um portão de correr dá para uma passarela com três travessas. A proteção contra quedas, os apoios, a retirada de módulos e os recuos do campo solar dependem de projeto executivo.

A [R14](https://github.com/filiperochalopes/projeto-casa/tree/14b252bb65dd456c87cf3b50c7b7745c5d04f419) preserva a versão anterior à bomba. Para localizar o conjunto, abra as folhas 21 e 22 e as cenas 29 e 30 do Blender.

| Tema | Solução ativa | Opção preservada |
|---|---|---|
| Chuva | E1 até JC1 com via passiva por S1 e bombeamento independente por S2 | [R13](https://github.com/filiperochalopes/projeto-casa/tree/8335e657d1c23a8037b00391b4481c4b7f7fb094) antes do jardim |
| Térreo | C · Social 1 para o salão e banho privativo no quarto 3 | A · dois sociais pelo salão. B · um social ampliado |
| Suíte master | I · banheira de casal, duas cubas, uma ducha e vaso com porta e exaustão | D · duas duchas opostas, sem banheira |
| Entrada | Duas folhas curvas de madeira, ferragens escuras, dois pilares de pedra e duas lanternas. Vão aberto acima do portão | Solução única |
| Jardim | Três ciprestes à direita, clareira circular, área livre para brincar | Situação anterior no arquivo-base v9 |
| Produção | Tilápias nos fundos, próximas das bananeiras e do galinheiro | Local anterior liberado para o gramado |
| Água | B1 para água potável, B2 para chuva, B3 para emergência e B4 para serviço na torre | A v9 só indicava a tampa da cisterna pluvial |
| Cobertura | Patamar ampliado e portão oeste. Ver folhas 05, 11 e 23. | Desembarque fechado na R15 |
| Navegação | 57 câmeras fixas e uma de percurso, com 34 trechos | As versões anteriores estão nas pastas de histórico |

## Plantas e orientação

| Folha | Conteúdo | Arquivos editáveis |
|---|---|---|
| 01 | Implantação | [DXF](CAD/01-Implantacao.dxf) · [SVG](Plantas/01-Implantacao.svg) |
| 02 | Subsolo | [DXF](CAD/02-Subsolo.dxf) · [SVG](Plantas/02-Subsolo.svg) |
| 03 | Térreo   /   Social e suíte 3 | [DXF](CAD/03-Terreo-C.dxf) · [SVG](Plantas/03-Terreo-C.svg) |
| 04 | Mezanino   /   Suíte I | [DXF](CAD/04-Mezanino-I.dxf) · [SVG](Plantas/04-Mezanino-I.svg) |
| 05 | Cobertura | [DXF](CAD/05-Cobertura.dxf) · [SVG](Plantas/05-Cobertura.svg) |
| 06 | Térreo   /   Social A | [DXF](CAD/06-Terreo-A.dxf) · [SVG](Plantas/06-Terreo-A.svg) |
| 07 | Mezanino   /   Suíte D | [DXF](CAD/07-Mezanino-D.dxf) · [SVG](Plantas/07-Mezanino-D.svg) |
| 08 | Reservas e recalque | [DXF](CAD/08-Agua.dxf) · [SVG](Plantas/08-Agua.svg) |
| 09 | Redes enterradas | [DXF](CAD/09-Esgoto.dxf) · [SVG](Plantas/09-Esgoto.svg) |
| 10 | Fossa de evapotranspiração | [DXF](CAD/10-TEvap.dxf) · [SVG](Plantas/10-TEvap.svg) |
| 11 | Acesso à caixa superior | [DXF](CAD/11-Acesso.dxf) · [SVG](Plantas/11-Acesso.svg) |
| 12 | Ramais da casa | [DXF](CAD/12-Ramais-CI.dxf) · [SVG](Plantas/12-Ramais-CI.svg) |
| 13 | Ramais da casa | [DXF](CAD/13-Ramais-AD.dxf) · [SVG](Plantas/13-Ramais-AD.svg) |
| 14 | Banho da suíte   /   dois lugares | [DXF](CAD/14-Banho-Casal.dxf) · [SVG](Plantas/14-Banho-Casal.svg) |
| 15 | Térreo   /   Social B | [DXF](CAD/15-Terreo-B.dxf) · [SVG](Plantas/15-Terreo-B.svg) |
| 16 | Ramais da casa | [DXF](CAD/16-Ramais-BI.dxf) · [SVG](Plantas/16-Ramais-BI.svg) |
| 17 | Suíte 3 e Social 1 | [DXF](CAD/17-Suite-3.dxf) · [SVG](Plantas/17-Suite-3.svg) |
| 18 | Cozinha e despensa | [DXF](CAD/18-Despensa.dxf) · [SVG](Plantas/18-Despensa.svg) |
| 19 | Cisterna e jardim de chuva | [DXF](CAD/19-Jardim-Chuva.dxf) · [SVG](Plantas/19-Jardim-Chuva.svg) |
| 20 | Percurso da água | [DXF](CAD/20-Cortes-Chuva.dxf) · [SVG](Plantas/20-Cortes-Chuva.svg) |
| 21 | Drenagem de emergência | [DXF](CAD/21-Rua-Norte.dxf) · [SVG](Plantas/21-Rua-Norte.svg) |
| 22 | Bomba de emergência | [DXF](CAD/22-Bomba-B3.dxf) · [SVG](Plantas/22-Bomba-B3.svg) |
| 23 | Patamar e telhado | [DXF](CAD/23-Passarela.dxf) · [SVG](Plantas/23-Passarela.svg) |
| 24 | Torre   /   água e energia | [DXF](CAD/24-Torre-Servico.dxf) · [SVG](Plantas/24-Torre-Servico.svg) |
| 25 | Elétrica   /   Subsolo | [DXF](CAD/25-Eletrica-S.dxf) · [SVG](Plantas/25-Eletrica-S.svg) |
| 26 | Elétrica   /   Térreo | [DXF](CAD/26-Eletrica-T.dxf) · [SVG](Plantas/26-Eletrica-T.svg) |
| 27 | Elétrica   /   Mezanino | [DXF](CAD/27-Eletrica-M.dxf) · [SVG](Plantas/27-Eletrica-M.svg) |
| 28 | Entrada e instalações externas | [DXF](CAD/28-Eletrica-Lote.dxf) · [SVG](Plantas/28-Eletrica-Lote.svg) |
| 29 | Quadro geral   /   unifilar | [DXF](CAD/29-Unifilar.dxf) · [SVG](Plantas/29-Unifilar.svg) |
| 30 | Quadro de circuitos | [DXF](CAD/30-Circuitos.dxf) · [SVG](Plantas/30-Circuitos.svg) |
| 31 | Solar e alimentação de emergência | [DXF](CAD/31-Solar-B3.dxf) · [SVG](Plantas/31-Solar-B3.svg) |

- Terreno de 60 × 80 m, com 4.800 m². Norte na parte inferior da planta, na rua. Leste à esquerda de quem entra. A referência (0,0) é o canto interno sudeste da casa.
- O desenho adota X crescente para oeste e Y crescente para norte, para baixo na tela. Blender usa (X, −Y, Z) em metros. DXF usa (1.000 × X, −1.000 × Y) em milímetros. As plantas em coordenadas do lote têm a mesma origem. Os detalhes de corte e elevação das folhas 10 e 11 usam eixos locais.
- DXF ASCII R12 em escala real. Se o leitor pedir unidade, selecione milímetros. A frente mede 60.000 unidades. Cotas grafadas em metros com linhas e textos independentes, sem vínculo automático. Acentos simplificados no DXF para compatibilidade. Use o PDF em A3 a 100% para conferir a escala gráfica.
- Os desenhos são uma reconstituição vetorial da geometria e das medidas do estudo. Esquadrias, mobiliário, símbolos, folgas e giros de portas requerem conferência. As folhas 01 e 08 usam 1:400. A folha 05 usa 1:125, a 09 usa 1:200, as folhas 10 e 11 usam 1:50, as folhas 14 e 18 usam 1:25 e as folhas 17 e 20 usam 1:30. A 21 usa 1:200 e a 22 usa 1:15. As demais usam 1:100.
- As camadas M-EXAUSTAO, A-PAREDES, A-PORTAS, A-VIDROS, A-MOBILIARIO, A-LOUCAS, A-AMBIENTES, A-COTAS, L-VEGETACAO, H-POTAVEL, H-PLUVIAL, H-EXTRAVASOR, H-EMERGENCIA, H-RECALQUE-B3, E-ALARME, L-JARDIM-CHUVA, H-ESGOTO, H-CINZAS, H-VENT e H-ESPERA permitem alterações separadas. Sobreponha 03 e 06 ou 04 e 07 sem mover a origem.

## Ambientes e escala

| Ambiente | Dimensões e decisões |
|---|---|
| Térreo | Corpo de 12,00 × 17,50 m com paredes externas, varanda e gourmet à parte. Piso de referência 0,00 m, terreno a −0,15 m |
| Subsolo | −2,95 m. Rampa de 6,10 × 15,00 m, duas vagas, oficina, depósito, casa técnica e escritório com visor de 3,60 × 1,40 m para o lago |
| Mezanino | +2,95 m. Sofá com as costas na parede de tijolos sob a janela. Teclado e banco junto à parede do lavabo e da rouparia, com a porta livre. Ver [F40](Perspectivas/F40.jpg) |
| Escada em U | Subsolo, térreo e mezanino. Dois desníveis de 2,95 m. Há 17 degraus por desnível e patamares intermediários. Ver [corte isolado](Perspectivas/S09.jpg), [chegada](Perspectivas/F41.jpg) e folhas 02 a 04 |
| Social 1 · padrão C | 2,20 × 2,15 m. Entrada de correr pelo salão, vão de 0,87 m antes dos acabamentos. Uma cuba, banho de 1,10 × 1,155 m e exaustão mecânica. Sem janela. Ver [F28](Perspectivas/F28.jpg) e [exaustor no teto](Perspectivas/F46.jpg) |
| Suíte 3 · padrão C | Banho de 2,25 × 2,15 m com janela, uma cuba e ducha de 1,10 × 1,155 m. O antigo Social 2 só abre para o quarto, por porta de correr com vão de 0,92 m. Cama de solteiro de 0,90 × 1,90 m e mesa sob a janela. Ver [folha 17](Plantas/17-Suite-3.svg), [F39](Perspectivas/F39.jpg) e [F45](Perspectivas/F45.jpg) |
| Social A · alternativa | Dois sanitários com entradas pelo salão. Folha 06 e cenas 10 e 12 |
| Social B · alternativa | Área geométrica de 9,89 m². Uma cuba, ducha de 1,40 × 1,55 m, porta de correr com 0,90 m livres, banco no banho e barras. O giro de 1,50 m representa uma intenção de layout. Acessibilidade ainda não verificada |
| Suíte I | Envoltória de 4,50 × 3,60 m incluindo o nicho sanitário. Banheira para dois de 1,90 × 1,35 m com dois encostos. Borda a 0,61 m e peitoril a 0,41 m. [Ducha aberta](Perspectivas/F50.jpg) de 1,50 × 1,55 m com um único painel de 0,69 m na lateral do vaso. Conferir respingos, caimentos, ralo e impermeabilização. São 1,05 m da borda ao vidro e 0,881 m até a bancada. Bica junto à janela. [Bancada com duas cubas](Perspectivas/F44.jpg). [Vaso com porta e EX2](Perspectivas/F43.jpg) |
| Suíte D | Área de banho de 3,20 × 1,35 m, uma ducha de cada lado, dois painéis e vão central de 1,10 m |
| Closets | Q1 tem cerca de 1,39 × 1,35 m diante das prateleiras. Q2 e Q3 têm 0,93 m de passagem e são os mais estreitos. A suíte tem cerca de 1,14 m entre frentes. Reboco e pintura brancos, prateleiras e nichos brancos. [Espelho de corpo inteiro](Perspectivas/F42.jpg) de 1,05 × 2,05 m à direita de quem entra pelo quarto da suíte master |
| Despensa e garagem | Despensa de 3,35 × 1,47 m, [porta de correr fechada](Perspectivas/F10.jpg), reboco e alvenaria brancos. [Prateleiras](Perspectivas/F47.jpg) de 3,32 × 0,45 m e cerca de 1 m de circulação interna. O vão bruto de 0,96 m deixa aproximadamente 0,92 m entre batentes. Mesa para dois e quarto 1 mantido em sua área original. Ver folha 18. Na garagem, prateleiras de cerca de 5,86 × 0,60 m |

### Exaustão dos banheiros

O EX1 atende ao Social 1. O duto passa na faixa rebaixada sobre os dois banheiros e sai pela fachada oeste. O EX2 atende somente ao compartimento do vaso da suíte master e sai acima da janela dos fundos. As grelhas estão representadas nas vistas internas. A camada M-EXAUSTAO mostra a projeção dos dutos nas plantas. A ventilação do esgoto é uma rede separada. Os percursos são indicativos. Conferir travessias, vazão, ruído, alimentação e descarga com os projetistas.

A banheira de casal cabe em planta, com os dois assentos lado a lado. Ver folha 14 e quadros [17](Perspectivas/F17.jpg) e [36](Perspectivas/F36.jpg). É um modelo conceitual, sem marca nem capacidade útil definidas. O casco em posição de uso é mais largo que a passagem de 0,80 m pelo closet. Conferir dimensões da peça embalada, rotação e sequência de montagem. Estudar a entrada antes de instalar os caixilhos. Validar aquecimento e demanda de água, acesso ao motor e sifão e circuitos elétricos. Não se estima o peso pelo volume externo da banheira. Antes de comprar, conferir peso cheio, suporte estrutural, acesso para montagem, escoamento, impermeabilização, limpeza, segurança do vidro e privacidade da janela.

## Terreno e materiais

- Frente e laterais em blocos aparentes de concreto com pilaretes e chapim. Mureta e gradil no fundo. Entrada em V com 6,18 m entre a testada e o eixo do portão. Folhas de cumaru, ferragens escuras e pedra nos pilares. Conferir a manobra do veículo real.
- Acesso de pedestres preservado à esquerda. Três ciprestes em X = 12,50 m e Y = 36,50, 40,50 e 44,50 m. Praça do pomar centrada em (−9,00, 36,00), com 6,40 m de diâmetro, piso de pedra, fonte de 1,76 m e banco de cumaru de 2,00 m. Uma frutífera foi deslocada para a borda e ampliada para dar sombra.
- Área de brincar sugerida de 9 × 10 m com traves móveis. O tracejado do CAD indica a área de uso. O gramado continua aberto. Os animais no modelo são referências visuais.
- Tilápias em tanque de 4,50 × 3,50 m no fundo. O memorial indica cerca de 9.000 L operacionais. O lago de banho junto ao escritório permanece independente. O memorial anterior estimava cerca de 30 m² de banho e 45 m² de regeneração, sem volume útil confirmado.
- Paredes em tijolo de solo-cimento aparente, caixilhos grafite, vidro, madeira e estrutura metálica. Concreto polido nas áreas secas. Microcimento nas áreas molhadas e piso antiderrapante no box. Cobertura principal de uma água a 10°, com 51 módulos de 600 Wp (30,6 kWp nominais) e três coletores térmicos. Compatibilizar áreas, sombreamento e estrutura.

## Conforto térmico e acústico

**Prioridade de investimento** — manter o beiral do gourmet a leste, testar sombra externa a oeste, aproveitar as janelas opostas do salão e prever ventiladores de teto. Reservar o reforço acústico para divisórias sensíveis. As intervenções abaixo são propostas para orçamento e teste, ainda sem alteração na envoltória do Blender. A orientação é a do desenho. Faltam município, norte medido, ventos, relevo e obstruções para validar o desempenho.

1. **Manhã e tarde.** O sol nasce a leste. No lado oposto, conferir primeiro as janelas dos quartos 2 e 3 e do salão das 14 às 17 h. Testar venezianas externas móveis ou brises verticais orientáveis que cortem o sol baixo e deixem passar a brisa. Comparar com o custo de prolongar a cobertura. A sombra da tarde depende também das árvores vizinhas.
2. **Salão.** As duas laterais têm vãos opostos, nas faixas de 11 a 14 m e 14,6 a 16,6 m do eixo Y. Especificar partes realmente móveis. Comparar área livre após telas e perfis, inclusive na saída. Abrir primeiro para a brisa mais fresca. Quando o ar interno estiver mais quente, uma bandeira operável alta sob o beiral, perto da galeria, pode ajudar a expulsá-lo. Proteger de chuva, insetos e acesso infantil. As faixas translúcidas do telhado atual dão luz, sem abertura modelada. Ventilação natural depende dos ventos e da diferença de temperatura. Não garante desumidificação.
3. **Cobertura.** Já há telha sanduíche. Confirmar a resistência térmica do núcleo, vedação das juntas e continuidade nos apoios. As duas faixas translúcidas de 1,15 × 4,60 m no salão somam 10,58 m² em projeção. Comparar transmissão solar e luz difusa dos materiais antes de aumentar a área transparente. Estudar sombreamento sem sombrear módulos e coletores.
4. **Quartos e sala de vídeo.** Prever ventiladores silenciosos com comando independente. Para ruído, orçar primeiro vedação perimetral de portas, depois uma contraparede desacoplada, com lã mineral de aproximadamente 50 mm e chapas de gesso, na face seca da parede cozinha/Q1, entre Q2 e suíte 3 e na sala de vídeo, conforme a fonte de ruído. Verificar frestas, passagens, vibração da tubulação, encontro com o forro e perda de área. Evitar grelhas abertas entre esses cômodos. Testar isolamento térmico localizado nas paredes oeste com ganho residual, verificando condensação. Sem duplicar todas as alvenarias por princípio.
5. **Subsolo.** Usar a estabilidade térmica no próprio escritório. Separar a garagem e a oficina dos ambientes ocupados com fechamento vedado e exaustão independente para fora. Avaliar admissão de ar exterior pelo poço inglês protegido e drenado, longe de escapamentos e descargas. Nunca usar a garagem como tomada de ar do salão. Verificar impermeabilização externa, dreno do arrimo com destino verificado, barreira capilar sob o piso e ponto de inspeção. Instalar sensores de temperatura e umidade e prever detecção de CO. Comparar ponto de orvalho externo com a superfície interna mais fria. Se for igual ou maior, a entrada de ar úmido pode gerar condensação. Nessa situação, evitar a purga passiva extra, manter a renovação de ar exigida e avaliar desumidificação local. Dutos enterrados de ar direto ficam fora da proposta.
6. **Antes de comprar.** Simular uma tarde quente e uma noite úmida com localização e ventos reais. Comparar sombreamento, abertura e ventiladores. Medir temperatura e umidade no quarto oeste, escritório, mezanino e exterior sombreado por uma semana quente quando possível. Verificar umidade, ruído e horas de desconforto com as portas na posição habitual antes de ampliar o isolamento. Não há estimativa validada de economia de energia.

Referências de projeto — [ventilação natural, DOE](https://bsesc.energy.gov/energy-basics/natural-ventilation-and-cooling), [sombreamento, YourHome](https://www.yourhome.gov.au/passive-design/shading), [umidade em subsolos, Universidade de Minnesota](https://extension.umn.edu/garden-and-home/home-maintenance/caring-for-a-home/moisture-in-basements-causes-and-solutions), [monóxido de carbono, EPA](https://www.epa.gov/indoor-air-quality-iaq/carbon-monoxides-impact-indoor-air-quality) e [acústica, Associação Brasileira do Drywall](https://drywall.org.br/acustica/).

## Água de chuva e extravasão

- **Modelado na R16** — B2H é uma derivação fechada e tampada da rede pluvial B2 perto da horta. Ver [folha 08](Plantas.pdf#page=8) e [vista dos canteiros](Perspectivas/F49.jpg). B1 e as prumadas de distribuição seguem a lateral da escada. Reservar uma faixa técnica com inspeção e verificar passagens antes de executar a estrutura.
- **Proposta** — na entrada de C1, prever tela de folhas, descarte da primeira água dimensionado para o telhado, retenção de sedimentos e reservatório fechado, com ventilação e extravasor telados. Filtrar antes do gotejamento para proteger os emissores. Analisar e tratar para o uso previsto. Até validar a qualidade, usar água potável nas hortaliças comestíveis. O jardim de chuva e o filtro de sedimentos não desinfetam a água.

### Quando a cisterna enche

A [planta 19](Plantas.pdf#page=19) mostra o trajeto proposto. Os [cortes 20](Plantas.pdf#page=20) usam o piso térreo como referência 0,00 m. O [corte 3D](Perspectivas/S28.jpg) destaca a rede, sem conexão com o lago do escritório, o tanque de criação, a horta ou o esgoto.

| Trecho | Cota em metros | Função prevista |
|---|---|---|
| C1 → E1 | −0,46 | O excesso da cisterna de 20.000 L sai por gravidade, independente de B2. Confirmar volume útil na cota de partida |
| CP1 | −0,513 | Caixa de inspeção com tampa, fora do campo de brincar. Uma parte do tubo passa enterrada sob o canto do gramado |
| Entrada em JC1 | −0,58 | Fim de E1 com tela removível e leito de pedras. Queda total de 12 cm em 13,67 m de projeção, cerca de 0,88% |
| JC1 | −0,15 na borda e −0,81 no fundo | Jardim ornamental rebaixado entre o gramado e a fileira de árvores. A clareira permanece livre |
| Grelha S1 | −0,66 | A lâmina de referência tem 15 cm. A diferença de 8 cm até a boca não assegura descarga livre sob chuva intensa |
| S1 → CP2 | −1,10 a −1,16 | Trecho secundário de 3,05 m até a caixa de inspeção. As cotas dos tubos são as do fundo interno |

Compare o [leito seco](Perspectivas/F51.jpg), a [lâmina até a grelha](Perspectivas/S27.jpg) e a [boca de E1](Perspectivas/F52.jpg). A água ilustrada é uma hipótese estática. O jardim foi pensado para secar entre chuvas. Seu desempenho depende do solo.

### Segunda via de drenagem

[Planta da frente norte](Plantas.pdf#page=21) · [Corte de B3](Plantas.pdf#page=22) · [Painel no pomar](Perspectivas/F53.jpg) · [Corte 3D](Perspectivas/S29.jpg) · [Traçado 3D](Perspectivas/S30.jpg)

A primeira saída funciona por gravidade. A segunda tem grelha, poço e tubo de recalque próprios. B3 é uma bomba pluvial submersível dedicada à emergência. A bomba B2 continua atendendo ao reaproveitamento da água da cisterna.

| Caminho | Hipótese de funcionamento |
|---|---|
| S1 → CP2 → CP3 → G | A primeira grelha fica a −0,66 m. A tubulação PG cai 1% nos 29,45 m entre CP2 e G. A caixa G tem previsão de retenção contra retorno |
| S2 → PB3 → B3 → R | Com mais 5 cm de água, a segunda grelha, a −0,61 m, alimenta o poço por tubo independente. A bomba descarrega pelo recalque RM, com válvula de retenção e registro de isolamento |
| Q3 | Painel com comando automático por nível, indicação de falha e espaço previsto para a interface de alimentação alternativa. Painel e tampas devem ter acesso restrito e ficar protegidos de inundação |

**As duas esperas ficam dentro do terreno**, a 0,65 m da divisa. A cota de fundo de G é −1,4545 m. Um prolongamento reto de 65 cm a 1% chegaria à testada a −1,461 m. É uma hipótese geométrica. Faltam as cotas da rua e do receptor. Em R o eixo do tubo pressurizado foi representado a −0,63 m. A cota da saída real depende do receptor. Não há ligação à rua nem autorização de lançamento. Essas esperas não podem ser tratadas como descargas operacionais. Nunca ligar o recalque ao esgoto, ao lago ou ao tanque dos peixes.

#### Lógica de comando a especificar

As cotas do poço são independentes das cotas da lâmina no jardim. Todas usam o térreo como zero.

| Situação | Ação de projeto |
|---|---|
| S1 dá vazão | A água segue por gravidade. Com o poço vazio, B3 fica desligada |
| Água acima de S2 e nível no poço em −1,13 m | Partida automática se a bomba estiver disponível e o receptor apto. A bomba funciona até −1,47 m. Prever proteção a seco e contra partidas excessivas |
| Nível no poço em −0,91 m ou nível no jardim em −0,55 m | Alarme independente, local e remoto, com bateria própria. A sonda do jardim deve alertar mesmo se S2 entupir. Prever teste de alarme e diagnóstico de falha de partida |
| Falta de energia | Reservar transferência automática para fonte auxiliar com potência de partida e autonomia calculadas. Sem essa fonte, resta apenas a gravidade, se disponível |
| Receptor sem condição de descarga | Bloquear a partida ou parar B3, alertar e utilizar contenção de contingência no próprio lote. O sensor e o critério de liberação dependem da solução de lançamento aprovada |
| Falha mecânica de B3 | Alertar. Se também faltar a gravidade, a água pode passar da borda. Estudar retenção adicional, caminho superficial seguro e eventual segunda bomba conforme o risco |

**Risco residual.** Uma chuva intensa pode saturar simultaneamente o solo e a drenagem externa. Duas tubulações independentes não garantem dois destinos independentes. O alarme, a alimentação auxiliar e o bloqueio são requisitos propostos. A representação 3D não equivale a painel dimensionado ou automação em operação. A contenção adicional e o caminho superficial ainda dependem da topografia e devem proteger o subsolo, o gramado, os vizinhos e o sistema sanitário. Não executar o arranjo com pontas fechadas.

#### Dados para o projeto executivo

- Confirmar área contribuinte total, intensidade e duração da chuva local, tempo de retorno, nível máximo admitido no jardim, entrada de detritos, infiltração, comportamento do receptor em cheia e autorização municipal. Os 8 cm entre a entrada E1 e a grelha S1 caem para apenas 3 cm ao atingir S2. Rever as cotas e o risco de retorno antes de fixar os níveis.
- Determinar vazão de pico e vazão permitida. Selecionar B3 pela curva de vazão e altura manométrica total, incluindo perdas e nível no receptor. Estudar a hipótese de S1 completamente obstruída. As seções gráficas de 150 mm por gravidade e 65 mm de recalque são provisórias. Confirmar válvulas, acesso, recobrimento, raízes e travessias.
- Poço proposto com 1,17 m de diâmetro interno e fundo a −2,10 m. Verificar lençol, flutuação, escavação, volume entre níveis, submergência mínima, manutenção externa, remoção da bomba e travamento das tampas. Dimensionar a fonte auxiliar para a carga de partida e a duração crítica do evento. Prever instalação elétrica por profissional habilitado.
- Ensaiar em comissionamento o ciclo completo, a obstrução de cada entrada, falta de energia, falha da bomba, alarme independente e bloqueio com receptor indisponível. Conferir telas, grelhas, registro e retenção antes do período chuvoso e após eventos intensos.

Referências de estudo — [FHWA, Urban Drainage Design, HEC-22, drenagem e estações de bombeamento](https://www.fhwa.dot.gov/engineering/hydraulics/pubs/hif24006.pdf) e [ANA, Resolução 245/2025](https://www.gov.br/ana/pt-br/legislacao/resolucoes/resolucoes-regulatorias/2025/245/). Conferir o enquadramento local antes de definir a ligação.

### Balanço ilustrativo

- Área de 210 m² e rendimento de 80% dão 168 L por milímetro de chuva. Com 100 mm e 10.000 L iniciais, entram 16.800 L e sobram **6.800 L** em C1 para E1.
- A borda elíptica do jardim mede 7,00 × 9,70 m. O fundo mede 2,60 × 5,30 m. Até S1, os dois semieixos aumentam linearmente em 0,50 m. Integrando a área das elipses ao longo de 0,15 m, obtém-se **2.128 L brutos** após arredondamento. As pedras e plantas reduzem o espaço livre.
- Com o jardim inicialmente seco e sem infiltração, restariam **4.672 L** acima da referência de S1. Esse saldo pode se dividir entre as vias e a acumulação temporária adicional. Não representa o volume a bombear. A estimativa desconsidera chuva direta sobre o jardim, escoamento do terreno, consumo e vazão durante o evento. Não dimensiona o pico nem prevê o volume real descarregado.

### Antes da obra

1. Levantar cotas de telhado, reservatório, grelhas e terreno até um receptor permitido. Conferir remanso, retorno, nível da água subterrânea, afastamentos das fundações e do saneamento e estabilidade da escavação.
2. Testar infiltração e tempo de esvaziamento. Dimensionar o conjunto pela chuva local, inclusive grelha, telas, saída final e caminho superficial de emergência se o tubo entupir. Se não houver queda, rever a posição e estudar retenção adicional com descarga controlada em destino autorizado.
3. A representação de 150 mm é gráfica. Conferir recobrimento raso na saída, proteção mecânica, acesso para limpeza e segurança das tampas e taludes junto ao gramado. Inspecionar telas, grelha e erosão depois de chuvas fortes.

Referências de concepção — [local e extravasão do jardim, UConn](https://rgapp.nemo.uconn.edu/pages/design) e [proteção do reservatório, Snohomish County](https://www.snohomishcountywa.gov/6967/Rainwater-Collection-Systems). Confirmar os critérios locais com o responsável técnico.

Fontes — [coleção de chuva, CDC](https://www.cdc.gov/drinking-water/about/collecting-rainwater-and-your-health-an-overview.html) e [jardins de chuva, Universidade de Minnesota](https://extension.umn.edu/garden-and-home/yard-and-garden/lawns-and-landscapes-in-minnesota/rain-gardens).


## Reservas de água

| Elemento | Volume nominal | Situação e uso |
|---|---:|---|
| Caixa superior | 1.000 L | Prevista no memorial original. Distribuição de água fria |
| Boiler | 500 L | Previsto no memorial. Acumulação de água quente |
| P1 | 5.000 L | Proposta de reserva inferior exclusiva para água potável. B1 recalca para a caixa superior e B4 alimenta H17 |
| C1 | 20.000 L | Proposta de cisterna de chuva. B2 atende ao lago e ao tanque sob condição de qualidade. B2H fica tampado |
| Tanque de tilápias | ≈ 9.000 L | Água do cultivo. Não integra a reserva da casa |

**Capacidade nominal proposta de água fria potável de 6.000 L**, somando o nível inferior e o superior. O boiler e a cisterna de chuva ficam fora dessa soma. Autonomia depende de ocupação, consumo e reposição. Com falta de energia e sem recalque, não se deve contar com toda a reserva inferior por gravidade.

A estimativa herdada de 210 m² de captação, 100 mm de precipitação e rendimento de 80% resulta em **16.800 L**. Trata-se de volume potencial captado. A escolha de 20.000 L para C1 deixa 3.200 L adicionais com a cisterna inicialmente vazia nesse cenário. É uma hipótese para estudar espaço. Recalcular com chuva local, estiagem, consumo, volume disponível antes de cada evento e área realmente conectada.

**Separação das redes.** P1 e C1 não compartilham bomba nem coletor de distribuição. A chuva passa por tratamento a especificar antes de armazenar e usar. Ver [Lei 14.546/2023, art. 2º, art. 49-A, §§ 1º e 3º](https://legis.senado.gov.br/norma/36946194/publicacao/36946499). Não há transferência de água ou dejetos entre o galinheiro, o TEvap, o lago e as tilápias. As saídas B2L e B2T são pontos de reposição propostos, condicionados à análise de qualidade e ao projeto de tratamento e proteção contra retorno para cada uso. B2 não substitui filtragem, recirculação nem aeração.

**O que ainda falta dimensionar.** Confirmar origem da água potável, número de usuários, consumo diário, intervalo de reposição, histórico de chuva, vazões de pico, alturas manométricas, perdas, controles de nível, proteção contra trabalho a seco, extravasores e manutenção. Os trajetos e os cortes são diagramas. Conferir escavações, interferências, separação do sistema sanitário, distâncias às fundações e acesso seguro de crianças a corpos d’água com profissionais habilitados antes da obra.

## Acesso à torre pelos fundos

Na R10 havia uma veneziana voltada para a cobertura, sem via de manutenção representada. Desde a R11, a escada técnica externa fica na fachada sul, com afastamento para vencer o poço inglês e o beiral. A caixa de 1.000 L e o boiler de 500 L permanecem na torre. A escada interna fica no eixo central da casa.

- **Uso normal** · [Cena 15](Perspectivas/S15.jpg) com parte da vegetação omitida para leitura. O terreno está em −0,15 m. O primeiro degrau fixo fica em +2,37 m, a 2,52 m do terreno. O painel com chave cobre a parte baixa. O módulo inferior é guardado fora do alcance de crianças.
- **Manutenção** · [Cena 20](Perspectivas/S20.jpg) com o painel omitido e o módulo inferior de encaixe na base própria, fora da grelha. É uma reserva de espaço para um conjunto a projetar. Não improvisar transição entre escadas soltas.
- **Desembarque** · [Cena 16](Perspectivas/S16.jpg) e folha 11. Patamar vazado em +7,59 m, a 7,74 m do terreno, guarda-corpo, portinhola e porta com veneziana e fechadura. A porta abre para dentro da torre. A [cena 21](Perspectivas/S21.jpg) mostra o apoio da caixa sobre o boiler em corte.
- **Conferências** · o topo da tampa está em +9,629 m e a face inferior do chapim em +9,85 m. Restam cerca de 22 cm verticais. Resolver retirada da tampa, limpeza e eventual troca da caixa, inclusive estudando fechamento superior removível. Conferir a circulação ao redor do boiler. O modelo não comprova segurança infantil nem acesso seguro para trabalho.

Para trabalho em altura, avaliar os meios de acesso prioritários, necessidade de escada vertical, bloqueio, suporte estrutural, proteção contra quedas e resgate com profissional habilitado. Ver [NR-35, Anexo III, itens 4 e 5](https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-35-atualizada-2025-1.pdf#page=16).

### Acesso à cobertura · R16

[Ver as quatro vistas no guia](Abrir.html#telhado) · [Planta de cobertura](Plantas.pdf#page=5) · [Elevação sul](Plantas.pdf#page=11) · [Patamar ampliado em 1/25](Plantas.pdf#page=23)

A **escada dos fundos** chega à portinhola do patamar. O primeiro degrau fixo e o bloqueio inferior foram preservados. A posição da porta da torre permite manter as visitas à caixa independentes do acesso à cobertura. A ampliação acrescenta 2,56 m para oeste, cerca de 3,82 m² de piso. O novo retângulo mede 5,50 × 1,49 m e tem cerca de 8,20 m² brutos.

| Posição | O que o desenho prevê | Onde conferir |
|---|---|---|
| Chegada | Patamar com piso vazado, guarda-corpo e rodapé. A porta da caixa gira para dentro. | [F54](Perspectivas/F54.jpg) |
| Extremidade oeste | Portão de correr com trava, recolhido ao lado da torre quando aberto. Soleira no encontro do piso horizontal com o trecho inclinado, em +7,59 m. | [S32](Perspectivas/S32.jpg) |
| T1 | A faixa longitudinal segue o caimento de 10° ao norte. A primeira travessa fica diante dos três coletores de água quente. | [F55](Perspectivas/F55.jpg) |
| T2 e T3 | Em T2, o eixo se desloca 12 cm para oeste para contornar a faixa translúcida. T3 passa antes da fileira deitada. A rota termina antes da calha. | [S31](Perspectivas/S31.jpg) |

A largura de **0,90 m** está representada em projeção horizontal. A medida útil precisa ser verificada entre ferragens, guias, proteções e equipamentos. O desenho prevê grelha metálica antiderrapante com apoios independentes da pele da telha. As bordas coloridas são sinalização gráfica. Não representam linhas de vida ou ancoragens certificadas.

**Alcance e troca de módulos.** A proposta aproxima a equipe dos coletores e das fileiras centrais. Não dá acesso manual a toda a superfície. A menor distância horizontal dos módulos FV 01 a 03 até a travessa T1 é 3,03 m. Consulte as distâncias individuais na seção Telhado do guia. O cálculo compara os retângulos projetados de cada módulo e das seis partes do piso, sem avaliar obstáculos ou alcance humano. Para limpeza, avaliar primeiro meios que evitem a subida e seguir o manual dos fabricantes. Para as fileiras distantes, especialmente a primeira ao sul e as extremidades, reservar acesso complementar por plataforma adequada, com área de estabilização e alcance a verificar no terreno. Projetar o içamento separado de módulos e ferramentas. Não transportar placas pela escada nem usar as telhas, placas, coletores ou superfícies translúcidas como piso.

**Antes de executar**

- Um responsável habilitado deve comparar os meios de acesso e verificar a estrutura, ações de vento, cargas concentradas, consoles, inclinação e aderência do piso, compatibilidade dos metais, drenagem e impermeabilização. As peças de apoio mostram a intenção espacial.
- Projetar a proteção contínua desde a subida, antes da abertura do portão, nos cruzamentos, nos extremos e junto a superfícies frágeis. Priorizar proteção coletiva. Definir ancoragens, restrição de acesso, análise de risco, suspensão por condições climáticas e resgate. O guarda-corpo do patamar não foi dimensionado para ancoragem. A passarela está **sem proteção lateral executiva**.
- Compatibilizar a instalação elétrica fotovoltaica e a hidráulica solar com a rota. A operação e a manutenção dependem de procedimentos específicos de segurança elétrica e térmica, equipe habilitada e orientações dos fabricantes.
- A distribuição em planta conserva 46 módulos em pé e 5 deitados, de 600 Wp cada, totalizando 30,6 kWp de placa. Há pontos a apenas 8,5 cm do limite teórico da cobertura. Afastamentos úteis dos rufos são ainda menores. Rever fixações, bordas, faixas de segurança, exigências locais, drenagem, incidência de sombras da torre e do guarda-corpo, corredores de emergência e acesso para substituição. Se necessário, reduzir o número de módulos. A produção e os recuos ainda não foram validados.

Referências para o projeto profissional · [NR-35, trabalho em altura](https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-35-atualizada-2025.pdf) e [alteração do Anexo III, Portaria MTE 1.259/2026](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/inspecao-do-trabalho/seguranca-e-saude-no-trabalho/sst-portarias/2026-1/portaria-mte-no-1-259-alteracao-do-anexo-iii-da-nr-35.pdf/view). Conferir o texto vigente na data de execução. Este estudo não libera o acesso nem substitui os projetos executivos.


## Esgoto e tratamento proposto

A [cena 18](Perspectivas/S18.jpg) mostra a rede sem o terreno. Compare [19 · C + I](Perspectivas/S19.jpg), [23 · A + D](Perspectivas/S23.jpg) e [26 · B + I](Perspectivas/S26.jpg). O ramal do antigo Social 2 acompanha a posição do vaso junto à parede do salão na opção C. As coleções HS ficam excluídas das vistas arquitetônicas. No Outliner da cena técnica, expanda HS para isolar o setor. Ver [redes.json](Fontes/redes.json) e folhas 09, 12, 13 e 16. A letra F no JSON identifica os ramais do térreo C. O código C da rede identifica a cozinha e a lavanderia.

| Cor | Percurso no modelo | Situação |
|---|---|---|
| Terracota | Vasos do Q1, Social 1, suíte 3, lavabo e suíte master → coletor → CI 01 a CI 05 → tanque de evapotranspiração | Rede exclusiva dos vasos. Sem saída para os corpos de água |
| Verde-azulado | Banhos, banheira de casal e lavatórios → CB 2 | Destino proposto para estudo |
| Verde-azulado | Pias da cozinha e gourmet → caixa de gordura. Lavanderia entra depois → CB 1 | O círculo CB 3 junto ao lago fica sem ligação |
| Violeta | Reservas de ventilação | Terminações acima da cobertura por resolver |
| Âmbar | Oficina e garagem → reserva para poço e recalque | Espera isolada. Verificar contaminantes, separação e destino apropriado |

### Corte do tanque de evapotranspiração

A bacia sob as bananeiras tem 8,00 × 2,40 m externos. O modelo tem fundo e laterais impermeabilizados, galeria central em arco e acesso de inspeção representado. A entrada vem da CI 05 com eixo final em −1,313 m. Do terreno até o fundo interno, há 1,50 m de leito. A proposta ilustra 40 cm de solo, 30 cm de areia, 30 cm de brita e 50 cm de recepção. A base chega a −1,784 m. Ver [vista geral](Perspectivas/S17.jpg), [aproximação](Perspectivas/S22.jpg) e folha 10.

**Posição a revisar antes da obra.** Existem só 3,70 m em planta entre as bordas externas do TEvap e do tanque das tilápias. Essa é a implantação herdada e não um afastamento aprovado. Rever localização e tecnologia com responsável técnico à luz das condições sanitárias locais, do solo, do lençol freático, das chuvas, do número de moradores e das distâncias até água, construções e divisas. O sistema não se comunica com a rede de chuva, a potável, o lago, o galinheiro ou as tilápias.

Cotas e espessuras são hipóteses para visualização. Dimensionar capacidade de tratamento, contingência de sobrecarga, acessos, ventilação, diâmetros, caixas, desconectores, declividades e passagem de tubos pela estrutura do subsolo. Avaliar separadamente a viabilidade de receber as águas cinzas nos círculos de bananeiras. Referência de conceito [Sepúlveda e colaboradores, estudo de caso de Florestal, MG](https://anais.eneds.org.br/index.php/eneds/article/view/727). Não utilizar os desenhos para executar a instalação.

## Como navegar no Blender

A cena 01 abre no quadro 45, na entrada do banho privativo da suíte 3. A cena 03 mostra a planta padrão. As cenas 24 e 25 são a alternativa B. Veja o banho master em F17 e F50, a escada em F41, a despensa em F47, o lago em F48 e a horta em F49. F51 e F52 mostram o jardim. F53 mostra a manutenção da bomba. As cenas 27 e 28 mostram a lâmina de referência e o corte do sistema. Se necessário, use o menu **View → Cameras → Active Camera** ou o zero do teclado numérico. As setas mudam o quadro. A cena 01 é um índice de tomadas independentes. A cena 08 tem apenas uma câmera com movimento contínuo dentro de cada trecho. Use a linha do tempo para parar e observar detalhes. Entre ambientes distantes há cortes, sem atravessar paredes. Nenhum vídeo foi exportado.

| Cena | Conteúdo |
|---|---|
| 01 | R17 PRINCIPAL · Social + Suíte 3 · 57 vistas |
| 02 | Subsolo |
| 03 | Térreo C · social e suíte 3 |
| 04 | Mezanino I · banho de casal |
| 05 | Cobertura |
| 06 | Explodida |
| 07 | Implantação |
| 08 | Passeio manual  ·  câmera única |
| 09 | Escada interna · três níveis |
| 10 | ALT · Social A · dois banheiros |
| 11 | ALT · Suíte D · duas duchas |
| 12 | ALT · Térreo A · planta |
| 13 | ALT · Mezanino D · planta |
| 14 | Água  ·  reservas em corte |
| 15 | Fundos · acesso fechado |
| 16 | Torre · porta e patamar |
| 17 | TEvap · corte subterrâneo |
| 18 | Implantação · redes enterradas |
| 19 | Ramais · C + I |
| 20 | Serviço · módulo encaixado |
| 21 | Torre · caixa e boiler em corte |
| 22 | TEvap · detalhe das camadas |
| 23 | ALT · Ramais · A + D |
| 24 | ALT · B · social único |
| 25 | ALT · Térreo B · planta |
| 26 | ALT · Ramais · B + I |
| 27 | JC1 · chuva na cota da grelha |
| 28 | E1 · extravasor e caminho de segurança |
| 29 | B3 · corte da estação de emergência |
| 30 | Rua Norte · duas esperas no lote |
| 31 | Cobertura · acesso e três travessas |
| 32 | Patamar · torre e saída oeste |
| 33 | H17 e E17 · pontos de serviço |
| 34 | QDG · identificação dos setores |
| 35 | Torre · dois percursos independentes |

### Percurso manual · cena 08

| Quadros | Ambiente |
|---|---|
| 1–192 | O portal |
| 193–576 | Alameda |
| 577–986 | Aproximação a pé |
| 987–1238 | A casa e a varanda |
| 1239–1478 | Salão e galeria |
| 1479–1670 | Social 1 |
| 1671–1862 | Cozinha | despensa fechada |
| 1863–2054 | Dentro da despensa |
| 2055–2246 | Varanda gourmet |
| 2247–2438 | Closet do quarto 1 |
| 2439–2630 | Quarto 2 e closet |
| 2631–2822 | Suíte 3 | quarto |
| 2823–3014 | Closet do quarto 3 |
| 3015–3206 | Suíte 3 | banho |
| 3207–3398 | Escada interna |
| 3399–3590 | Mezanino | música |
| 3591–3830 | Cinema no mezanino |
| 3831–4022 | Suíte master |
| 4023–4214 | Closet | espelho |
| 4215–4406 | Closet da suíte |
| 4407–4646 | Banho com vista |
| 4647–4838 | Prateleiras da garagem |
| 4839–5030 | Oficina |
| 5031–5222 | Escritório e visor do lago |
| 5223–5414 | Lago e deck |
| 5415–5606 | Lago | fundos |
| 5607–5798 | Horta e varanda |
| 5799–5990 | Tanque e galinheiro |
| 5991–6182 | O galinheiro |
| 6183–6374 | O piquete das cabras |
| 6375–6566 | Gramado |
| 6567–6758 | Jardim de chuva |
| 6759–7046 | Clareira |
| 7047–7358 | Vista do conjunto |

### Catálogo de imagens

As vistas F54, F55, S31 e S32 mostram o acesso técnico. A antiga interpretação da torre com IA foi retirada da galeria ativa. Prefira os originais para verificar a cobertura.

Os códigos F indicam o quadro da cena 01. Os códigos S indicam a cena correspondente. As imagens no diretório Estudos são interpretações fotográficas feitas com IA a partir de renders da casa, incluindo estudos reaproveitados da fachada, praça e cinema. Podem mudar folhagem, texturas, esquadrias e detalhes. Use CAD e Blender para medidas.

| Código | Vista | Imagem |
|---|---|---|
| F01 | O portal | [Blender](Perspectivas/F01.jpg) |
| F02 | Alameda · lado direito | [Blender](Perspectivas/F02.jpg) |
| F03 | Chegada ao sítio | [Blender](Perspectivas/F03.jpg) |
| F04 | O piquete das cabras | [Blender](Perspectivas/F04.jpg) |
| F05 | O galinheiro | [Blender](Perspectivas/F05.jpg) |
| F06 | O gradil junto à mata | [Blender](Perspectivas/F06.jpg) |
| F07 | A casa e a varanda | [Blender](Perspectivas/F07.jpg) · [Estudo](Estudos/Casa.png) |
| F08 | Varanda gourmet | [Blender](Perspectivas/F08.jpg) |
| F09 | Salão e galeria | [Blender](Perspectivas/F09.jpg) |
| F10 | Cozinha · despensa fechada | [Blender](Perspectivas/F10.jpg) · [Estudo](Estudos/Cozinha.png) |
| F11 | Closet do quarto 1 | [Blender](Perspectivas/F11.jpg) |
| F12 | Quarto 2 e closet | [Blender](Perspectivas/F12.jpg) |
| F13 | Closet do quarto 3 | [Blender](Perspectivas/F13.jpg) |
| F14 | Cinema no mezanino | [Blender](Perspectivas/F14.jpg) · [Estudo](Estudos/Cinema.png) |
| F15 | Suíte master | [Blender](Perspectivas/F15.jpg) |
| F16 | Closet da suíte | [Blender](Perspectivas/F16.jpg) |
| F17 | Suíte · banho de casal e ducha aberta | [Blender](Perspectivas/F17.jpg) · [Estudo](Estudos/Banho.png) |
| F18 | Prateleiras da garagem | [Blender](Perspectivas/F18.jpg) |
| F19 | Oficina | [Blender](Perspectivas/F19.jpg) |
| F20 | Escritório e visor do lago | [Blender](Perspectivas/F20.jpg) |
| F21 | Lago e deck | [Blender](Perspectivas/F21.jpg) |
| F22 | Vista do conjunto | [Blender](Perspectivas/F22.jpg) |
| F23 | Vídeo · sofá e acesso | [Blender](Perspectivas/F23.jpg) |
| F24 | Estar e varanda | [Blender](Perspectivas/F24.jpg) |
| F25 | Testada · bloco e chapim | [Blender](Perspectivas/F25.jpg) |
| F26 | Circulação do closet 2 | [Blender](Perspectivas/F26.jpg) |
| F27 | Recuo da rua | [Blender](Perspectivas/F27.jpg) |
| F28 | Social 1 · uso comum | [Blender](Perspectivas/F28.jpg) |
| F29 | Suíte 3 · banho privativo | [Blender](Perspectivas/F29.jpg) |
| F30 | Clareira · chegada | [Blender](Perspectivas/F30.jpg) · [Estudo](Estudos/Praca.png) |
| F31 | Clareira · do banco | [Blender](Perspectivas/F31.jpg) |
| F32 | Gramado livre | [Blender](Perspectivas/F32.jpg) |
| F33 | Gramado · jogos | [Blender](Perspectivas/F33.jpg) |
| F34 | Tanque e galinheiro | [Blender](Perspectivas/F34.jpg) |
| F35 | Tanque · implantação | [Blender](Perspectivas/F35.jpg) |
| F36 | Casal · dois encostos | [Blender](Perspectivas/F36.jpg) |
| F37 | Alameda · pedestres | [Blender](Perspectivas/F37.jpg) |
| F38 | Praça · sob as copas | [Blender](Perspectivas/F38.jpg) |
| F39 | Suíte 3 · cama de solteiro e mesa | [Blender](Perspectivas/F39.jpg) |
| F40 | Galeria · sofá e teclado | [Blender](Perspectivas/F40.jpg) · [Estudo](Estudos/Mezanino.png) |
| F41 | Escada · térreo e mezanino | [Blender](Perspectivas/F41.jpg) · [Estudo](Estudos/Escada.png) |
| F42 | Closet · espelho de corpo inteiro | [Blender](Perspectivas/F42.jpg) · [Estudo](Estudos/Closet.png) |
| F43 | Suíte · vaso e exaustão | [Blender](Perspectivas/F43.jpg) |
| F44 | Suíte · bancada de duas cubas | [Blender](Perspectivas/F44.jpg) |
| F45 | Suíte 3 · porta para o banho | [Blender](Perspectivas/F45.jpg) · [Estudo](Estudos/Suite3.png) |
| F46 | Social 1 · grelha de exaustão e saída | [Blender](Perspectivas/F46.jpg) |
| F47 | Despensa · circulação interna | [Blender](Perspectivas/F47.jpg) |
| F48 | Lago · dos fundos para a casa | [Blender](Perspectivas/F48.jpg) · [Estudo](Estudos/Lago.png) |
| F49 | Horta · canteiros e varanda gourmet | [Blender](Perspectivas/F49.jpg) · [Estudo](Estudos/Horta.png) |
| F50 | Suíte · uma lâmina de vidro | [Blender](Perspectivas/F50.jpg) |
| F51 | Jardim de chuva · borda do pomar | [Blender](Perspectivas/F51.jpg) |
| F52 | Jardim de chuva · entrada protegida | [Blender](Perspectivas/F52.jpg) |
| F53 | Jardim · painel e acesso à bomba | [Blender](Perspectivas/F53.jpg) |
| F54 | Torre · extensão oeste e portão | [Blender](Perspectivas/F54.jpg) |
| F55 | Passarela · primeira travessa e coletores | [Blender](Perspectivas/F55.jpg) |
| F56 | Torre · água e tomada de serviço | [Blender](Perspectivas/F56.jpg) |
| F57 | Térreo · quadro geral no corredor | [Blender](Perspectivas/F57.jpg) |
| S02 | Subsolo | [Blender](Perspectivas/S02.jpg) |
| S03 | Térreo C · social e suíte 3 | [Blender](Perspectivas/S03.jpg) |
| S04 | Mezanino I · banho de casal | [Blender](Perspectivas/S04.jpg) |
| S05 | Cobertura | [Blender](Perspectivas/S05.jpg) |
| S06 | Explodida | [Blender](Perspectivas/S06.jpg) |
| S07 | Implantação | [Blender](Perspectivas/S07.jpg) |
| S09 | Escada interna · três níveis | [Blender](Perspectivas/S09.jpg) |
| S10 | ALT · Social A · dois banheiros | [Blender](Perspectivas/S10.jpg) |
| S11 | ALT · Suíte D · duas duchas | [Blender](Perspectivas/S11.jpg) |
| S12 | ALT · Térreo A · planta | [Blender](Perspectivas/S12.jpg) |
| S13 | ALT · Mezanino D · planta | [Blender](Perspectivas/S13.jpg) |
| S14 | Água  ·  reservas em corte | [Blender](Perspectivas/S14.jpg) |
| S15 | Fundos · acesso fechado | [Blender](Perspectivas/S15.jpg) |
| S16 | Torre · porta e patamar | [Blender](Perspectivas/S16.jpg) |
| S17 | TEvap · corte subterrâneo | [Blender](Perspectivas/S17.jpg) |
| S18 | Implantação · redes enterradas | [Blender](Perspectivas/S18.jpg) |
| S19 | Ramais · C + I | [Blender](Perspectivas/S19.jpg) |
| S20 | Serviço · módulo encaixado | [Blender](Perspectivas/S20.jpg) |
| S21 | Torre · caixa e boiler em corte | [Blender](Perspectivas/S21.jpg) |
| S22 | TEvap · detalhe das camadas | [Blender](Perspectivas/S22.jpg) |
| S23 | ALT · Ramais · A + D | [Blender](Perspectivas/S23.jpg) |
| S24 | ALT · B · social único | [Blender](Perspectivas/S24.jpg) |
| S25 | ALT · Térreo B · planta | [Blender](Perspectivas/S25.jpg) |
| S26 | ALT · Ramais · B + I | [Blender](Perspectivas/S26.jpg) |
| S27 | JC1 · chuva na cota da grelha | [Blender](Perspectivas/S27.jpg) |
| S28 | E1 · extravasor e caminho de segurança | [Blender](Perspectivas/S28.jpg) |
| S29 | B3 · corte da estação de emergência | [Blender](Perspectivas/S29.jpg) |
| S30 | Rua Norte · duas esperas no lote | [Blender](Perspectivas/S30.jpg) |
| S31 | Cobertura · acesso e três travessas | [Blender](Perspectivas/S31.jpg) |
| S32 | Patamar · torre e saída oeste | [Blender](Perspectivas/S32.jpg) |
| S33 | H17 e E17 · pontos de serviço | [Blender](Perspectivas/S33.jpg) |
| S34 | QDG · identificação dos setores | [Blender](Perspectivas/S34.jpg) |
| S35 | Torre · dois percursos independentes | [Blender](Perspectivas/S35.jpg) |

## Histórico e manutenção

- [Site da casa](https://filiperochalopes.github.io/projeto-casa/) e [repositório](https://github.com/filiperochalopes/projeto-casa). A branch main publica a pasta raiz. A [R12](https://github.com/filiperochalopes/projeto-casa/tree/44eb12145c8a54161d2a25031ee6d4faed96dda2) guarda a situação anterior à revisão de duchas, despensa, escada e captação. Os arquivos são públicos. Evite incluir dados pessoais ou localização exata.
- Em cada revisão, editar Blender, dados, geradores e imagens afetadas em conjunto. Conferir o quadro inicial e as alternativas, abrir as pranchas geradas e inspecionar as diferenças antes de publicar. Os arquivos publicados ficam em main. Abrir.html também funciona offline.

- [R11](R11/Abrir-R11.html) conserva a configuração com social único e a banheira de casal. A [R10](R10/Abrir.html) preserva a versão anterior. O [memorial de origem](R11/Fontes/Base/Memorial-original.html) está junto da base v9.
- Mantenha os arquivos atuais na raiz da pasta. Para alterações, confira primeiro a opção C + I. As cenas de alternativa compartilham objetos com o modelo principal. Para editar apenas uma variante, duplique a geometria específica antes de modificá-la.
- [R17.json](Fontes/R17.json) registra as medidas de estudo. [geometria.json](Fontes/geometria.json) registra as vistas, cenas e trechos. O [script de revisão](Fontes/revisao17.py) reproduz a mudança de R16 para R17 no Blender 5.2. Os componentes paramétricos e os desenhos compartilham algumas medidas. Uma edição manual do arquivo Blender exige atualizar os desenhos e as vistas correspondentes.
- [plantas.py](Fontes/plantas.py) recompõe PDF, DXF, SVG e o índice das folhas com Python e ReportLab. [guia.py](Fontes/guia.py) lê os desenhos e [modelo.html](Fontes/modelo.html) e gera o memorial e o site. Use os comandos a partir da raiz. O primeiro comando prepara uma árvore separada da R16. O segundo gera uma cópia em Recriacao17, sem substituir o Blender de trabalho. O parâmetro --fotos refaz as perspectivas nessa cópia em equipamento com Metal. Os outros dois comandos atualizam os documentos da raiz.

~~~
git worktree add --detach ../referencia-r16 c0e29b3
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup ../referencia-r16/Casa-Sitio.blend -P Fontes/revisao17.py -- --fotos
# Depois de conferir e incorporar o modelo, as perspectivas e a geometria
python3 Fontes/plantas.py
python3 Fontes/guia.py
~~~
