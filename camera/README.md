# Microscópio computacional · bancada MD500

A aplicação local em http://127.0.0.1:8765 usa um único leitor FFmpeg e um controlador USB serial exclusivo. O servidor só aceita comandos JSON da própria origem. O botão Apagar interrompe aquisições no próximo ponto de cancelamento. O firmware corta o brilho após 15 s sem comando ou manutenção da conexão. Fechar uma aba não cancela uma aquisição autônoma.

## Foco com LED comum

Acenda o LED, coloque a lâmina e clique em **Ajustar brilho · LED comum**. A prévia automática usa o canal vermelho em cinza com contraste local quando verde e azul ficam muito claros e o vermelho ainda contém informação. Selecione **Foco LED · cinza** para manter esse efeito ou **Original** para conferir as cores. O filtro pode criar halos e realçar ruído. O PNG e o histograma preservam a imagem sem filtro. A câmera mede a luz em até nove etapas e mantém a exposição ao terminar. Aguarde a indicação de saturação antes de girar o foco. Se a imagem continuar branca na exposição mínima, reduza a luz do LED e repita. O botão funciona sem o AMOLED e não apaga um painel já aceso.

## Execução no Fedora

Na raiz do projeto, para uma instalação nova com FFmpeg e uv disponíveis:

```bash
uv venv --python 3.13 ~/.local/share/mdlab
uv pip install --python ~/.local/share/mdlab/bin/python -r camera/requirements.txt esptool
bash camera/run.sh
```

O servidor detecta automaticamente uma única placa Espressif USB JTAG compatível. Para escolher a placa ou gravar o firmware, consulte `ls /dev/serial/by-id/` e defina `MDLAB_PORT` com o caminho completo. Também é possível guardar o caminho em `camera/profiles/panel-port`, fora do Git. As imagens, os históricos de aquisição e os perfis de exposição ficam apenas na máquina da bancada.

Na sessão da bancada, o serviço transitório é mdlab. Use apenas uma instância. Para reiniciar use `systemctl --user restart mdlab`. Após reinicializar o computador use `bash camera/run.sh`. Testes sintéticos com `cd camera && ~/.local/share/mdlab/bin/python -m unittest -v`.

## Operação por alvo

1. Com o LED externo desligado, use **Foco · AMOLED**. Ajuste o foco e deixe o conjunto imóvel.
2. Clique sobre o alvo no vídeo, inclusive em zoom 100%. O quadrado indica a região medida. O padrão é 64 × 64 px. Use uma área que transmita luz suficiente. O PNG salvo manualmente não contém o marcador.
3. Use **Localizar no AMOLED**. O sistema fixa os controles da câmera, mede preto e branco, busca Y e depois X. A imagem pode ficar escura durante a medição. O painel da direita acompanha o último comando concluído. A webcam tem atraso próprio.
4. Em cada eixo, sete divisões binárias com uma borda de luz localizam aproximadamente o ponto de meia transmissão. Linhas de 1 px amostram a região em passos de 3 px. A busca amplia a faixa quando necessário e refina os cruzamentos a meia altura em passos unitários. O centro é a média das duas posições interpoladas. Um único pixel verifica se há transmissão na interseção. A largura de resposta depende da fonte, ROI, amostra e óptica. Não corresponde diretamente à abertura numérica.
5. Se o painel, a platina, a objetiva, o foco ou o alvo mudarem, repita a busca. Não há rastreamento de movimento. A calibração representa uma direção efetiva para a ROI. Um alvo opaco, textura forte, reflexões ou diferentes planos podem deslocá-la.
6. **Direto** envia as edições imediatamente. Sem essa opção, use **Enviar à tela**. As setas atuam após clicar no círculo e a roda muda o raio. O símbolo central e as guias aparecem só na prévia. Os padrões salvos e perfis manuais ficam no navegador.

## Dispositivos e protocolo

