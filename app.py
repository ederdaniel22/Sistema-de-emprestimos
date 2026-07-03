import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Configuração da página
st.set_page_config(page_title="Previsão de Empréstimo", layout="centered")

# Carregar o modelo treinado
@st.cache_resource
def load_model():
    return joblib.load('random_forest_model.pkl')

model = load_model()

# Título e Descrição
st.title('🏦 Sistema de Previsão de Aprovação de Empréstimos')
st.write('Este aplicativo utiliza Inteligência Artificial (Random Forest) para prever o valor do empréstimo a ser sancionado com base nas informações do cliente.')

# Criando colunas para organizar o layout
col1, col2 = st.columns(2)

with col1:
    age = st.number_input('Idade (Anos)', min_value=18, max_value=100, value=35)
    income = st.number_input('Renda (USD)', min_value=0.0, value=2500.0, step=100.0)
    expenses = st.number_input('Despesas Atuais com Empréstimo (USD)', min_value=0.0, value=400.0, step=50.0)
    dependents = st.number_input('Número de Dependentes', min_value=0.0, max_value=20.0, value=2.0, step=1.0)

with col2:
    defaults = st.selectbox('Número de Inadimplências Anteriores', [0, 1])
    property_age = st.number_input('Idade da Propriedade (Dias)', min_value=0.0, value=2000.0, step=100.0)
    property_type = st.selectbox('Tipo de Propriedade (1 a 4)', [1, 2, 3, 4])
    co_applicant = st.selectbox('Possui Co-requerente?', [0, 1], format_func=lambda x: 'Sim' if x == 1 else 'Não')

# Botão para realizar a previsão
if st.button('🚀 Prever Valor do Empréstimo'):
    # Montar o dataframe com os dados inseridos
    input_data = pd.DataFrame({
        'Age': [age],
        'Income (USD)': [income],
        'Current Loan Expenses (USD)': [expenses],
        'Dependents': [dependents],
        'No. of Defaults': [defaults],
        'Property Age': [property_age],
        'Property Type': [property_type],
        'Co-Applicant': [co_applicant]
    })

    # Realizar a predição
    prediction = model.predict(input_data)
    
    # Mostrar o resultado
    st.success(f'💸 Valor Previsto para Aprovação: **USD {prediction[0]:,.2f}**')
    st.balloons()
