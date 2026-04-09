import streamlit as st  # Käyttöliittymä
import psutil           # Järjestelmätietojen hakemiseen
import time             # Päivitysväliä varten

# 1. Sivun asetukset
st.set_page_config(page_title="Järjestelmän valvonta", layout="wide")

st.title("🖥️ PC:n reaaliaikainen valvontapaneeli")
st.write("Tämä sovellus seuraa tietokoneen suorituskykyä Pythonin avulla.")

# 2. Luodaan tyhjät elementit, joita päivitetään myöhemmin
# "st.empty" varaa paikan koodissa, jotta voi korvata sen uudella tiedolla
cpu_mittari = st.empty()
ram_mittari = st.empty()
kaavio = st.empty()

# Lista, johon kerätään historiadataa graafia varten
cpu_historia = []

# 3. Ikuinen silmukka (Main loop), joka päivittää tietoja
while True:
    # Haetaan tiedot psutil-kirjastolla
    cpu_kaytto = psutil.cpu_percent(interval=1)
    ram_tiedot = psutil.virtual_memory()
    
    # Lisätään uusi tieto listaan ja pidetään se max 20 mittauksessa
    cpu_historia.append(cpu_kaytto)
    if len(cpu_historia) > 20:
        cpu_historia.pop(0)

    # 4. Päivitetään käyttöliittymä
    # Käytetään sarakkeita (columns), jotta mittarit ovat vierekkäin
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(label="CPU Käyttöaste", value=f"{cpu_kaytto} %")
    
    with col2:
        st.metric(label="RAM Käyttö", value=f"{ram_tiedot.percent} %")

    # Piirretään viivakaavio CPU-historiasta
    st.line_chart(cpu_historia)
    
    # Odotetaan sekunti ennen seuraavaa päivitystä
    time.sleep(1)
    
    # Tyhjennetään sivu, jotta seuraava kierros ei piirrä uusia mittareita vanhojen alle
    
    st.rerun()