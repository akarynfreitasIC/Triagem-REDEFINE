
import streamlit as st

st.set_page_config(page_title="Triagem de Elegibilidade – REDEFINE-HF", page_icon="✅", layout="centered")

st.title("Triagem de Elegibilidade – REDEFINE-HF")
st.caption("Versão 1.0 (29/10/2025) • Baseado no protocolo REDEFINE-HF – critérios de inclusão/exclusão")

st.markdown("""
**Instruções**  
Responda **Sim/Não** para cada critério. Ao final, o sistema indicará se o paciente é **Elegível** ou **Não elegível**.
""")

# ===========================
# Inclusão
# ===========================
st.header("Critérios de Inclusão")

fail_inclusion = []

consent = st.radio("1) O paciente assinou o termo de consentimento livre e esclarecido (TCLE)?", ["Sim", "Não"], horizontal=True)
if consent == "Não":
    fail_inclusion.append("Sem TCLE.")

idade = st.number_input("2) Idade (anos)", min_value=0, max_value=120, step=1, value=60)
if idade < 18:
    fail_inclusion.append("Idade < 18 anos.")

nyha = st.selectbox("3) Classe funcional NYHA", ["I", "II", "III", "IV"], index=1)
if nyha == "I":
    fail_inclusion.append("NYHA classe I (exige II–IV).")

feve = st.number_input("4) Fração de ejeção do ventrículo esquerdo (FEVE, %)", min_value=10.0, max_value=80.0, step=0.5, value=30.0)
if feve >= 40:
    fail_inclusion.append("FEVE ≥ 40% (exige < 40%).")

st.markdown("5) Diagnóstico de insuficiência cardíaca crônica (≥ 6 semanas) documentado e clinicamente estável:")
hf = st.radio("Confirmado pelo investigador?", ["Sim", "Não"], horizontal=True)
if hf == "Não":
    fail_inclusion.append("Sem diagnóstico de IC crônica estável.")

st.markdown("6) NT-proBNP elevado conforme critérios de elegibilidade (ajustado para FA):")
af = st.radio("O paciente está em fibrilação atrial?", ["Sim", "Não"], horizontal=True)
ntprobnp = st.number_input("NT-proBNP (pg/mL)", min_value=0.0, step=1.0, value=1500.0)
if af == "Sim":
    if ntprobnp < 1000:
        fail_inclusion.append("NT-proBNP < 1000 pg/mL com FA (exige ≥ 1000).")
else:
    if ntprobnp < 600:
        fail_inclusion.append("NT-proBNP < 600 pg/mL (exige ≥ 600).")

st.markdown("7) Paciente em terapia otimizada de acordo com diretrizes atuais (iSGLT2, ARNI/iECA/ARB, BB, ARM, diurético conforme tolerância):")
gdmt = st.radio("Terapia otimizada conforme elegibilidade e tolerância?", ["Sim", "Não"], horizontal=True)
if gdmt == "Não":
    fail_inclusion.append("Terapia otimizada ausente.")

# ===========================
# Exclusão
# ===========================
st.header("Critérios de Exclusão")

exclusion = []

ex1 = st.radio("1) IC causada por cardiomiopatia infiltrativa, hipertensiva isolada, pericardite constritiva, CMH obstrutiva, congênita complexa ou doença valvar primária grave não tratada?", ["Não", "Sim"], horizontal=True)
if ex1 == "Sim":
    exclusion.append("IC por etiologia específica que exclui.")

ex2 = st.radio("2) Infarto agudo do miocárdio, revascularização, cirurgia cardíaca ou TRC nas últimas 12 semanas?", ["Não", "Sim"], horizontal=True)
if ex2 == "Sim":
    exclusion.append("Evento/procedimento cardíaco <12 semanas.")

ex3 = st.radio("3) Doença renal avançada (TFGe < 25 mL/min/1,73m²) ou em diálise?", ["Não", "Sim"], horizontal=True)
if ex3 == "Sim":
    exclusion.append("TFGe < 25 mL/min/1,73m² ou diálise.")

ex4 = st.radio("4) Hipercalemia (K+ ≥ 5,5 mmol/L) persistente apesar de tratamento?", ["Não", "Sim"], horizontal=True)
if ex4 == "Sim":
    exclusion.append("Hipercalemia ≥ 5,5 mmol/L persistente.")

ex5 = st.radio("5) Expectativa de vida <1 ano por causas não cardíacas ou condição que compromete adesão?", ["Não", "Sim"], horizontal=True)
if ex5 == "Sim":
    exclusion.append("Expectativa de vida <1 ano ou baixa adesão.")

ex6 = st.radio("6) Uso recente (<30 dias) de outro agente experimental?", ["Não", "Sim"], horizontal=True)
if ex6 == "Sim":
    exclusion.append("Uso recente de outro fármaco experimental.")

ex7 = st.radio("7) Gestante, lactante ou planejando gravidez durante o estudo?", ["Não", "Sim"], horizontal=True)
if ex7 == "Sim":
    exclusion.append("Gestante/lactante/planejando gravidez.")

# ===========================
# Resultado
# ===========================
st.divider()
st.subheader("Resultado da Triagem")

if len(fail_inclusion) == 0 and len(exclusion) == 0:
    st.success("✅ ELEGÍVEL para o estudo REDEFINE-HF.")
else:
    st.error("❌ NÃO ELEGÍVEL para o estudo REDEFINE-HF.")

    if len(fail_inclusion) > 0:
        st.markdown("**Falhas nos critérios de inclusão:**")
        for f in fail_inclusion:
            st.markdown(f"- {f}")

    if len(exclusion) > 0:
        st.markdown("**Critérios de exclusão presentes:**")
        for e in exclusion:
            st.markdown(f"- {e}")

st.caption("Ferramenta auxiliar de triagem baseada no protocolo REDEFINE-HF (versão 2025).")
