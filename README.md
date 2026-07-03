# 🏦 Sistema de Previsão de Aprovação de Empréstimos

Um aplicativo web interativo que utiliza **Machine Learning** (Random Forest) para prever o valor de empréstimos a serem aprovados com base nas informações do cliente.

## 📋 Descrição

Este projeto implementa uma solução inteligente para análise de concessão de crédito. O sistema utiliza um modelo Random Forest treinado para processar dados demográficos e financeiros do cliente e retornar uma previsão do valor de empréstimo que pode ser aprovado.

## ✨ Funcionalidades

- ✅ Interface web intuitiva e responsiva (Streamlit)
- 📊 Previsão baseada em inteligência artificial (Random Forest)
- 📝 Formulário interativo com validação de entrada
- 💰 Cálculo em tempo real do valor de empréstimo previsto
- 📱 Compatível com dispositivos desktop e mobile

## 📋 Requisitos

- Python 3.8+
- Pip (gerenciador de pacotes Python)
- Ambiente virtual (recomendado)

## 🚀 Instalação

### 1. Clonar o repositório

```bash
git clone <seu-repositorio>
cd "Projetos Prontos"
```

### 2. Criar e ativar ambiente virtual

**No Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**No Windows (Git Bash):**

```bash
python -m venv venv
source venv/Scripts/activate
```

**No Linux/macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências Python

```bash
pip install -r requirements.txt
```

## 💻 Como Usar

1. Certifique-se de que o ambiente virtual está ativado (veja `(venv)` no prompt)

2. Execute o aplicativo:

```bash
streamlit run app.py
```

3. O navegador abrirá automaticamente em `http://localhost:8501`

4. Preencha os dados do cliente:
   - **Idade**: 18 a 100 anos
   - **Renda**: Valor em USD
   - **Despesas atuais com empréstimo**: Valor em USD
   - **Número de dependentes**: 0 a 20
   - **Inadimplências anteriores**: 0 ou 1
   - **Idade da propriedade**: Em dias
   - **Tipo de propriedade**: 1 a 4
   - **Co-requerente**: Sim ou Não

5. Clique em **🚀 Prever Valor do Empréstimo** para obter a previsão

## 📁 Estrutura do Projeto

```
Projetos Prontos/
├── app.py                      # Aplicativo principal Streamlit
├── random_forest_model.pkl     # Modelo treinado
├── requirements.txt            # Dependências Python
├── package.json               # Configuração Node.js
├── .gitignore                 # Arquivos ignorados pelo Git
├── README.md                  # Este arquivo
└── venv/                      # Ambiente virtual (não commitado)
```

## 🔧 Dependências Python

- **streamlit**: Framework para criar aplicações web
- **pandas**: Manipulação de dados
- **numpy**: Computação científica
- **joblib**: Serialização de modelos

## 📊 Modelo de Machine Learning

O modelo utilizado é um **Random Forest** que foi treinado com os seguintes features:

- Age (Idade)
- Income (Renda)
- Current Loan Expenses (Despesas com Empréstimo)
- Dependents (Dependentes)
- No. of Defaults (Inadimplências)
- Property Age (Idade da Propriedade)
- Property Type (Tipo de Propriedade)
- Co-Applicant (Co-requerente)

**Output:** Valor previsto do empréstimo a ser aprovado (em USD)

## 🚀 Deploy

Para compartilhar o aplicativo online, você pode usar:

- **Streamlit Cloud**: [https://streamlit.io/cloud](https://streamlit.io/cloud)
- **Heroku**: [https://www.heroku.com](https://www.heroku.com)
- **Railway**: [https://railway.app](https://railway.app)

## 📝 Contribuições

Contribuições são bem-vindas! Sinta-se livre para:

- Reportar bugs
- Sugerir novas funcionalidades
- Fazer pull requests

## 👨‍💻 Autor

**Eder Daniel Domingues**

## 📄 Licença

ISC

## 📞 Suporte

Em caso de dúvidas ou problemas, abra uma issue no repositório.

---

**Desenvolvido com ❤️ usando Python e Streamlit**
