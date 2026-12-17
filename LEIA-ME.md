# Microscópio invertido para a Creality K1C

Abra [Microscopio_K1C.3mf](Microscopio_K1C.3mf) como **projeto** no Creality Print. Abra [Microscopio_3D.html](Microscopio_3D.html) no navegador para girar a montagem, identificar as peças e simular os ajustes. O HTML funciona offline.

| Microscópio montado em funcionamento | Escala da lâmina micrométrica na tela do computador |
|:---:|:---:|
| ![Microscópio montado em funcionamento](docs/images/microscope-in-use.png) | ![Escala da lâmina micrométrica na tela do computador](docs/images/micrometer-screen.png) |

A base mede **172 × 176 mm**. A altura de **433 mm é da coluna montada**. As duas partes da coluna são impressas deitadas: **58 × 213 × 29 mm** e **58 × 210 × 29 mm**. A K1C comporta **220 × 220 × 250 mm**. [Dimensões oficiais da K1C](https://www.creality.com/products/k1c-carbon-3d-printer)

No visualizador, use **Traseira** para localizar os manípulos, **Detalhe do foco** para ver o M5 × 50, **Encaixe da câmera** para simular a retirada e **LED desmontado** para ver o cartucho e os parafusos. As cabeças, hastes e porcas em cinza são ferragens que você já tem. As peças coloridas de PLA estão no 3MF.

Use PLA preto fosco nos tubos. Um pequeno recorte de TPU pode servir como calço no tubo, na braçadeira ou nos pés.

## Mesas de impressão

| Mesa | Peças |
| --- | --- |
| 1 | Duas seções da coluna e duas chapas de emenda |
| 2 | Base com bolsos de lastro |
| 3 | Platina, três manípulos da iluminação e guias da forquilha da MD500 |
| 4 | Anel simétrico da MD500 e roda M5 de reposição |
| 5 | Braço inferior do LED, cartucho, presilha, porta-lente intermediário opcional e anéis de retenção |
| 6 | Diafragma e ajuste fino da lente inferior |
| 7 | Três pares de molas flexíveis da câmera, em TPU |
| 8 | Guia da torre, sapata e porta-objetiva RMS |
| 9 | Forquilha curta da MD500 |
| 10 | Duas pontes longas da MD500 e dois tubos escuros telescópicos |
| 11 | Disco do diafragma com campo escuro e cinco aberturas |
| 12 | Adaptação opcional LWL7B de 55 mm · sete peças em PLA, camada de 0,12 mm |

### Foco com guia metálica (mesa 12)

Altura montada de 7,97 mm. Cada aba traseira tem 1,02 mm e deixa 0,45 mm até a base. Retire rebarbas e confira se a aba não raspa antes de aplicar carga.

No [visualizador](Microscopio_3D.html), clique em **Detalhe do foco**. Use **Desmontar carrinho** e arraste **Separação das peças** para ver como os dois grampos roxos prendem a sapata laranja. A guia metálica aparece por padrão. Desmarque **Guia metálica LWL7B** para comparar com a guia impressa das fotos originais. O trilho e o carrinho são representações simplificadas. Para adaptar o conjunto montado, imprima só a mesa 12. Confira os suportes da sapata no fatiador. Reserve mais **oito M4 × 16 e oito porcas**. O trilho e o carrinho ficam presos por fora.

1. Apoie a câmera e a objetiva. Solte os dois M4 da junta do porta-objetiva e os dois M4 × 20 da coluna. Guarde roda, fuso e porcas. Coloque as duas porcas da coluna na frente da base nova, abaixo da superfície do trilho.
2. Na bancada, mantenha o carrinho no centro. Encaixe a face de quatro furos na sapata. Prenda os dois grampos pelas laterais com as abas atrás do metal e as porcas voltadas para a coluna. Com o porta-objetiva ainda fora, use dois M4 × 16 pela frente de cada lado (11 mm entre centros). Aperte os quatro em cruz, aos poucos, só até eliminar a folga. Não force as abas finas. Verifique se as abas passam livres entre o carrinho e a base.
3. Monte o M5 escareado e a contraporca na sapata. Insira a roda no berço, sextavado para cima. Comece a rosquear o fuso com o trilho ainda livre. Retire um tampão laranja por vez, sem deixar o carrinho escapar. Assente o trilho sobre o berço e instale as pontes com dois M4 × 16 cada e porcas por trás. A ponte com ressalto fecha o topo. Aperte alternadamente, sem curvar o trilho.
4. Prenda a base com o calço atrás da coluna, entre o rasgo e as cabeças dos M4 × 20. Confira se as pontas não empurram o trilho. Teste 6 mm pela roda sem carga, sem forçar os limites. Se houver atrito ou folga, pare. Reinstale o porta-objetiva pelos dois M4 × 16 originais e confira o alinhamento sem lâmina.

### Montagem padrão

Use PLA nas mesas 1 a 6 e 8 a 11, e TPU na mesa 7. As mesas 4 e 8 a 11 usam camadas de 0,12 mm. Para trocar apenas a forquilha, imprima a **mesa 9**. A peça avança 6 mm a menos na frente e encaixa nas guias atuais. Na mesa 8, as linhas de camada dos flancos da guia e da sapata seguem o movimento do carro. O porta-objetiva está com o eixo RMS na vertical para preservar a circularidade.

Para o microscópio já montado, selecione o que precisa trocar:

- **Mesa 8** para a guia, sapata e porta-objetiva do foco manual. Se já tiver uma dessas peças na revisão atual, desative a cópia correspondente no fatiador.
- **Mesa 9** para a forquilha curta da câmera. A peça reaproveita o anel, as guias e as molas.
- **Mesa 10** para ganhar 32 mm de descida da MD500. Reaproveite o porta-objetiva RMS, o anel da câmera, as guias, a forquilha, as molas e os parafusos com porcas.
- **Mesa 4** se precisar do anel simétrico ou de uma roda de reposição. Reaproveite a roda de 36 × 9 mm com porca M5 que já foi impressa.

## Montagem mecânica

1. **Base e coluna.** Insira a seção inferior no soquete e fixe com dois M4×20 e porcas. Una as seções pelas duas chapas traseiras, com quatro M4×20 por chapa. Ponha lastro nos bolsos da base e fixe-o, para que o peso não se mova quando você operar a platina.
2. **Platina.** Prenda-a nos quatro furos da coluna superior com M4×20 e porcas, deixando o apoio liso voltado para cima. A abertura da platina tem Ø19 mm na face de apoio e alívio cônico de Ø30 mm na entrada inferior para a objetiva. O U-Slide apoia diretamente sobre a platina e desliza à mão. Baixe a objetiva antes de posicionar a amostra e confira a folga antes de deslizar o U-Slide com a objetiva próxima do vidro.
3. **Prepare a guia e o fuso na bancada.** Encaixe duas porcas M4 nos rebaixos da guia. Introduza o M5×50 escareado na sapata e trave-o por baixo com uma porca M5. Pressione a segunda porca M5 na roda, com o sextavado para cima.
4. **Prenda a guia à torre.** Insira a roda pela lateral do berço e a sapata por cima da guia. Gire a roda até pegar a rosca. Encoste a guia na torre e prenda com dois M4×20 pelo rasgo da coluna.
5. **Monte o porta-objetiva e calibre a câmera.** Una o porta-objetiva à sapata com dois M4×16 e duas porcas, com as faces planas encostadas. Fixe cada ponte longa ao carro com dois M4×16. Prenda o anel simétrico com um M4×20 e uma porca por lado. Ajuste com a imagem ao vivo e aperte os dois parafusos alternando os lados ao encontrar a posição de trabalho. O modelo começa com **77,5 mm do ombro da objetiva ao batente da MD500**, cerca de 20 mm abaixo do limite anterior representado no visualizador.
6. **Use a roda para focar.** A roda gira no berço fixo. O M5 leva a objetiva e a câmera juntas, a **0,8 mm por volta**. O visualizador mostra **6 mm** de curso. Observe a ponta da objetiva ao se aproximar da lâmina.
7. **Instale os tubos longos depois de calibrar.** Apoie o tubo estreito no topo do anel da câmera. Encaixe o tubo largo por fora, com o colar sobre o pescoço RMS. Os tubos longos se encaixam entre **−39 e −20 mm** na escala da câmera do visualizador. Fora dessa faixa, retire os tubos para ajustar a câmera.

![Distância inicial entre o ombro da objetiva e o batente da câmera](docs/images/md500-spacing.png)

Na escala da MD500, **−27 mm** corresponde à distância inicial de **77,5 mm**. O curso permite ajustar essa distância de **45,5 a 89,5 mm**. Com os tubos longos instalados, use apenas **70,5 a 89,5 mm**. A medida termina no batente do corpo da câmera, sem incluir a distância interna até o sensor.

**Objetiva 20×**

| Comprimento total | Medição da rosca |
|:---:|:---:|
| ![Comprimento total](docs/images/objetiva-comprimento.png) | ![Medição da rosca](docs/images/objetiva-rosca.png) |
| Diâmetro do corpo | Montagem anterior sob a platina |
| ![Diâmetro do corpo](docs/images/objetiva-corpo.png) | ![Montagem anterior sob a platina](docs/images/objetiva-montagem.png) |

## Retirar e recolocar a MD500

A forquilha de PLA corre sob a câmera e deixa uma passagem central para o USB. Encaixe um par de molas de TPU nos dois furos da forquilha. Comece pelas de **2,2 mm**. As de **2,7 e 3,2 mm** permitem compensar diferenças de altura. Use a menor altura que mantenha o ombro encostado no batente. A forquilha deve entrar com pressão leve dos dedos.

1. Desconecte o USB e segure a câmera pela parte de baixo.
2. Pressione a lingueta lateral em direção ao centro da forquilha e puxe a forquilha para a frente. A câmera pode descer pelo anel.
3. Na volta, suba a MD500 até o ombro encostar no batente. Deslize a forquilha de volta até a lingueta travar. Os dois apoios flexíveis pressionam o fundo do corpo junto às bordas. Os parafusos da ponte preservam a calibração.

No HTML, abra **Encaixe da câmera** e alterne **Retirar câmera**. Os apoios azuis representam as molas comprimidas. Antes de usar o conjunto montado, experimente qual par dá retenção com a menor pressão e confirme que a lingueta travou.

## Porta-lentes

- Cada porta-lente recebe uma lente nominal de **Ø25 mm**, com anúncio de **6,5 mm** de espessura e focal de **36 mm**. Apoie pela borda no rebaixo de Ø25,45 mm e use um anel de retenção com dois M4×12 e porcas sextavadas. Se sobrar folga, use um calço macio muito fino no perímetro. O vidro deve ficar firme com aperto leve.

### Altura da lente inferior

A lente montada mais perto da amostra tem um manípulo lateral. Encaixe uma porca M4 no sextavado de cima da guia. Introduza um M4×20 de cabeça cilíndrica por baixo e encaixe o manípulo na cabeça. O porta-lente desce na guia até repousar na ponta do parafuso. Gire o manípulo para subir ou baixar a lente, com curso nominal de **6 mm** e **0,7 mm por volta**. Para mudanças maiores, use o rasgo da coluna e o manípulo traseiro e depois volte ao ajuste lateral.

Comece com o porta-lente inferior perto de z=330 mm, acima do diafragma em z=307 mm. Observe o diâmetro e a uniformidade do ponto iluminado. O diafragma continua definindo a abertura mecânica. No HTML, **Lente inferior** aproxima o conjunto e **Manípulo da lente inferior** simula o ajuste.

## Suporte do LED

Se o LED já estiver montado, abra o [projeto de impressão](Microscopio_K1C.3mf) e selecione o **Braço inferior do LED com porta-lente Ø25** na mesa 5. Apoie a lente no rebaixo de Ø25,45 mm antes de parafusar o cartucho e a presilha existentes. Se o vidro ficar solto, use tiras finas e macias entre a borda da lente e a parede do rebaixo para prendê-lo sem levantar o vidro do assento. Reaproveite os dois M4 × 20 com as porcas nos rebaixos inferiores. Os parafusos ficam a 38 mm entre centros. Para a lente medida, de Ø24,94 × 6,29 mm, a folga nominal entre o vidro e a ponta do emissor no desenho é de 0,83 mm. Confira essa folga na peça impressa antes de apertar.

No HTML, **LED desmontado** mostra a ordem de montagem. Em **Simular luz**, varie as alturas e a abertura do diafragma para acompanhar o feixe até a amostra. A lente junto ao LED acompanha o braço. **Adicionar terceira lente** habilita o porta-lente intermediário e os ajustes de altura e focal. A focal inicial de 36 mm vem do valor anunciado. O traçado usa lentes finas e uma abertura de emissão aproximada.

## Diafragma de iluminação

O disco gira manualmente e oferece aberturas de **1, 2, 3, 5 e 9 mm**. Gire o disco pela borda até sentir o clique. Leia o diâmetro gravado junto à lingueta dianteira. Cada clique centraliza um furo na passagem circular do braço. Use PLA preto fosco para reduzir reflexos. Monte o braço no rasgo da iluminação por meio de um M4×20 e do manípulo traseiro. No eixo do disco, use um M4×16, arruela fina e porca M4. Ajuste o aperto até o disco girar com os dedos. A lingueta impressa segura a posição entre os cliques.

**Mesa 11.** Imprima apenas o disco em PLA preto fosco. Vire o braço existente para deixar a trava embaixo. Monte o disco por baixo com as marcas para baixo e reaproveite o parafuso M4 × 16, a arruela e a porca. O traço identifica a posição experimental de campo escuro Ø9/7 mm. A máscara central tem 1,2 mm e a abertura é chanfrada. Confira a folga com a lâmina e teste o contraste com a objetiva instalada.

Comece com o diafragma entre a lente inferior e a amostra, perto de z=307 mm, e uma abertura de 5 mm. Deixe espaço vertical entre os braços. Gire para outras aberturas observando o campo iluminado. No HTML, **Diafragma** aproxima a montagem e a lista **Abertura** gira o disco para a posição escolhida.

## Primeiro teste óptico

1. Coloque uma lâmina de teste com um alvo de contraste alto. Comece com a MD500 em torno de 20 mm abaixo do limite antigo, perto de −27 mm no visualizador. Use a distância entre o ombro metálico da objetiva e o batente da câmera para registrar a posição. O valor inicial do visualizador é uma estimativa pelas fotos.
2. Com a objetiva afastada do vidro, ajuste a distância da câmera no rasgo da ponte com uma lâmina de teste. Trave os dois M4 da braçadeira quando encontrar a posição de trabalho. Aproxime a objetiva usando o carro inteiro e faça o foco pela roda. Confira a distância de trabalho real e a folga em todo o movimento manual do U-Slide.
3. Para testar o foco agora, ilumine a lâmina por cima com uma fonte de luz externa. Os dois porta-lentes podem ser montados separadamente para experimentar a posição das lentes mais adiante.
4. O U-Slide que você já projetou tem vidro de aproximadamente **0,9 mm** de um lado e lamínula de **0,13–0,16 mm** do outro. Na configuração invertida, a objetiva vê pela face de baixo. Se essa face for o vidro grosso, a objetiva 0,17 pode perder nitidez ou ficar sem distância de trabalho suficiente. Valide primeiro com a lamínula voltada para baixo em uma amostra de teste que possa operar assim. Para a câmara com poços, confira qual face pode ficar para baixo sem vazar antes de mudar a orientação.

O espaço para o plugue USB e o encaixe da rosca impressa precisam de conferência física, assim como o ajuste final da objetiva e a nitidez do U-Slide.

## Arquivos-fonte

A pasta `fonte` contém o gerador, o perfil em JSON e os arquivos do visualizador. Para regenerar os mesmos arquivos na raiz do projeto:

```bash
uv venv --python 3.13 /tmp/microscopio-env
uv pip install --python /tmp/microscopio-env/bin/python manifold3d==3.5.5 numpy trimesh
npm install --prefix /tmp/microscopio-js three@0.180.0 esbuild@0.25.12
NODE_PATH=/tmp/microscopio-js/node_modules /tmp/microscopio-js/node_modules/.bin/esbuild fonte/visual.js --bundle --minify --legal-comments=inline --outfile=/tmp/microscopio-view.js
/tmp/microscopio-env/bin/python fonte/gerar.py /tmp/microscopio-view.js
```
