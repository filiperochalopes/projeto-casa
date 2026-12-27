# Casa de sítio · Bahia

**R11  /  26 de dezembro de 2026  /  Estudo preliminar**

Abra [Abrir-R11.html](Abrir-R11.html) na própria pasta. O índice funciona offline. A pasta contém o [modelo principal](Casa-Sitio-R11.blend), o [caderno A3](Plantas-R11.pdf) e os arquivos-fonte. Ao transferir o projeto, copie o diretório R11 inteiro.

## O que mudou

| Tema | Solução ativa | Opção preservada |
|---|---|---|
| Social do térreo | B · banheiro único de 4,60 × 2,15 m | A · duas unidades com acessos separados |
| Banho da suíte | I · banheira de casal junto à janela e uma ducha | D · duas duchas opostas, sem banheira |
| Entrada | Duas folhas curvas de madeira com serralheria escura, pilares de pedra e duas luminárias | Cena 09 com viga revestida de pedra |
| Jardim | Três ciprestes à direita, clareira circular, área livre para brincar | Situação anterior no arquivo-base v9 |
| Produção | Tilápias nos fundos, próximas das bananeiras e do galinheiro | Local anterior liberado para o gramado |
| Água | Duas reservas inferiores e duas bombas independentes | A v9 só indicava a tampa da cisterna pluvial |
| Navegação | Uma câmera de percurso e 38 fixas | O roteiro antigo permanece apenas no arquivo-base |

## Plantas e orientação

| Folha | Conteúdo | Arquivos editáveis |
|---|---|---|
| 01 | Implantação | [DXF](CAD/01-Implantacao.dxf) · [SVG](Plantas/01-Implantacao.svg) |
| 02 | Subsolo | [DXF](CAD/02-Subsolo.dxf) · [SVG](Plantas/02-Subsolo.svg) |
| 03 | Térreo   /   Social B | [DXF](CAD/03-Terreo-B.dxf) · [SVG](Plantas/03-Terreo-B.svg) |
| 04 | Mezanino   /   Suíte I | [DXF](CAD/04-Mezanino-I.dxf) · [SVG](Plantas/04-Mezanino-I.svg) |
| 05 | Cobertura | [DXF](CAD/05-Cobertura.dxf) · [SVG](Plantas/05-Cobertura.svg) |
| 06 | Térreo   /   Social A | [DXF](CAD/06-Terreo-A.dxf) · [SVG](Plantas/06-Terreo-A.svg) |
| 07 | Mezanino   /   Suíte D | [DXF](CAD/07-Mezanino-D.dxf) · [SVG](Plantas/07-Mezanino-D.svg) |
| 08 | Reservas e recalque | [DXF](CAD/08-Agua.dxf) · [SVG](Plantas/08-Agua.svg) |
| 09 | Redes enterradas | [DXF](CAD/09-Esgoto.dxf) · [SVG](Plantas/09-Esgoto.svg) |
| 10 | Fossa de evapotranspiração | [DXF](CAD/10-TEvap.dxf) · [SVG](Plantas/10-TEvap.svg) |
| 11 | Acesso à caixa superior | [DXF](CAD/11-Acesso.dxf) · [SVG](Plantas/11-Acesso.svg) |
| 12 | Ramais da casa | [DXF](CAD/12-Ramais-BI.dxf) · [SVG](Plantas/12-Ramais-BI.svg) |
| 13 | Ramais da casa | [DXF](CAD/13-Ramais-AD.dxf) · [SVG](Plantas/13-Ramais-AD.svg) |
| 14 | Banho da suíte   /   dois lugares | [DXF](CAD/14-Banho-Casal.dxf) · [SVG](Plantas/14-Banho-Casal.svg) |

