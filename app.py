import streamlit as st

st.title("Calculadora nutricional")

nombre = st.text_input("Nombre de la clienta")

sexo = st.selectbox("Sexo", ["Mujer", "Hombre"])

edad = st.number_input("Edad", min_value=0, max_value=120)
peso = st.number_input("Peso actual en kg", min_value=0.0)
altura = st.number_input("Altura en cm", min_value=0.0)
cintura = st.number_input("Cintura en cm", min_value=0.0)
cadera = st.number_input("Cadera en cm", min_value=0.0)

actividad = st.selectbox(
    "Nivel de actividad",
    [
        "Sedentario/a",
        "Actividad ligera",
        "Actividad moderada",
        "Actividad alta",
        "Actividad muy alta"
    ]
)

objetivo = st.selectbox(
    "Objetivo",
    [
        "Adelgazar",
        "Mantener",
        "Engordar"
    ]
)

if st.button("Calcular"):

    altura_m = altura / 100

    imc = peso / (altura_m ** 2)
    icc = cintura / cadera

    if sexo == "Mujer":
        geb = (10 * peso) + (6.25 * altura) - (5 * edad) - 161
    else:
        geb = (10 * peso) + (6.25 * altura) - (5 * edad) + 5

    if actividad == "Sedentario/a":
        factor_actividad = 1.2
    elif actividad == "Actividad ligera":
        factor_actividad = 1.375
    elif actividad == "Actividad moderada":
        factor_actividad = 1.55
    elif actividad == "Actividad alta":
        factor_actividad = 1.725
    else:
        factor_actividad = 1.9

    mantenimiento = geb * factor_actividad

    if objetivo == "Adelgazar":
        calorias = mantenimiento - 400
    elif objetivo == "Engordar":
        calorias = mantenimiento + 300
    else:
        calorias = mantenimiento

    proteinas = peso * 1.8
    grasas = peso * 0.8
    hidratos = (calorias - (proteinas * 4) - (grasas * 9)) / 4
    agua = peso * 35

    st.subheader(f"Resultados de {nombre}")

    st.write(f"IMC: {imc:.1f}")

    if imc < 18.5:
        st.info("Clasificación IMC: Bajo peso")
    elif imc < 25:
        st.success("Clasificación IMC: Normopeso")
    elif imc < 30:
        st.warning("Clasificación IMC: Sobrepeso")
    elif imc < 35:
        st.error("Clasificación IMC: Obesidad grado I")
    elif imc < 40:
        st.error("Clasificación IMC: Obesidad grado II")
    else:
        st.error("Clasificación IMC: Obesidad grado III")

    st.write(f"ICC cintura/cadera: {icc:.2f}")

    if sexo == "Mujer":
        if icc >= 0.85:
            st.warning("ICC elevado en mujer: posible mayor riesgo cardiometabólico.")
        else:
            st.success("ICC dentro de rango orientativo en mujer.")
    else:
        if icc >= 0.90:
            st.warning("ICC elevado en hombre: posible mayor riesgo cardiometabólico.")
        else:
            st.success("ICC dentro de rango orientativo en hombre.")

    st.write(f"Gasto energético basal estimado: {geb:.0f} kcal/día")
    st.write(f"Calorías de mantenimiento: {mantenimiento:.0f} kcal/día")
    st.write(f"Calorías recomendadas según objetivo: {calorias:.0f} kcal/día")

    st.write(f"Proteínas: {proteinas:.1f} g/día")
    st.write(f"Grasas: {grasas:.1f} g/día")
    st.write(f"Hidratos: {hidratos:.1f} g/día")
    st.write(f"Agua aproximada: {agua:.0f} ml/día")

    st.caption("Cálculos orientativos. No sustituyen valoración médica ni nutricional individualizada.")