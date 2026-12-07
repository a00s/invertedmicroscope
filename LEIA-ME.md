# Microscópio invertido para a Creality K1C

Abra [Microscopio_K1C.3mf](Microscopio_K1C.3mf) como **projeto** no Creality Print. Abra [Microscopio_3D.html](Microscopio_3D.html) no navegador para girar a montagem, identificar as peças e simular os ajustes. O HTML funciona offline.

A base mede **172 × 176 mm**. A altura de **433 mm é da coluna montada**. As duas partes da coluna são impressas deitadas: **58 × 213 × 29 mm** e **58 × 210 × 29 mm**. Os tubos são as peças com maior altura de impressão, até **112 mm no eixo Z**. A K1C comporta **220 × 220 × 250 mm**. [Dimensões oficiais da K1C](https://www.creality.com/products/k1c-carbon-3d-printer)

No visualizador, use **Traseira** para localizar os manípulos, **Detalhe do foco** para ver o M5 × 50, **Encaixe da câmera** para simular a retirada e **LED desmontado** para ver o cartucho e os parafusos. As cabeças, hastes e porcas em cinza são ferragens que você já tem. As peças coloridas de PLA estão no 3MF.

Use PLA preto fosco nos tubos. Um pequeno recorte de TPU pode servir como calço no tubo, na braçadeira ou nos pés.

## Mesas de impressão

| Mesa | Peças |
| --- | --- |
| 1 | Duas seções da coluna e duas chapas de emenda |
| 2 | Base com bolsos de lastro |
| 3 | Platina, cinco manípulos e forquilha da MD500 com suas guias |
| 4 | Carro RMS, ponte móvel, anel com batente da MD500, duas guias e roda de foco |
| 5 | Porta-lente superior, anéis de retenção, dois tubos telescópicos, braço do LED, cartucho e presilha |
| 6 | Diafragma e ajuste fino da lente inferior: porta-lente, guia e manípulo lateral |
| 7 | Três pares de molas flexíveis da câmera, em TPU |

O perfil usa K1C com bico de 0,4 mm, 4 perímetros e 25% de preenchimento. As mesas 1 a 6 usam PLA. Carregue TPU manualmente antes de imprimir a mesa 7. A mesa 4 usa 0,12 mm para as roscas. **Comece pela mesa 4** para conferir a câmera, o encaixe da ponte entre as guias, o M5 × 50 e a rosca RMS com suas peças reais. As colunas são impressas deitadas.

## Montagem mecânica

1. **Base e coluna.** Insira a seção inferior no soquete e fixe com dois M4×20 e porcas. Una as seções pelas duas chapas traseiras, com quatro M4×20 por chapa. Ponha lastro nos bolsos da base e fixe-o, para que o peso não se mova quando você operar a platina.
2. **Platina.** Prenda-a nos quatro furos da coluna superior com M4×20 e porcas, deixando o apoio liso voltado para cima. A abertura da platina tem Ø19 mm na face de apoio e alívio cônico de Ø30 mm na entrada inferior para a objetiva. O U-Slide apoia diretamente sobre a platina e desliza à mão. Baixe a objetiva antes de posicionar a amostra e confira a folga antes de deslizar o U-Slide com a objetiva próxima do vidro.
3. **Monte as guias e a ponte.** Prenda a guia inferior ao rasgo da coluna inferior na altura de referência (furo do manípulo a z≈192 mm). Deixe o manípulo levemente solto para centralizar a guia. Aparafuse a ponte ao carro RMS com dois M4×16 pelos furos do lado esquerdo. Passe a ponte pela guia inferior com a braçadeira da câmera ainda fora. Assente o carro RMS no braço superior e deslize-o à mão para alinhar as duas guias antes de apertar os manípulos.
4. **Monte o fuso de foco.** Introduza o **M5×50 escareado** pelo furo lateral direito do carro RMS e prenda uma porca M5 por baixo da orelha. Coloque a segunda porca M5 no sextavado da roda, voltada para cima. Prenda o berço abaixo do braço fixo com dois M4×12 e deixe a roda livre entre eles. Passe o M5 pelo furo superior e gire a roda até a rosca pegar. O manípulo do braço superior serve para a altura inicial do carro. Segure o carro com a mão antes de afrouxá-lo.
5. **Calibre a MD500 no carro.** Instale o anel de Ø23,55 mm na ponte e fixe as guias inferiores ao anel com dois M4×20. O corpo da MD500 encosta por baixo no batente plano; a forquilha e as molas a mantêm nessa posição. Use dois M4×20 e duas porcas para fixar o anel no rasgo da ponte. Deslize o anel para calibrar a distância entre a objetiva e a câmera, depois aperte os dois parafusos. Com a braçadeira na posição de referência (z≈78 mm), há cerca de 46 mm entre a traseira estimada da câmera e a base. Confira a curva do USB também na posição mais baixa que usar.
6. **Use a roda para focar.** A roda laranja de **Ø36 mm** faz o carro, a objetiva e a câmera subirem e descerem juntos. O M5 comum avança **0,8 mm por volta**, com **0,2 mm em ¼ de volta**. O curso verificado no desenho é de **6 mm**. Durante esse ajuste, a distância objetiva–câmera fica travada, e o U-Slide, o LED, as lentes e o diafragma ficam parados. Use os manípulos superiores somente para configurar a iluminação.
7. **Objetiva e tubos escuros.** O carro assume rosca **RMS de 20,32 mm, 36 fios/pol.**. Confirme com a objetiva quando ela chegar. Apoie o tubo estreito no topo da braçadeira da câmera, em torno do nariz. Encaixe o tubo largo por fora, com seu colar de Ø28,28 mm sobre o pescoço de Ø28 mm do carro. Uma tira fina de TPU ou fita removível pode dar atrito no colar. Retire os tubos caso ajuste o vão para fora do curso telescópico.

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

O braço ajustável e o cartucho removível ficam na mesa 5. O LED estrela entra no rebaixo de Ø20,25 mm com o emissor para baixo. A presilha fecha com dois M4×20 e porcas sob o braço. Os dois canais separados deixam espaço para os contatos que você instalar mais adiante. No HTML, **LED desmontado** mostra a posição do LED, dos contatos e dos parafusos. As lâminas coloridas indicam o caminho dos contatos. A fiação e o interruptor ficam para uma etapa futura.

## Diafragma de iluminação

O disco gira manualmente e oferece aberturas de **3, 5, 7, 10, 14 e 18 mm**. Gire o disco pela borda até sentir o clique. Leia o diâmetro gravado junto à lingueta dianteira. Cada clique centraliza um furo na passagem circular do braço. Use PLA preto fosco para reduzir reflexos. Monte o braço no rasgo da iluminação por meio de um M4×20 e do manípulo traseiro. No eixo do disco, use um M4×16, arruela fina e porca M4. Ajuste o aperto até o disco girar com os dedos. A lingueta impressa segura a posição entre os cliques.

Comece com o diafragma entre a lente inferior e a amostra, perto de z=307 mm, e uma abertura de 14 mm. Deixe espaço vertical entre os braços. Gire para outras aberturas observando o campo iluminado. No HTML, **Diafragma** aproxima a montagem e a lista **Abertura** gira o disco para a posição escolhida.

## Primeiro teste óptico

1. Coloque uma lâmina de teste com um alvo de contraste alto. A objetiva tem a marca **20/0.40 160/0.17**. Comece perto da posição inicial do HTML, com cerca de **154 mm entre o ombro da objetiva e o plano estimado do sensor**. Os 160 mm de marcação são o padrão de tubo mecânico, e o plano do sensor da MD500 foi estimado.
2. Com a objetiva afastada do vidro, ajuste a distância da câmera no rasgo da ponte com uma lâmina de teste. Trave os dois M4 da braçadeira quando encontrar a posição de trabalho. Aproxime a objetiva usando o carro inteiro e faça o foco pela roda. Confira a distância de trabalho real e a folga em todo o movimento manual do U-Slide.
3. Para testar o foco agora, ilumine a lâmina por cima com uma fonte de luz externa. Os dois porta-lentes podem ser montados separadamente para experimentar a posição das lentes mais adiante.
4. O U-Slide que você já projetou tem vidro de aproximadamente **0,9 mm** de um lado e lamínula de **0,13–0,16 mm** do outro. Na configuração invertida, a objetiva vê pela face de baixo. Se essa face for o vidro grosso, a objetiva 0,17 pode perder nitidez ou ficar sem distância de trabalho suficiente. Valide primeiro com a lamínula voltada para baixo em uma amostra de teste que possa operar assim. Para a câmara com poços, confira qual face pode ficar para baixo sem vazar antes de mudar a orientação.

O espaço para o plugue USB e o alojamento RMS foram dimensionados por estimativa. O ajuste final da objetiva e a nitidez do U-Slide ainda precisam de conferência física.

## Arquivos-fonte

A pasta `fonte` contém o gerador, o perfil em JSON e os arquivos do visualizador. Para regenerar os mesmos arquivos na raiz do projeto:

```bash
uv venv /tmp/microscopio-env
uv pip install --python /tmp/microscopio-env/bin/python manifold3d numpy trimesh
npm install --prefix /tmp/microscopio-js three@0.180.0 esbuild@0.25.12
NODE_PATH=/tmp/microscopio-js/node_modules /tmp/microscopio-js/node_modules/.bin/esbuild fonte/visual.js --bundle --minify --legal-comments=inline --outfile=/tmp/microscopio-view.js
/tmp/microscopio-env/bin/python fonte/gerar.py /tmp/microscopio-view.js
```
