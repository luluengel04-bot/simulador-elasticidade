import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Simulador de Elasticidade", layout="centered")

st.title("📊 Simulador de Elasticidade-Preço da Demanda")
st.write("Escolha um perfil de consumidor, um produto e ajuste o preço para visualizar como a demanda se comporta com base na elasticidade.")

# Perfis e produtos com elasticidades pré-definidas
elasticidades = {
    "Estudante": {
        "Ingresso de Cinema": -1.5,
        "Lanche Rápido": -1.2,
        "Plano de Celular": -0.8
    },
    "Família": {
        "Supermercado": -0.7,
        "Energia Elétrica": -0.3,
        "Transporte Urbano": -0.6
    },
    "Empresa": {
        "Internet Corporativa": -0.2,
        "Software de Gestão": -0.4,
        "Material de Escritório": -0.9
    }
}

# Inputs do usuário
perfil = st.selectbox("Selecione o perfil do consumidor:", list(elasticidades.keys()))
produto = st.selectbox("Selecione o produto:", list(elasticidades[perfil].keys()))
preco_base = st.slider("Preço base do produto (R$):", min_value=5.0, max_value=100.0, value=30.0, step=1.0)

# Elasticidade associada
e = elasticidades[perfil][produto]

# Geração de preços simulados e cálculo da demanda
precos = np.linspace(preco_base * 0.5, preco_base * 1.5, 50)
qtd_base = 100  # quantidade inicial de referência
demanda = qtd_base * (precos / preco_base) ** e

# Gráfico com matplotlib
fig, ax = plt.subplots()
ax.plot(precos, demanda, label=f"Elasticidade: {e}", color='blue')
ax.axvline(preco_base, color='gray', linestyle='--', label="Preço base")
ax.set_xlabel("Preço (R$)")
ax.set_ylabel("Quantidade Demandada")
ax.set_title(f"{produto} - {perfil}")
ax.legend()
ax.grid(True)
st.pyplot(fig)

# Interpretação
st.subheader("📌 Interpretação")
st.markdown(f"**Elasticidade do produto:** {e}")
if abs(e) > 1:
    st.info("Demanda elástica: consumidores são sensíveis à variação de preço.")
elif abs(e) == 1:
    st.warning("Demanda unitária: variação proporcional entre preço e quantidade.")
else:
    st.success("Demanda inelástica: consumidores não reagem muito à variação de preço.")

st.caption("⚙️ Código gerado com ajuda de IA generativa para fins educacionais.")
