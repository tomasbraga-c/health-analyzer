# 🏥 Health Analyzer — Analisador de Hábitos de Saúde Pessoal

Projeto de análise exploratória de dados pessoais de saúde, desenvolvido como prática de Python, Pandas e visualização de dados.

---

## 📋 Descrição

Este projeto analisa **30 dias de hábitos pessoais** — sono, hidratação, exercício, humor, calorias e passos — gerando visualizações e correlações para identificar padrões e tendências.

---

## 📊 Visualizações geradas

| Gráfico | Descrição |
|---|---|
| Sono | Horas dormidas por dia com meta de 8h |
| Humor | Nível de humor diário com meta |
| Água | Litros consumidos com meta de 2,5L |
| Passos | Passos por dia com meta de 8.000 |
| Correlação | Heatmap de correlação entre todos os hábitos |

> 📁 Todos os gráficos estão salvos na pasta `outputs/`

---

## 🛠️ Stack utilizada

- Python 3.x
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook

---

## 🚀 Como rodar localmente

**1. Clone o repositório:**
```bash
git clone https://github.com/[SEU_USUARIO]/[NOME_DO_REPO].git
cd [NOME_DO_REPO]
```

**2. Crie e ative o ambiente virtual:**
```bash
python -m venv venv
venv\Scripts\activate
```

**3. Instale as dependências:**
```bash
pip install pandas matplotlib seaborn notebook
```

**4. Abra o Jupyter Notebook:**
```bash
jupyter notebook
```

---

## 📁 Estrutura do projeto

health-analyzer/
│
├── data/
│   └── habitos.csv        # Base de dados com 30 dias de hábitos
│
├── outputs/
│   ├── sono.png
│   ├── humor.png
│   ├── agua.png
│   ├── passos.png
│   └── correlograma.png
│
├── notebooks/
│   └── analise.ipynb      # Notebook principal com toda a análise
│
└── README.md

---

## 💡 Principais descobertas

- 💧 **Hidratação e humor** tiveram a correlação positiva mais forte (+0.43)
- 😴 **Sono e humor** apresentaram correlação negativa inesperada (-0.33)
- 🏃 **Exercício** não mostrou relação forte com os demais hábitos no período analisado

---

## 🔮 Próximas atualizações planejadas

- [ ] Dashboard interativo com Plotly ou Streamlit
- [ ] Input de dados via formulário (sem editar o CSV manualmente)
- [ ] Alertas automáticos para dias abaixo das metas
- [ ] Análise de tendências semanais e mensais
- [ ] Exportação de relatório em PDF com resumo dos hábitos

## 👨‍💻 Autor

Desenvolvido por **Tomás Braga** — estudante de Engenharia de Software.

[![GitHub](https://img.shields.io/badge/GitHub-[SEU_USUARIO]-black?logo=github)](https://github.com/tomasbraga-c)