- Terreno de 60 × 80 m, com 4.800 m². Norte na parte inferior da planta, na rua. Leste à esquerda de quem entra. A referência (0,0) é o canto interno sudeste da casa.
- O desenho adota X crescente para oeste e Y crescente para norte, para baixo na tela. Blender usa (X, −Y, Z) em metros. DXF usa (1.000 × X, −1.000 × Y) em milímetros. As plantas em coordenadas do lote têm a mesma origem. Os detalhes de corte e elevação das folhas 10 e 11 usam eixos locais.
- DXF ASCII R12 em escala real. Se o leitor pedir unidade, selecione milímetros. A frente mede 60.000 unidades. Cotas grafadas em metros com linhas e textos independentes, sem vínculo automático. Acentos simplificados no DXF para compatibilidade. Use o PDF em A3 a 100% para conferir a escala gráfica.
- Os desenhos são uma reconstituição vetorial da geometria e das medidas do estudo. Esquadrias, mobiliário, símbolos, folgas e giros de portas requerem conferência. As folhas 01 e 08 usam 1:400. A folha 05 usa 1:125, a 09 usa 1:200, as folhas 10 e 11 usam 1:50 e a 14 usa 1:25. As demais usam 1:100.
- As camadas A-PAREDES, A-PORTAS, A-VIDROS, A-MOBILIARIO, A-LOUCAS, A-AMBIENTES, A-COTAS, L-VEGETACAO, H-POTAVEL, H-PLUVIAL, H-ESGOTO, H-CINZAS, H-VENT e H-ESPERA permitem alterações separadas. Sobreponha 03 e 06 ou 04 e 07 sem mover a origem.

## Ambientes e escala

| Ambiente | Dimensões e decisões |
|---|---|
| Térreo | Corpo de 12,00 × 17,50 m com paredes externas, varanda e gourmet à parte. Piso de referência 0,00 m, terreno a −0,15 m |
| Subsolo | −2,95 m. Rampa de 6,10 × 15,00 m, duas vagas, oficina, depósito, casa técnica e escritório com visor de 3,60 × 1,40 m para o lago |
| Mezanino | +2,95 m. Sala de vídeo, galeria, lavabo, rouparia, suíte e vazio sobre o salão |
| Social B | Área geométrica de 9,89 m². Duas cubas, porta de correr com 0,90 m livres, banco no banho e barras. O giro de 1,50 m representa uma intenção de layout. Acessibilidade ainda não verificada |
| Suíte I | Envoltória de 4,50 × 3,60 m incluindo o nicho sanitário. Banheira para dois de 1,90 × 1,35 m com dois encostos. Borda a 0,61 m e peitoril a 0,41 m. Uma ducha em box de 0,95 × 1,35 m. São 0,80 m da borda ao vidro e 0,881 m até a bancada. Bica junto à janela |
| Suíte D | Área de banho de 3,20 × 1,35 m, uma ducha de cada lado, dois painéis e vão central de 1,10 m |
| Closets | Q1 tem cerca de 1,39 × 1,35 m diante das prateleiras. Q2 e Q3 têm 0,93 m de passagem e são os mais estreitos. A suíte tem cerca de 1,14 m entre frentes. Alvenaria com interiores abertos em madeira |
| Despensa e garagem | Estantes abertas de alvenaria. Despensa com cerca de 4,47 × 0,58 m de prateleiras. Na garagem, prateleiras de cerca de 5,86 × 0,60 m |

A banheira de casal cabe em planta, com os dois assentos lado a lado. Ver folha 14 e quadros [17](Perspectivas/F17.jpg) e [36](Perspectivas/F36.jpg). É um modelo conceitual, sem marca nem capacidade útil definidas. O casco em posição de uso é mais largo que a passagem de 0,80 m pelo closet. Conferir dimensões da peça embalada, rotação e sequência de montagem. Estudar a entrada antes de instalar os caixilhos. Validar aquecimento e demanda de água, acesso ao motor e sifão e circuitos elétricos. Não se estima o peso pelo volume externo da banheira. Antes de comprar, conferir peso cheio, suporte estrutural, acesso para montagem, escoamento, impermeabilização, limpeza, segurança do vidro e privacidade da janela. O social B concentra as louças e elimina uma divisória, sem orçamento comparativo de execução.

## Terreno e materiais

- Frente e laterais em blocos aparentes de concreto com pilaretes e chapim. Mureta e gradil no fundo. Entrada em V com 6,18 m entre a testada e o eixo do portão. Folhas de cumaru, ferragens escuras e pedra nos pilares. Conferir a manobra do veículo real.
- Acesso de pedestres preservado à esquerda. Três ciprestes em X = 12,50 m e Y = 36,50, 40,50 e 44,50 m. Praça do pomar centrada em (−9,00, 36,00), com 6,40 m de diâmetro, piso de pedra, fonte de 1,76 m e banco de cumaru de 2,00 m. Uma frutífera foi deslocada para a borda e ampliada para dar sombra.
- Área de brincar sugerida de 9 × 10 m com traves móveis. O tracejado do CAD indica a área de uso. O gramado continua aberto. Os animais no modelo são referências visuais.
- Tilápias em tanque de 4,50 × 3,50 m no fundo. O memorial indica cerca de 9.000 L operacionais. O lago de banho junto ao escritório permanece independente. O memorial anterior estimava cerca de 30 m² de banho e 45 m² de regeneração, sem volume útil confirmado.
- Paredes em tijolo de solo-cimento aparente, caixilhos grafite, vidro, madeira e estrutura metálica. Concreto polido nas áreas secas. Microcimento nas áreas molhadas e piso antiderrapante no box. Cobertura principal de uma água a 10°, com 51 módulos de 600 Wp (30,6 kWp nominais) e três coletores térmicos. Compatibilizar áreas, sombreamento e estrutura.

