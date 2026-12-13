# Site Edital no Ponto — como colocar no ar

Esta pasta já é o site inteiro. Não precisa instalar nada nem "compilar" nada.

## O que tem aqui

| Endereço (depois de publicado) | Arquivo | O que é |
|---|---|---|
| `/` | `index.html` | Página inicial da marca, com as 2 apostilas |
| `/pm-sp/` | `pm-sp/index.html` | Página de vendas PM-SP (R$ 25), botões para `pay.hotmart.com/N108922663W` |
| `/seduc-sp/` | `seduc-sp/index.html` | Página de vendas SEDUC-SP (R$ 14,90), botões para `pay.hotmart.com/G108917826H` |

O resto são imagens, o ícone da aba (favicon), a fonte Outfit e as imagens que aparecem quando alguém compartilha o link no WhatsApp/Facebook (`compartilhar.jpg`).

---

## Passo 1 — Subir para o GitHub (uns 5 minutos, tudo pelo navegador)

1. Entre em github.com com sua conta.
2. Clique no **+** (canto de cima, à direita) → **New repository**.
3. Nome: `site-editalnoponto`. Pode deixar **Public** (o site já é público mesmo; não há senha nem dado pessoal aqui).
4. Clique em **Create repository**.
5. Na tela seguinte, clique no link **uploading an existing file**.
6. Abra esta pasta no seu computador, selecione **tudo o que está DENTRO dela** (não a pasta em si) e arraste para a página do GitHub. Confira se as pastas `pm-sp`, `seduc-sp`, `img` e `fonts` foram junto.
7. Clique em **Commit changes**.

Pronto: o `index.html` precisa aparecer logo na primeira tela do repositório, não dentro de outra pasta.

## Passo 2 — Criar o site no Render (uns 5 minutos)

1. Entre em render.com e faça login com a mesma conta do GitHub (botão "GitHub").
2. Clique em **New +** → **Static Site**.
3. Conecte o GitHub (autorize o Render a ver o repositório `site-editalnoponto`) e escolha esse repositório.
4. Preencha:
   - **Name:** `editalnoponto`
   - **Branch:** `main`
   - **Build Command:** deixe **em branco**
   - **Publish Directory:** `.` (só um ponto)
5. Clique em **Create Static Site**. Em 1 ou 2 minutos aparece um endereço do tipo `https://editalnoponto.onrender.com`.
6. Teste: abra o endereço, depois `/pm-sp/` e `/seduc-sp/`, e clique nos botões de compra (devem abrir o checkout da Hotmart).

Plano gratuito do Render para site estático serve bem aqui (não "dorme" como os servidores grátis).

## Passo 3 — Ligar o domínio editalnoponto.com.br (depois de registrar)

1. Registre `editalnoponto.com.br` no **registro.br** (passo seu: CPF/CNPJ e pagamento).
2. No Render, abra o site → **Settings** → **Custom Domains** → **Add Custom Domain** → digite `editalnoponto.com.br`. Adicione também `www.editalnoponto.com.br`.
3. O Render mostra quais registros criar. Normalmente:
   - para `editalnoponto.com.br`: registro **A** apontando para `216.24.57.1`
   - para `www`: registro **CNAME** apontando para `editalnoponto.onrender.com`
   Use sempre o que aparecer na tela do Render, se for diferente.
4. No registro.br: seu domínio → **DNS** → **Editar zona** (se pedir, ative o "modo avançado"/DNS do registro.br) → crie os 2 registros acima → salve.
5. Volte ao Render e clique em **Verify**. Pode levar de minutos a algumas horas. O cadeado (HTTPS) é criado sozinho, de graça.

## Passo 4 — Trocar o link dos anúncios

Só quando o domínio estiver abrindo com cadeado: nos anúncios da Meta, o destino pode passar a ser `https://editalnoponto.com.br/pm-sp/` e `https://editalnoponto.com.br/seduc-sp/` (hoje eles vão direto para o checkout da Hotmart). Trocar o destino faz o anúncio voltar para análise; decidimos juntos quando fazer.

## Observações

- As imagens de compartilhamento usam o endereço `https://editalnoponto.com.br`. Enquanto o domínio não estiver ligado, um link `onrender.com` colado no WhatsApp pode aparecer sem imagem. Isso se resolve sozinho quando o domínio funcionar. Se o domínio for outro, basta trocar `editalnoponto.com.br` nos 3 arquivos `index.html`.
- Para mudar preço, texto ou checkout: edite o `index.html` da página direto no GitHub (ícone do lápis) e salve. O Render atualiza o site sozinho em 1 ou 2 minutos.
- O código que gerou esta pasta está em `site-editalnoponto-codigo/` (fora do site, não precisa subir).
