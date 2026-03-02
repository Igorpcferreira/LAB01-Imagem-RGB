# LAB01 - Imagem RGB

Laboratório 01 — **Leitura, Exibição e Separação de Canais RGB** usando **Python + OpenCV (cv2)**.

> **Objetivo:** praticar leitura de arquivos **JPEG** e entender a decomposição de cores no espaço **RGB** (lembrando que o OpenCV trabalha por padrão em **BGR**).

## O que este projeto faz (requisitos do enunciado)

1. Lê uma imagem JPEG via `cv2.imread()`.
2. Exibe a **imagem original** em uma janela com título apropriado.
3. Separa a imagem em **três canais** (R, G, B) — no OpenCV a ordem lida é **B, G, R**.
4. Exibe **3 imagens em escala de cinza**, onde cada uma representa a **intensidade** de um canal.
5. Cada janela possui um **título descritivo** (ex.: “Canal Vermelho (R) - Intensidade”).

## Estrutura de pastas

```
LAB01-Imagem-RGB/
├─ assets/                # imagens .jpg usadas no laboratório
│  ├─ fruta01.jpg
│  ├─ fruta02.jpg
│  ├─ flores01.jpg
│  └─ flores02.jpg
├─ src/
│  └─ main.py             # script principal
├─ requirements.txt
└─ .gitignore
```

## Como rodar no IntelliJ IDEA

### 1) Pré-requisitos
- **Python 3.10+** instalado
- Plugin do Python habilitado no IntelliJ (ou IntelliJ IDEA com suporte a Python)

### 2) Abrir o projeto
1. **File > Open** e selecione a pasta `LAB01-Imagem-RGB`
2. Configure o **interpretador** do projeto:
   - **Settings/Preferences > Project > Python Interpreter**
   - Se não existir, crie um **Virtualenv** (recomendado)

### 3) Instalar dependências
No terminal do IntelliJ (na raiz do projeto):

**Windows (PowerShell)**
```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

**Linux/macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 4) Executar
Ainda na raiz do projeto:

```bash
python src/main.py
```

Para testar com outra imagem do `assets/`:

```bash
python src/main.py --image assets/flores02.jpg
```

## Observações importantes

- `cv2.imread()` retorna a imagem em **BGR**, por isso o `cv2.split()` gera:
  - `b_channel, g_channel, r_channel`
- Cada canal é exibido como uma matriz 2D (8-bit), o que o OpenCV mostra corretamente como **escala de cinza**.


---

### Autor
Igor Ferreira