## Reservas de água

| Elemento | Volume nominal | Situação e uso |
|---|---:|---|
| Caixa superior | 1.000 L | Prevista no memorial original. Distribuição de água fria |
| Boiler | 500 L | Previsto no memorial. Acumulação de água quente |
| P1 | 5.000 L | Proposta de reserva inferior exclusiva para água potável. B1 recalca para a caixa superior |
| C1 | 20.000 L | Proposta de cisterna de chuva. B2 atende dois ramais distintos de reposição condicionada do lago e do tanque |
| Tanque de tilápias | ≈ 9.000 L | Água do cultivo. Não integra a reserva da casa |

**Capacidade nominal proposta de água fria potável de 6.000 L**, somando o nível inferior e o superior. O boiler e a cisterna de chuva ficam fora dessa soma. Autonomia depende de ocupação, consumo e reposição. Com falta de energia e sem recalque, não se deve contar com toda a reserva inferior por gravidade.

A estimativa herdada de 210 m² de captação, 100 mm de precipitação e rendimento de 80% resulta em **16.800 L**. Trata-se de volume potencial captado. A escolha de 20.000 L para C1 deixa 3.200 L adicionais com a cisterna inicialmente vazia nesse cenário. É uma hipótese para estudar espaço. Recalcular com chuva local, estiagem, consumo, volume disponível antes de cada evento e área realmente conectada.

