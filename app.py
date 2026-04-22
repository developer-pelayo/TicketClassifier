import streamlit as st
from classifier import predict_ticket

st.set_page_config(page_title="AI Ticket Classifier", page_icon="🎫", layout="centered")

st.title("🎫 AI Ticket Classifier")
st.caption("Clasifica tickets de soporte por categoría, urgencia y equipo.")

st.markdown("### Escribe un ticket")
subject = st.text_input("Asunto del ticket", placeholder="Ejemplo: No puedo entrar a mi cuenta")
message = st.text_area(
    "Mensaje del ticket",
    placeholder="Describe aquí el problema del cliente..."
)

if st.button("Clasificar ticket"):
    if not subject.strip() or not message.strip():
        st.warning("Completa el asunto y el mensaje antes de clasificar.")
    else:
        result = predict_ticket(subject, message)

        st.markdown("## Resultado")
        col1, col2, col3 = st.columns(3)

        col1.metric("Categoría", result["category"])
        col2.metric("Urgencia", result["urgency"])
        col3.metric("Equipo", result["team"])

with st.expander("Ejemplo de ticket"):
    st.write("**Asunto:** App lenta")
    st.write("**Mensaje:** La aplicación tarda demasiado en cargar y a veces se queda en blanco.")