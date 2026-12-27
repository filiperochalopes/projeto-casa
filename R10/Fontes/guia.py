"""Recria o índice de desenhos, a navegação e o memorial da pasta R10."""
from pathlib import Path
import json,html
src=Path(__file__).resolve().parent
base=src.parent
def get(f):return json.loads((src/(f+'.json')).read_text())
g=get('geometria');params=get('R10');sheets=get('pranchas')
views={'F%02d'%int(n):s.replace(' | ',' · ') for n,s in g['fotos'].items()}
views.update({'S'+k:s.replace(' | ',' · ') for k,s in sorted(g['cenas'].items()) if k not in ['01','08']})
ai={'F07':'Casa','F17':'Banho','F14':'Cinema','F30':'Praca'}
for k in views:assert (base/'Perspectivas'/(k+'.jpg')).is_file()
for n in ai.values():assert (base/'Estudos'/(n+'.png')).is_file()
def path(n):return 'Perspectivas/'+n+'.jpg'
def bullet(a):return '\n'.join('- '+i for i in a)
idx='\n'.join('| '+a[:2]+' | '+b+' | [DXF](CAD/'+a+'.dxf) · [SVG](Plantas/'+a+'.svg) |' for a,b,*_ in sheets)
md="""# Casa de sítio · Bahia

**R10  /  26 de dezembro de 2026  /  Estudo preliminar**

Abra [Abrir.html](Abrir.html) na própria pasta. O índice funciona offline. A pasta contém o [modelo principal](Casa-Sitio-R10.blend), o [caderno A3](Plantas-R10.pdf) e os arquivos-fonte. Ao transferir o projeto, copie o diretório R10 inteiro.

## O que mudou

| Tema | Solução ativa | Opção preservada |
|---|---|---|
| Social do térreo | B · banheiro único de 4,60 × 2,15 m | A · duas unidades com acessos separados |
| Banho da suíte | I · banheira junto à janela e uma ducha | D · duas duchas opostas, sem banheira |
| Entrada | Duas folhas curvas de madeira com serralheria escura, pilares de pedra e duas luminárias | Cena 09 com viga revestida de pedra |
| Jardim | Três ciprestes à direita, clareira circular, área livre para brincar | Situação anterior no arquivo-base v9 |
| Produção | Tilápias nos fundos, próximas das bananeiras e do galinheiro | Local anterior liberado para o gramado |
| Água | Duas reservas inferiores e duas bombas independentes | A v9 só indicava a tampa da cisterna pluvial |
| Navegação | Uma câmera de percurso e 38 fixas | O roteiro antigo permanece apenas no arquivo-base |

## Plantas e orientação

| Folha | Conteúdo | Arquivos editáveis |
|---|---|---|
"""+idx+"""

- Terreno de 60 × 80 m, com 4.800 m². Norte na parte inferior da planta, na rua. Leste à esquerda de quem entra. A referência (0,0) é o canto interno sudeste da casa.
- O desenho adota X crescente para oeste e Y crescente para norte, para baixo na tela. Blender usa (X, −Y, Z) em metros. DXF usa (1.000 × X, −1.000 × Y) em milímetros. Todos os desenhos têm a mesma origem.
- DXF ASCII R12 em escala real. Se o leitor pedir unidade, selecione milímetros. A frente mede 60.000 unidades. Cotas grafadas em metros com linhas e textos independentes, sem vínculo automático. Acentos simplificados no DXF para compatibilidade. Use o PDF em A3 a 100% para conferir a escala gráfica.
- Os desenhos são uma reconstituição vetorial da geometria e das medidas do estudo. Esquadrias, mobiliário, símbolos, folgas e giros de portas requerem conferência. As folhas 01 e 08 usam 1:400. As demais usam 1:100.
- As camadas A-PAREDES, A-PORTAS, A-VIDROS, A-MOBILIARIO, A-LOUCAS, A-AMBIENTES, A-COTAS, L-VEGETACAO, H-POTAVEL e H-PLUVIAL permitem alterações separadas. Sobreponha 03 e 06 ou 04 e 07 sem mover a origem.

## Ambientes e escala

| Ambiente | Dimensões e decisões |
|---|---|
| Térreo | Corpo de 12,00 × 17,50 m com paredes externas, varanda e gourmet à parte. Piso de referência 0,00 m, terreno a −0,15 m |
| Subsolo | −2,95 m. Rampa de 6,10 × 15,00 m, duas vagas, oficina, depósito, casa técnica e escritório com visor de 3,60 × 1,40 m para o lago |
| Mezanino | +2,95 m. Sala de vídeo, galeria, lavabo, rouparia, suíte e vazio sobre o salão |
| Social B | Área geométrica de 9,89 m². Duas cubas, porta de correr com 0,90 m livres, banco no banho e barras. O giro de 1,50 m representa uma intenção de layout. Acessibilidade ainda não verificada |
| Suíte I | Envoltória de 4,50 × 3,60 m incluindo o nicho sanitário. Banheira de 1,72 × 0,80 m e cerca de 0,60 m de altura. Peitoril a 0,41 m. Ducha em área de 1,30 × 1,35 m. Há 0,92 m da banheira ao vidro, com o misturador ocupando parte da faixa |
| Suíte D | Área de banho de 3,20 × 1,35 m, uma ducha de cada lado, dois painéis e vão central de 1,10 m |
| Closets | Q1 tem cerca de 1,39 × 1,35 m diante das prateleiras. Q2 e Q3 têm 0,93 m de passagem e são os mais estreitos. A suíte tem cerca de 1,14 m entre frentes. Alvenaria com interiores abertos em madeira |
| Despensa e garagem | Estantes abertas de alvenaria. Despensa com cerca de 4,47 × 0,58 m de prateleiras. Na garagem, prateleiras de cerca de 5,86 × 0,60 m |

A banheira cabe em planta. Antes de comprar, conferir peso cheio, suporte estrutural, acesso para montagem, escoamento, impermeabilização, limpeza, segurança do vidro e privacidade da janela. O social B concentra as louças e elimina uma divisória, sem orçamento comparativo de execução.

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

## Como navegar no Blender

Abra a cena 01 na vista de câmera. Se necessário, use o menu **View → Cameras → Active Camera** ou o zero do teclado numérico. As setas mudam o quadro. A cena 01 é um índice de tomadas independentes. A cena 08 tem apenas uma câmera com movimento contínuo dentro de cada trecho. Use a linha do tempo para parar e observar detalhes. Entre ambientes distantes há cortes, sem atravessar paredes. Nenhum vídeo foi exportado.

| Cena | Conteúdo |
|---|---|
"""+'\n'.join('| '+k+' | '+v.replace('|','·')+' |' for k,v in sorted(g['cenas'].items()))+"""

### Percurso manual · cena 08

| Quadros | Ambiente |
|---|---|
"""+'\n'.join('| %d–%d | %s |'%tuple(v) for v in g['passeio'])+"""

### Catálogo de imagens

Os códigos F indicam o quadro da cena 01. Os códigos S indicam a cena correspondente. As imagens no diretório Estudos são interpretações fotográficas feitas com IA a partir de renders preliminares. Podem mudar folhagem, texturas, esquadrias e detalhes. Use CAD e Blender para medidas.

| Código | Vista | Imagem |
|---|---|---|
"""+'\n'.join('| '+k+' | '+v+' | [Blender]('+path(k)+')'+(' · [Estudo](Estudos/'+ai[k]+'.png)' if k in ai else '')+' |' for k,v in views.items())+"""

## Histórico e manutenção

1. [Memorial original](Fontes/Base/Memorial-original.html) e [Blender v9](Fontes/Base/Casa-Sitio-v9.blend) são a referência histórica. Decisões atualizadas neste memorial prevalecem.
2. Faça uma cópia da pasta antes de alterar. O arquivo principal é editável no Blender 5.2.5. As cenas compartilham coleções. Para alterar só um banheiro, selecione T 14, A 01, M 10 ou D 01. Torne os dados independentes antes de modificar um elemento que também esteja em outra variante.
3. Nos fontes, R10.json guarda as principais coordenadas e capacidades. geometria.json registra as projeções da cobertura e do pomar, o lago e o índice de câmeras. Parte dos elementos é desenhada diretamente nos scripts. Mudanças manuais no DXF ou no Blender não atualizam os demais formatos automaticamente.
4. A partir da pasta R10, os comandos abaixo recriam o estudo usando a base v9. O primeiro escreve em Recriacao/R10, sem substituir o modelo principal. O parâmetro opcional -- --fotos gera as vistas fixas com Metal. Os dois comandos Python reescrevem as plantas e o guia na cópia de trabalho. Usar Python 3.11 com ReportLab 5.1.0 e os arquivos da pasta Fontes na estrutura original.
 
~~~
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup Fontes/Base/Casa-Sitio-v9.blend -P Fontes/revisao.py
python3 Fontes/plantas.py
python3 Fontes/guia.py
~~~

Ao revisar, conferir as diferenças entre o modelo e a planta antes de publicar a próxima versão. Para incorporar a recriação, comparar e atualizar o .blend, Fontes/geometria.json e as perspectivas antes de regenerar as pranchas e a galeria. Os estudos fotográficos ficam separados e precisam de revisão própria.
"""
(base/'Projeto-R10.md').write_text(md)
payload={'views':views,'tour':g['passeio'],'ai':ai,'sheets':sheets,'pl':[(base/'Plantas'/(x[0]+'.svg')).read_text() for x in sheets],'dxf':[(base/'CAD'/(x[0]+'.dxf')).read_text() for x in sheets]}
(base/'Abrir.html').write_text((src/'modelo.html').read_text().replace('/*PROJETO*/',json.dumps(payload,ensure_ascii=False).replace('</','<\\/')))