**Separação das redes.** P1 e C1 não compartilham bomba nem coletor de distribuição. A chuva passa por tratamento a especificar antes de armazenar e usar. Ver [Lei 14.546/2023, art. 2º, art. 49-A, §§ 1º e 3º](https://legis.senado.gov.br/norma/36946194/publicacao/36946499). Não há transferência de água ou dejetos entre o galinheiro, o TEvap, o lago e as tilápias. As saídas B2L e B2T são pontos de reposição propostos, condicionados à análise de qualidade e ao projeto de tratamento e proteção contra retorno para cada uso. B2 não substitui filtragem, recirculação nem aeração.

**O que ainda falta dimensionar.** Confirmar origem da água potável, número de usuários, consumo diário, intervalo de reposição, histórico de chuva, vazões de pico, alturas manométricas, perdas, controles de nível, proteção contra trabalho a seco, extravasores e manutenção. Os trajetos e os cortes são diagramas. Conferir escavações, interferências, separação do sistema sanitário, distâncias às fundações e acesso seguro de crianças a corpos d’água com profissionais habilitados antes da obra.

## Acesso à torre pelos fundos

Na R10 havia uma veneziana voltada para a cobertura, sem via de manutenção representada. Na R11 a escada externa fica na fachada sul, com afastamento para vencer o poço inglês e o beiral. A caixa de 1.000 L e o boiler de 500 L permanecem na torre. A circulação interna da casa não mudou.

- **Uso normal** · [Cena 15](Perspectivas/S15.jpg) com parte da vegetação omitida para leitura. O terreno está em −0,15 m. O primeiro degrau fixo fica em +2,37 m, a 2,52 m do terreno. O painel com chave cobre a parte baixa. O módulo inferior é guardado fora do alcance de crianças.
- **Manutenção** · [Cena 20](Perspectivas/S20.jpg) com o painel omitido e o módulo inferior de encaixe na base própria, fora da grelha. É uma reserva de espaço para um conjunto a projetar. Não improvisar transição entre escadas soltas.
- **Desembarque** · [Cena 16](Perspectivas/S16.jpg) e folha 11. Patamar vazado em +7,59 m, a 7,74 m do terreno, guarda-corpo, portinhola e porta com veneziana e fechadura. A porta abre para dentro da torre. A [cena 21](Perspectivas/S21.jpg) mostra o apoio da caixa sobre o boiler em corte.
- **Conferências** · o topo da tampa está em +9,629 m e a face inferior do chapim em +9,85 m. Restam cerca de 22 cm verticais. Resolver retirada da tampa, limpeza e eventual troca da caixa, inclusive estudando fechamento superior removível. Conferir a circulação ao redor do boiler. O modelo não comprova segurança infantil nem acesso seguro para trabalho.

Para trabalho em altura, avaliar os meios de acesso prioritários, necessidade de escada vertical, bloqueio, suporte estrutural, proteção contra quedas e resgate com profissional habilitado. Ver [NR-35, Anexo III, itens 4 e 5](https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-35-atualizada-2025-1.pdf#page=16).

## Esgoto e tratamento proposto

Selecione a [cena 18](Perspectivas/S18.jpg) para ver a rede sem o solo e sem a casa. As cenas [19](Perspectivas/S19.jpg) e [23](Perspectivas/S23.jpg) permitem comparar os ramais da opção B + I e da alternativa A + D. As coleções HS ficam excluídas das vistas arquitetônicas. No Outliner da cena técnica, expanda HS e isole o setor desejado. As coordenadas estão em [redes.json](Fontes/redes.json) e os traçados em CAD nas folhas 09, 12 e 13.

| Cor | Percurso no modelo | Situação |
|---|---|---|
| Terracota | Vasos do Q1, social, lavabo e suíte → coletor → CI 01 a CI 05 → tanque de evapotranspiração | Rede exclusiva dos vasos. Sem saída para os corpos de água |
| Verde-azulado | Banhos, banheira de casal e lavatórios → CB 2 | Destino proposto para estudo |
| Verde-azulado | Pias da cozinha e gourmet → caixa de gordura. Lavanderia entra depois → CB 1 | O círculo CB 3 junto ao lago fica sem ligação |
| Violeta | Reservas de ventilação | Terminações acima da cobertura por resolver |
| Âmbar | Oficina e garagem → reserva para poço e recalque | Espera isolada. Verificar contaminantes, separação e destino apropriado |

### Corte do tanque de evapotranspiração

A bacia sob as bananeiras tem 8,00 × 2,40 m externos. O modelo tem fundo e laterais impermeabilizados, galeria central em arco e acesso de inspeção representado. A entrada vem da CI 05 com eixo final em −1,313 m. Do terreno até o fundo interno, há 1,50 m de leito. A proposta ilustra 40 cm de solo, 30 cm de areia, 30 cm de brita e 50 cm de recepção. A base chega a −1,784 m. Ver [vista geral](Perspectivas/S17.jpg), [aproximação](Perspectivas/S22.jpg) e folha 10.

**Posição a revisar antes da obra.** Existem só 3,70 m em planta entre as bordas externas do TEvap e do tanque das tilápias. Essa é a implantação herdada e não um afastamento aprovado. Rever localização e tecnologia com responsável técnico à luz das condições sanitárias locais, do solo, do lençol freático, das chuvas, do número de moradores e das distâncias até água, construções e divisas. O sistema não se comunica com a rede de chuva, a potável, o lago, o galinheiro ou as tilápias.

Cotas e espessuras são hipóteses para visualização. Dimensionar capacidade de tratamento, contingência de sobrecarga, acessos, ventilação, diâmetros, caixas, desconectores, declividades e passagem de tubos pela estrutura do subsolo. Avaliar separadamente a viabilidade de receber as águas cinzas nos círculos de bananeiras. Referência de conceito [Sepúlveda e colaboradores, estudo de caso de Florestal, MG](https://anais.eneds.org.br/index.php/eneds/article/view/727). Não utilizar os desenhos para executar a instalação.

## Como navegar no Blender

A cena 01 abre no quadro 36, no detalhe da banheira. O quadro 17 mostra o banheiro inteiro. Se necessário, use o menu **View → Cameras → Active Camera** ou o zero do teclado numérico. As setas mudam o quadro. A cena 01 é um índice de tomadas independentes. A cena 08 tem apenas uma câmera com movimento contínuo dentro de cada trecho. Use a linha do tempo para parar e observar detalhes. Entre ambientes distantes há cortes, sem atravessar paredes. Nenhum vídeo foi exportado.

| Cena | Conteúdo |
|---|---|
| 01 | Casa R11  ·  38 vistas fixas |
| 02 | Subsolo |
| 03 | Térreo |
| 04 | Mezanino |
| 05 | Cobertura |
| 06 | Explodida |
| 07 | Implantação |
| 08 | Passeio manual  ·  câmera única |
| 09 | Portal  ·  Opção com viga de pedra |
| 10 | Social A · dois banheiros |
| 11 | Suíte D · duas duchas |
| 12 | Térreo A · planta |
| 13 | Mezanino D · planta |
| 14 | Água  ·  reservas em corte |
| 15 | Fundos · acesso fechado |
| 16 | Torre · porta e patamar |
| 17 | TEvap · corte subterrâneo |
| 18 | Implantação · redes enterradas |
| 19 | Ramais · B + I |
| 20 | Serviço · módulo encaixado |
| 21 | Torre · caixa e boiler em corte |
| 22 | TEvap · detalhe das camadas |
| 23 | Ramais · A + D |

### Percurso manual · cena 08

| Quadros | Ambiente |
|---|---|
| 1–192 | O portal |
| 193–576 | Alameda |
| 577–986 | Aproximação a pé |
| 987–1238 | A casa e a varanda |
| 1239–1478 | Salão e galeria |
| 1479–1670 | Social único |
| 1671–1862 | Cozinha e despensa |
| 1863–2054 | Varanda gourmet |
| 2055–2246 | Closet do quarto 1 |
| 2247–2438 | Quarto 2 e closet |
| 2439–2630 | Closet do quarto 3 |
| 2631–2870 | Cinema no mezanino |
| 2871–3062 | Suíte master |
| 3063–3254 | Closet da suíte |
| 3255–3494 | Banho com vista |
| 3495–3686 | Prateleiras da garagem |
| 3687–3878 | Oficina |
| 3879–4070 | Escritório e visor do lago |
| 4071–4262 | Lago e deck |
| 4263–4454 | Tanque e galinheiro |
| 4455–4646 | O galinheiro |
| 4647–4838 | O piquete das cabras |
| 4839–5030 | Gramado |
| 5031–5318 | Clareira |
| 5319–5630 | Vista do conjunto |

### Catálogo de imagens

Os códigos F indicam o quadro da cena 01. Os códigos S indicam a cena correspondente. As imagens no diretório Estudos são interpretações fotográficas feitas com IA a partir de renders preliminares. Podem mudar folhagem, texturas, esquadrias e detalhes. Use CAD e Blender para medidas.

| Código | Vista | Imagem |
|---|---|---|
| F01 | O portal | [Blender](Perspectivas/F01.jpg) |
| F03 | Chegada ao sítio | [Blender](Perspectivas/F03.jpg) |
| F04 | O piquete das cabras | [Blender](Perspectivas/F04.jpg) |
| F05 | O galinheiro | [Blender](Perspectivas/F05.jpg) |
| F06 | O gradil junto à mata | [Blender](Perspectivas/F06.jpg) |
| F07 | A casa e a varanda | [Blender](Perspectivas/F07.jpg) · [Estudo](Estudos/Casa.png) |
| F08 | Varanda gourmet | [Blender](Perspectivas/F08.jpg) |
| F09 | Salão e galeria | [Blender](Perspectivas/F09.jpg) |
| F10 | Cozinha e despensa | [Blender](Perspectivas/F10.jpg) |
| F11 | Closet do quarto 1 | [Blender](Perspectivas/F11.jpg) |
| F12 | Quarto 2 e closet | [Blender](Perspectivas/F12.jpg) |
| F13 | Closet do quarto 3 | [Blender](Perspectivas/F13.jpg) |
| F14 | Cinema no mezanino | [Blender](Perspectivas/F14.jpg) · [Estudo](Estudos/Cinema.png) |
| F15 | Suíte master | [Blender](Perspectivas/F15.jpg) |
| F16 | Closet da suíte | [Blender](Perspectivas/F16.jpg) |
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
| F02 | Alameda · lado direito | [Blender](Perspectivas/F02.jpg) |
| F17 | Casal · janela e box | [Blender](Perspectivas/F17.jpg) · [Estudo](Estudos/Banho.png) |
| F28 | Social B · acesso | [Blender](Perspectivas/F28.jpg) |
| F29 | Social B · vista oposta | [Blender](Perspectivas/F29.jpg) |
| F30 | Clareira · chegada | [Blender](Perspectivas/F30.jpg) · [Estudo](Estudos/Praca.png) |
| F31 | Clareira · do banco | [Blender](Perspectivas/F31.jpg) |
| F33 | Gramado · jogos | [Blender](Perspectivas/F33.jpg) |
| F34 | Tanque e galinheiro | [Blender](Perspectivas/F34.jpg) |
| F35 | Tanque · implantação | [Blender](Perspectivas/F35.jpg) |
| F36 | Casal · dois encostos | [Blender](Perspectivas/F36.jpg) |
| F37 | Alameda · pedestres | [Blender](Perspectivas/F37.jpg) |
| F32 | Gramado livre | [Blender](Perspectivas/F32.jpg) |
| F38 | Praça · sob as copas | [Blender](Perspectivas/F38.jpg) |
| S02 | Subsolo | [Blender](Perspectivas/S02.jpg) |
| S03 | Térreo | [Blender](Perspectivas/S03.jpg) |
| S04 | Mezanino | [Blender](Perspectivas/S04.jpg) |
| S05 | Cobertura | [Blender](Perspectivas/S05.jpg) |
| S06 | Explodida | [Blender](Perspectivas/S06.jpg) |
| S07 | Implantação | [Blender](Perspectivas/S07.jpg) |
| S09 | Portal  ·  Opção com viga de pedra | [Blender](Perspectivas/S09.jpg) |
| S10 | Social A · dois banheiros | [Blender](Perspectivas/S10.jpg) |
| S11 | Suíte D · duas duchas | [Blender](Perspectivas/S11.jpg) |
| S12 | Térreo A · planta | [Blender](Perspectivas/S12.jpg) |
| S13 | Mezanino D · planta | [Blender](Perspectivas/S13.jpg) |
| S14 | Água  ·  reservas em corte | [Blender](Perspectivas/S14.jpg) |
| S15 | Fundos · acesso fechado | [Blender](Perspectivas/S15.jpg) |
| S16 | Torre · porta e patamar | [Blender](Perspectivas/S16.jpg) |
| S17 | TEvap · corte subterrâneo | [Blender](Perspectivas/S17.jpg) |
| S18 | Implantação · redes enterradas | [Blender](Perspectivas/S18.jpg) |
| S19 | Ramais · B + I | [Blender](Perspectivas/S19.jpg) |
| S20 | Serviço · módulo encaixado | [Blender](Perspectivas/S20.jpg) |
| S21 | Torre · caixa e boiler em corte | [Blender](Perspectivas/S21.jpg) |
| S22 | TEvap · detalhe das camadas | [Blender](Perspectivas/S22.jpg) |
| S23 | Ramais · A + D | [Blender](Perspectivas/S23.jpg) |

## Histórico e manutenção

A cópia [R10 salva em 26/12 às 17h23](Fontes/R10/Casa-Sitio-R10.blend) mantém a banheira menor. A R11 contém a revisão para casal, o acesso externo, a bacia de evapotranspiração e os ramais sanitários. O script revisao11.py utiliza também as funções de revisao.py e Base/casa.py. Os arquivos históricos em Fontes/R10 documentam o estado anterior. Abra o guia da raiz para os links vigentes.

1. [Memorial original](Fontes/Base/Memorial-original.html) e [Blender v9](Fontes/Base/Casa-Sitio-v9.blend) são a referência histórica. Decisões atualizadas neste memorial prevalecem.
2. Faça uma cópia da pasta antes de alterar. O arquivo principal é editável no Blender 5.2.5. As cenas compartilham coleções. Para alterar só um banheiro, selecione T 14, A 01, M 10 ou D 01. Torne os dados independentes antes de modificar um elemento que também esteja em outra variante.
3. Nos fontes, R11.json guarda as principais coordenadas e capacidades. geometria.json registra as projeções da cobertura e do pomar, o lago e o índice de câmeras. Parte dos elementos é desenhada diretamente nos scripts. Mudanças manuais no DXF ou no Blender não atualizam os demais formatos automaticamente.
4. A partir da pasta R11, os comandos abaixo recriam a revisão usando o Blender R10 salvo localmente. O primeiro escreve em Recriacao11, sem substituir o modelo principal. O parâmetro opcional -- --fotos gera as vistas fixas com Metal. Os dois comandos Python reescrevem as plantas e o guia na cópia de trabalho. Usar Python 3.11 com ReportLab 5.1.0 e os arquivos da pasta Fontes na estrutura original.
 
~~~
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup Fontes/R10/Casa-Sitio-R10.blend -P Fontes/revisao11.py
python3 Fontes/plantas.py
python3 Fontes/guia.py
~~~

Ao revisar, conferir as diferenças entre o modelo e a planta antes de publicar a próxima versão. Para incorporar a recriação, comparar e atualizar o .blend, Fontes/geometria.json, Fontes/redes.json e as perspectivas antes de regenerar as pranchas e a galeria. Os estudos fotográficos ficam separados e precisam de revisão própria.
