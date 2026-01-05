import streamlit as st
from transformers import pipeline, AutoModelForSequenceClassification, AutoTokenizer

# Cargar modelo
model = AutoModelForSequenceClassification.from_pretrained("models/modelo_manipulacion")
tokenizer = AutoTokenizer.from_pretrained("models/modelo_manipulacion")

clasificador = pipeline("text-classification", model=model, tokenizer=tokenizer, top_k=None)

st.title("Detector de Manipulación Emocional")
st.write("Ingresa una frase y el modelo te dirá si contiene manipulación emocional")

frase = st.text_area("Escribe tu mensaje:", placeholder="Ejemplo: Si realmente me quisieras, harías esto por mí")

# Botón para analizar
analizar = st.button("Analizar Mensaje", type="secondary")

if frase and analizar:
    with st.spinner('Analizando...'):
        resultado = clasificador(frase)
        
        # Obtener ambas predicciones
        manipulacion_score = 0
        no_manipulacion_score = 0
        
        for r in resultado[0]:
            if "1" in r['label']:  # manipulación
                manipulacion_score = r['score']
            else:  # no manipulación
                no_manipulacion_score = r['score']
        
        # Mostrar resultado
        if manipulacion_score > no_manipulacion_score:
            st.error(f"⚠️ **POSIBLE MANIPULACIÓN DETECTADA**")
            st.write(f"Confianza: {manipulacion_score:.1%}")
        else:
            st.success(f"✅ **Comunicación saludable**")
            st.write(f"Confianza: {no_manipulacion_score:.1%}")
        
        # Mostrar ambas puntuaciones
        st.write("---")
        st.write("**Puntuaciones detalladas:**")
        st.write(f"• No manipulación: {no_manipulacion_score:.1%}")
        st.write(f"• Manipulación: {manipulacion_score:.1%}")