A placa Waveshare ESP32-S3-Touch-AMOLED-1.43 com caixa metálica expõe USB Serial/JTAG 303a:1001 em CDC ACM a 12 Mbit/s. A ligação usa a identidade persistente em display.py. ESP32-S3 rev. 0.2, 8 MB de PSRAM, flash 16 MB. O ID lido 0xff seleciona CO5300 com deslocamento X de 6 segundo o [exemplo V3](https://www.waveshare.com/wiki/ESP32-S3-Touch-AMOLED-1.43). O valor isolado também pode representar leitura inválida. A tela respondeu aos testes ópticos. A frequência de atualização do painel ainda não foi medida. QSPI 40 MHz com CS 9, CLK 10, D0–D3 11–14 e reset 21. Painel redondo 466 × 466, RGB565 no firmware. Diâmetro nominal 1,43 polegada, pitch estimado 0,07795 mm. Brilho 350 cd/m² informado, sem verificação radiométrica.

O firmware anuncia MDLAB1, resolução e ID. Os comandos têm formato `M id modo brilho x y raio cor565`. ACK identifica recepção. DONE identifica conclusão de DMA/QSPI com tempos em microssegundos. Falta confirmação de emissão por sinal TE. F e D geram preenchimento e disco, H e V geram linhas e h e v bordas. B envia RGB565 big-endian em blocos de 4096 bytes com NEXT. O programa no computador usa trava de exclusão entre exibição e aquisição. A prévia web representa as cores solicitadas sem simular luminância. A construção com Arduino CLI e esp32:esp32@3.2.0 usa `bash camera/firmware/build.sh`, que verifica o arquivo do fabricante e prepara as fontes em ~/.cache/md500. Para atualização pare o serviço antes de executar `bash camera/firmware/upload.sh`. Backup original privado de 16 MB e SHA-256 em ~/.local/share/mdbackup.

## Medições e limitações

A Sonix 0ac8:3370 usada como AmScope MD500 entrega YUYV 4:2:2 de 8 bits a 2592 × 1944. FFmpeg converte para RGB8 com escala de entrada completa e fps_mode passthrough. O PNG preserva o RGB convertido. Não há Bayer nem garantia de linearidade. Histograma ao vivo reduzido. Aquisições usam a ROI na resolução original. Os controles V4L2 são restaurados ao final. O tempo de chegada ao software não é o tempo de exposição do sensor.

Após desativar duplicação, medimos cerca de 450 ms por quadro e patamar após ~1,2 s nas transições preto/branco. O software aguarda pelo menos 1100 ms após DONE e descarta quadros adicionais. O atraso pode mudar. Em 14/12/2026, experimento 20261214-151000-cbd043, 50 ms, ganho 0, ROI central 512 px, fundo 2,92/255. Nível 160 funcionou nos quatro canais. No nível 255 houve saturação em verde e azul. A resposta não é linear. Há bandas visíveis. A origem e frequência não foram determinadas. A primeira série 150433 foi feita sem montagem estável e não serve para calibração.

O CAD em fonte/gerar.py traz platina Z 282–290 mm, lâmina em 290 mm, câmera nominal em 194 mm e envelope de uma objetiva 20×. A objetiva instalada informada é 10×/0,25. O AMOLED sobre a lâmina não tem altura medida. Para planos paralelos no mesmo meio, r é a distância radial em mm, θ = atan2(r,h), NA = n sen θ e limite = h tan(asin(NAobj/n)). Não há correção de refração ou inclinação. O eixo Y aumenta para baixo. M transforma deslocamentos da fonte em direções da imagem. A propagação lateral tem sentido oposto.

Cada série em camera/experiments contém parâmetros, padrões, controles, sequências, tempos monotônicos, UTC, PNG e registros JSON. O reprocessamento DPC grava uma nova pasta com matrizes float e prévias. DPC horizontal usa (direita − esquerda)/(direita + esquerda + ε), vertical usa (superior − inferior)/(superior + inferior + ε). Correção escura e normalização pela média de cada imagem são aproximações. A máscara de sinal usa luminância. A magnitude é contraste, sem significado de altura.

AUTO CALIBRATE cobre fotometria e tentativa de centro circular. Para uma região pequena prefira a busca por linhas. Orientação por correlação de fase e ajuste linear é candidata e exige alvo assimétrico e verificação com desfocagem oposta. Não validar a matriz por intensidade apenas. DPC físico, sincronismo absoluto, ajuste automático da exposição, compensação de deriva, modelo 3D interativo, FPM, qDPC, QPI, IDT e ODT permanecem pendentes de implementação ou validação.

O teste 20261214-151558-684353 usou alvo de teste (1294,970), ROI 128 px, brilho 160 e 39 posições em aproximadamente 78 s. Centro interpolado (269,73; 307,64), largura a meia altura 9,05 × 9,49 px. O disco de raio 5 confirmou ganho de 64,68 níveis relativos sobre o fundo. Não identifica uma célula. Após esse teste as linhas de 1 px passaram a iniciar em 255. Se mais de 1% da ROI atingir 250 em algum canal, a varredura fina do eixo recomeça em 160 e depois em 96. As referências permanecem em 160. O padrão Pixel começa em 255 e permite ajuste.

Se a diferença entre branco e fundo não superar oito desvios padrão temporais da média escura da ROI, a busca tenta uma vizinhança de 512 × 512 px mantendo o ponto solicitado. A posição e o retângulo efetivo ficam em calibration.json e cada foto registra sua ROI. Em uma estrutura muito escura, o resultado pode ser dominado pelo entorno transparente. Se o contraste continuar indistinguível do ruído após a ampliação, a busca para.
Localizar no AMOLED confirma e mantém um único pixel branco em brilho 255, mesmo com sinal fraco. As referências de área ampla continuam em 160.

## Busca local entre análises

**Localizar no AMOLED** consulta automaticamente o histórico em disco, inclusive após reiniciar o servidor. A última calibração com os dois perfis de linhas válidos fornece apenas o ponto inicial, mesmo se o clique mudou. As referências escura e branca e os perfis X e Y são medidos novamente. O parâmetro `search.seed` em calibration.json registra a origem. `search.axes` indica o método final de cada eixo.

A busca tenta o centro anterior e as posições a ±3 px. Sinal fraco já nessa etapa aciona a busca completa do eixo. Se houver sinal, mede ±6 e ±9 px, estende até ±12 px se necessário e refina os cruzamentos a meia altura. Perfil ambíguo ou deslocamento superior a 4 px também aciona a busca completa. Perto da borda do painel ou sem histórico, o sistema começa pela divisão binária. Uma falha de aquisição ou falta de contraste de referência continua interrompendo o teste. A resposta das linhas pode ser mensurável mesmo quando o pixel único final fica abaixo do limite de detecção.
O controle Prévia usa brilho CSS, automaticamente 6× para pixel único confirmado e 1× para os outros padrões. O histograma, o PNG e a aquisição usam a imagem sem esse filtro. Exposição e ganho da câmera afetam os dados.

**Foco · AMOLED** ativa branco máximo com exposição inicial de 25 ms e ganho zero, e mede a imagem automaticamente. **Autoajustar exposição** repete a medição mantendo o padrão atual. O ajuste pontual usa o percentil 99 do canal mais forte em uma grade de amostras e a fração acima de 249. A câmera fica travada após o ajuste. O modo de pixel único parte de 250 ms e ganho 40. A aquisição mantém seus próprios parâmetros.

## Contraste relativo na localização por linhas

Cada eixo tem um perfil próprio com fundo descontado. O limiar é (P10 + P90)/2 sobre todas as posições amostradas do perfil em uso. É recalculado após o refinamento. O intervalo P90 − P10 deve superar quatro desvios padrão temporais da média escura. Exigem-se dois cruzamentos e ao menos duas posições acima do limiar. O desvio estimado com três quadros é aproximado. As linhas de X e Y e as referências de área ampla têm respostas distintas e não são misturadas. Os limites de ajuste da exposição servem para obter sinal e não rejeitam por si só um perfil escuro. Se a câmera mudar de exposição, o sistema repete as duas referências e registra os controles em cada captura.

### Comparação de um pixel RGB em 14/12/2026

Série 20261214-160542-singleRGB em (270,259), 250 ms e ganho 40. Cinco quadros por etapa na ordem escuro, branco, R, G, B, escuro, B, G, R, branco, escuro. ROI 512 × 512 centrada em (1081,659), reduzida para 256 × 256 por média de área. Sinais médios em luminância relativa acima do fundo W/R/G/B de 2,83 / 1,37 / 1,40 / 1,05. Índice exploratório de contraste repetível sobre ruído temporal de 1,95 / 1,55 / 2,01 / 1,53. Usa a raiz do produto médio das duas passagens filtradas por diferença de gaussianas (σ 1 e 6), dividida pelo desvio temporal RMS dos quadros filtrados. Movimento e diferenças espectrais podem afetar a comparação. Sem teste de resolução com alvo conhecido. Dados e análise em processed/metrics.json e processed/analise.py dentro da série.

### Disparidade multiangular experimental · 14/12/2026

Na página local, selecione o alvo e use **Localizar no AMOLED**. Para usar o ponto localizado, o brilho e a exposição atuais, clique em **Varrer 3D · 38 padrões**. Por padrão a série usa várias cores e direções independentemente da cor de prévia. Marque **Só verde · 26 padrões** ao lado do botão para usar o canal verde do AMOLED em todos os ângulos. Esse modo mantém os discos de cinco pixels e as repetições, e omite semicírculos, anel e cores adicionais. Mantenha tudo imóvel até terminar e clique em **Explorar resultado**. Para definir parâmetros manualmente, em Aquisição escolha **3D experimental**, configure exposição, ganho, brilho, espera, descarte e quadros. Iniciar usa 512 × 512 ao redor da seleção, limitado pelo sensor. A exposição escolhida é o limite superior. Antes de cada grupo, o programa mede o canal mais claro na região selecionada e ajusta a exposição. Os pares angulares e suas referências usam uma exposição comum. Semicírculos, anel e cores têm referências escuras próprias, totalizando 41 capturas para os 38 padrões. Se um quadro atingir 250 em algum canal em pelo menos 1% da região, o grupo é repetido com exposição menor. Tentativas rejeitadas ficam registradas em acquisition.json e são excluídas do processamento. Após captura, o painel apaga. Se faltarem correspondências para estimar a disparidade, o relatório mostra apenas as imagens 2D. Abra o relatório em **3D experimental · resultados**. A localização termina em um pixel. Para aumentar o sinal, a série usa discos de raio 1 (cinco pixels) nas direções, raio 2 nas cores, quatro semicírculos e um anel. Os raios 2 e 4 da trajetória são em pixels do painel, com arredondamento nas diagonais. O eixo das metades segue o painel. O contraste diferencial exploratório carece de correção de uniformidade e orientação calibrada.

angular.py intercala direções opostas. relief.py desconta a média das referências escuras, estima deriva por referências centrais interpoladas por índice e verifica deslocamentos locais por correspondência de textura, repetição e consistência entre raios. A refocalização desloca e combina vistas em 37 hipóteses de −18 a +18 px de câmera no raio externo. O sinal de Z é ambíguo. Mudanças de contraste, movimento local e sombras podem imitar paralaxe. A nuvem representa disparidade, sem unidade física de profundidade. Os filtros locais e o rastreamento de referências são testes distintos.

| Série | Padrões × quadros | Exposição, ganho, brilho | Deriva final | Referências aceitas | Área com disparidade candidata |
|---|---|---|---|---|---|
| 20261214-160906-51e9b3 | 38 × 2 | 85 ms, 5, 200 | 1,34 px | 10/2075 | 2,14% |
| 20261214-161111-43f381 | 26 × 3, sem cores e metades | 180 ms, 20, 255 | 7,29 px | 0/2016 | 0,41% |

Centro de trabalho (270,259). A segunda série falhou na verificação independente. As condições variaram entre séries. A causa da deriva permanece indeterminada. Validar com alvo estático, passos axiais medidos nos dois sentidos e distância painel–amostra conhecida. Para reprocessar a partir da pasta camera, regenerando apenas derivados em reconstruction/angular-v2, execute

```bash
d=experiments/20261214-160906-51e9b3
~/.local/share/mdlab/bin/python relief.py "$d"
~/.local/share/mdlab/bin/python viewer.py "$d"
```

[Tian, Wang e Waller](https://escholarship.org/uc/item/6649b422) fundamentam a refocalização angular. [DPC 3D](https://pmc.ncbi.nlm.nih.gov/articles/PMC5102530/) incorpora diversidade axial. [Bian et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5119594/) investigam movimento em pticografia, com algoritmo diferente. [aIDT](https://arxiv.org/abs/1904.06004) usa oito vistas anulares e inversão física para recuperar índice de refração. Exibir um anel isolado não reproduz esse método.

A memória local em profiles/exposure-v1.json conserva a última série aceita por grupo, canal, brilho e ganho. Guarda o percentil 99,5 do canal mais claro e a fração de pixels próximos da saturação por padrão. Na passada seguinte, a sugestão de exposição varia em até 8%, limitada pelo ajuste selecionado. Uma verificação com a montagem atual pode reduzir mais a exposição. Os botões Luz oposta X e Y comparam pares de raio 2. A média central combina quatro referências suavizadas. Quando existe contour.json na série, o traçado manual é opcional e específico daquele recorte.

### Mapa angular do alvo marcado em (839, 473) · 15/12/2026

Na página da câmera, abra **Explorar último mapa 2D / 3D**. **Só 3D** esconde a imagem lateral. Arraste nos dois eixos ou use as setas. **Perfil** mostra a vista rasante. O padrão é Z ×1, com uma única cor, sem projetar o brilho da foto ou uma placa no objeto. A opção Cor por Z codifica somente o deslocamento residual. O sentido e o fator de conversão para profundidade não foram determinados. Há no máximo um valor por posição XY e nenhum preenchimento volumétrico.

O mapa é uma análise específica da seleção, com o contorno manual em outline.json. Para refazer a análise e o arquivo portátil no diretório camera, com as séries originais disponíveis, use

```bash
PY="$HOME/.local/share/mdlab/bin/python"
d=experiments/20261215-144806-e2bf87
"$PY" cell_map.py "$d" experiments/20261215-{144958-66b011,145358-c88556,145529-874e9f,145711-8c1c0f,145839-30c395,150028-d073e8,150500-9632ea}
"$PY" cell_archive.py "$d"
```

Em reconstruction/explore, abra celula.html com os arquivos GLB extraídos do ZIP. Os PNG mostram o canal medido, com normalização de contraste. As exposições e os quadros brutos ficam nos diretórios de cada experimento. O processamento lê somente o recorte de 512 × 512. Não use esta sequência de diretórios se o alvo ou o foco tiver mudado.

O algoritmo estima a translação global contra o centro e compara janelas de 41 × 41 pixels por correlação normalizada. Testa resíduos de −10 a 10 px para um deslocamento de referência de 24 px. Nas janelas internas exige uma correlação média acima de 0,55, margem acima de 0,045 em relação a máximos afastados mais de três passos e máximo fora dos extremos. No mapa principal, três grupos devem concordar com a mediana em até 1,25 px, incluindo pelo menos um de ponto único e outro de incidência intermediária. Remove áreas com suporte local insuficiente. Os grupos de comparação usam referências próprias. São critérios exploratórios, sem calibração em alvo de altura conhecida. A sobreposição das janelas impede tratar esses valores como amostras independentes.

Os anéis e setores são visualizações de contraste. Os ângulos só entram no mapa quando há correspondência validada pelas comparações. A camada verde e azul mantém o deslocamento verde onde a estimativa azul concorda. Um detalhe visível no interior do contorno pode ter origem óptica, inclusive por difração. Não há atribuição do detalhe central a uma organela.

Para ver somente os dados 3D, acrescente `#3d` ao endereço do mapa. A camada inicial **Concordância · 2 ou mais** apresenta a mediana das estimativas disponíveis nos quatro mapas de origem quando há no mínimo dois e a diferença entre máximo e mínimo não supera 1,25 px. **União exploratória** também mostra locais presentes em somente um deles. Cada camada exclui valores isolados. A série lateral incompleta de 15:03 não entrou no cálculo. A segunda tentativa terminou com os dois eixos. Os conjuntos compartilham referências e nenhum deles demonstra a profundidade de uma organela.
