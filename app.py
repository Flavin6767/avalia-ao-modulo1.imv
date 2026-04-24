import streamlit  as st

st.title("Meu primeiro programa Streamlit ❤️")
st.subheader("Calculadora IMC 📱")

altura = st.number_input("Digite a sua altura: ", min_value = 0.0)
peso = st.number_input("Digite o seu peso: ", min_value = 0.0)

if st.button("Calcular:"):
    imc = peso / altura ** 2
    st.success(f"Seu imc é: {imc}")

    if imc < 18.5:
        st.image("https://pbs.twimg.com/media/Fvpvz5iX0AEjtWb.jpg")
        st.error("Abaixo do peso")
        st.audio("https://www.myinstants.com/media/sounds/a-risada-do-kiko.mp3",autoplay=True)

    elif imc < 24.9:
        st.image("https://ofuxico.com.br/img/galeria/2014/08/223664.jpg")
        st.sucess("Peso normal")

    elif imc < 29.9:
        st.image("https://paponoconsultorio.com.br/wp-content/uploads/2023/10/sobrepeso-apertar-a-gordura-da-b.jpg")
        st.warning("Sobrepeso")

    elif imc < 34.9:
        st.image("https://i.pinimg.com/564x/83/25/37/832537100e19da69f9fc05a484fc4643.jpg")
        st.warning("Obesidade Grau I")

    elif imc < 39.9:
        st.image("https://revistaaz.com.br/wp-content/uploads/2023/06/obesidade.jpg")
        st.warning("Obesidade Grau II")

    else:
        st.image("https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhsjFvXN9XBKya8TrpKG12jvHgPfWsOes8Ttly_NPjgtHj4J_zAefvneuK81LWPqE5Fo0EcGvxmCl_Z88BdaMoVv2kRGlXG17ze0LPp4NeLJHQrtbZaE2edmCN8Z3Z10-wyKpx1bl24OPo/s600/obesidade.jpg")
        st.warning("Obesidade Grau III") 