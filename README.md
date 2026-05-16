# Pipeline Analítico de Vendas — Amazon India (P&L)

## Sobre o Projeto

Projeto desenvolvido para estudo aprofundado da biblioteca `pandas`, simulando um pipeline analítico de dados de e-commerce. O objetivo é transformar dados brutos de vendas em um relatório financeiro de Margem de Lucro Real (P&L), cruzando dados transacionais com custos operacionais.

Dataset público utilizado: [Unlock Profits with E-Commerce Sales Data — Kaggle](https://www.kaggle.com/datasets/thedevastator/unlock-profits-with-e-commerce-sales-data)

---

## Arquivos de Entrada

| Arquivo | Descrição |
|---|---|
| `Amazon Sale Report.csv` | Relatório de vendas da Amazon India. Contém pedidos, SKUs, quantidades, valores e status de envio. |
| `Expense IIGF.csv` | Planilha de custos operacionais da operação, como frete, hospedagem e despesas diversas. |

> Os arquivos devem estar dentro de uma pasta chamada `amazonDS/` na raiz do projeto.

---

## Nota sobre o Transfer Price (TP)

O dataset original do Kaggle contém uma tabela de precificação (`May-2022.csv`), mas ela não possui nenhuma chave relacional compatível com o `Amazon Sale Report`. Por isso, o campo `tp` (Transfer Price — custo de aquisição/fabricação por SKU) é **gerado como mock**, com valores fictícios atribuídos a cada SKU único.

Para garantir reprodutibilidade, o mock utiliza `numpy.random.default_rng(seed=3)`, o que garante os mesmos valores a cada execução.

---

## Como Rodar Localmente

### Dependências

```bash
uv add pandas numpy
```

### Estrutura esperada

```
projeto/
│
├── amazonDS/
│   ├── Amazon Sale Report.csv
│   └── Expense IIGF.csv
│
├── main.py
└── requirements.txt
```

### Execução

```bash
python main.py
```

---

## Arquivos de Saída

| Arquivo | Descrição |
|---|---|
| `base_granular.csv` | Base analítica com todos os pedidos válidos, enriquecida com o Transfer Price por SKU e o custo total por linha (`cogs = qty * tp`). |
| `final_relatory.csv` | Relatório P&L consolidado com receita total, COGS total, margem bruta, despesas operacionais e lucro líquido real. |

---

## Fases do Pipeline

1. **Extração** — leitura otimizada dos CSVs com `usecols`
2. **Limpeza** — padronização de SKUs, remoção de nulos, filtro de pedidos válidos
3. **Enriquecimento** — merge com tabela de custos mockada
4. **Modelagem** — cálculo de COGS, agrupamento mensal, derivação de margens
5. **Exportação** — geração da base granular e do P&L final
