import streamlit as st
import pandas as pd
from PIL import Image



def main():
    st.title("Mountains in Bolivia")
    st.subheader("by Hugo Alconini")

    st.write("Bolivia has three main regions as we know: In the west, the Andine region; hear we can find amazing landscapes and the most important mountains are located there. The typical altitude in this place is between 3500 - 4000 m.s.n.m. The valleys are located in the middle. Hear there aren't higher mountains or hills.")
    img1 = Image.open("Diapositiva1.JPG")
    st.image(img1, use_container_width=True)
    st.write("SAJAMA MOUNTAIN")
    st.write("Sajama Mountain is located in the west of Oruro.")
    img2 = Image.open("SAJAMA.jpg")
    st.image(img2, use_container_width=True)

    st.write("ILLIMANI MOUNTAIN")
    st.write("Illimani Mountain is located in front of La Paz city.")
    img3 = Image.open("illimani.jpg")
    st.image(img3, use_container_width=True)

    st.write("ILLAMPU MOUNTAIN")
    st.write("Illampu Mountain is located in the north of La Paz city.")
    img4 = Image.open("illampu.jpg")
    st.image(img4, use_container_width=True)

    st.write("LICANCABUR VOLCANO")
    st.write("Licancabur volcano is located in the souht-west of Bolivia.")
    img5 = Image.open("licancabur.jpg")
    st.image(img5, use_container_width=True)

    st.write("PARINACOTA VOLCANO")
    st.write("Parinacota volvano is located in west of Oruro too. It is in the border with Chile")
    img6 = Image.open("parinacota.jpg")
    st.image(img6, use_container_width=True)

    st.write("UTURUNCU VOLCANO")
    st.write("Uturuncu volcano is located in the south west of Bolivia. It is near of the Licancabur volcano.")
    img7 = Image.open("Uturuncu.jpg")
    st.image(img7, use_container_width=True)

    st.write("OBISPO HILL")
    st.write("It is in the center south of Bolivia. It isn't high")
    img8 = Image.open("obispo.jpg")
    st.image(img8, use_container_width=True)
if __name__ == "__main__":
    main()