# Estrutura de Desenvolvimento dos Modelos de IA

Este repositório foi organizado para permitir que múltiplos modelos de IA sejam treinados, avaliados e comparados de forma padronizada.

Cada desenvolvedor deve criar sua própria estrutura de treinamento dentro da pasta `modelos/`, mantendo organização e rastreabilidade dos experimentos.

---

# Configuração do Ambiente Python

O projeto utiliza um único ambiente virtual compartilhado e um único arquivo `requirements` para todas as implementações.

## Criando o ambiente virtual

### Linux/macOS

```bash
python3 -m venv .venv
````

### Windows

```bash
python -m venv .venv
```

---

## Ativando o ambiente virtual

### Linux/macOS

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

---

## Instalando as dependências

Com o ambiente ativado:

```bash
pip install -r requirements
```

---

# Preparação do Dataset

Antes de iniciar qualquer treinamento, é necessário gerar o dataset organizado.

Execute o notebook:

```bash
organizes_datasets.ipynb
```

Após a execução, será criada a pasta:

```text
dataset/
```

Essa pasta conterá os dados organizados por classes/categorias e será utilizada pelos treinamentos.

---

# Estrutura Esperada do Projeto

```text
.
├── dataset/
├── modelos/
├── requirements
├── organizes_datasets.ipynb
└── README.md
```

---

# Como Criar um Novo Modelo

Cada modelo deve possuir sua própria pasta dentro de `modelos/`.

O nome da pasta deve representar claramente o modelo utilizado.

Exemplos:

```text
modelos/resnet50/
modelos/efficientnet_b0/
modelos/yolov8/
modelos/vit/
```

---

# Estrutura do Modelo

Dentro da pasta do modelo, devem existir:

* scripts de treinamento
* configurações
* métricas
* resultados
* variações de experimentos

Exemplo:

```text
modelos/
└── resnet50/
    ├── README.md
    ├── train.py # Executa o treinamento de todas as variações
    ├── variacao_01/
    ├── ...
    └── variacao_XX/
```

---

# Variações de Treinamento

Cada modelo deve possuir suas variações diferentes de treinamento.

As variações podem alterar, por exemplo:

Cada variação deve possuir seus próprios artefatos.

Exemplo:

```text
variacao_01/
├── config.json
├── results.json
├── model.py
├── logs.txt
└── graphs/
```

---

# Resultados dos Experimentos

Todos os resultados devem ser salvos em arquivos JSON.

Isso garante:

* padronização
* facilidade de análise
* compatibilidade com scripts de comparação
* reprodutibilidade

Exemplo de `results.json`:

```json
{
  "modelo": "resnet50",
  "variacao": "variacao_01",
  "epochs": 50,
  "batch_size": 32,
  "learning_rate": 0.001,
  "accuracy": 0.91,
  "precision": 0.89,
  "recall": 0.90,
  "f1_score": 0.895,
  "loss": 0.21,
  "tempo_treinamento_min": 47
}
```

---

# Exemplo de Organização Completa

```text
modelos/
└── efficientnet_b0/
    ├── README.md
    ├── train.py
    ├── variacao_01/
    │   ├── config.json
    │   ├── results.json
    │   └── model.pth
    │
    ├── variacao_02/
    │   ├── config.json
    │   ├── results.json
    │   └── model.pth
    │
    └── ...
```

---

# Boas Práticas

## Nomeação

Utilize nomes claros e padronizados:

### Correto:

```text
resnet50
efficientnet_b0
variacao_01
```

### Evitar:

```text
teste_final
modelo_novo2
aaa
```

---

## Reprodutibilidade

Cada variação deve conter:

* hiperparâmetros utilizados
* métricas finais
* seed utilizada
* versão das dependências

---

## Logs e Métricas

Salvar sempre:

* acurácia
* loss
* precision
* recall
* F1-score
* tempo de treinamento

---

# Objetivo

O objetivo desta estrutura é:

* facilitar comparação entre modelos
* manter organização dos experimentos
* garantir reprodutibilidade
* simplificar análise de resultados
* permitir colaboração entre diferentes desenvolvedores
