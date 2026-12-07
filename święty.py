import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

st.set_page_config(page_title="Generator Świętego Mikołaja", layout="centered")
st.title("🎅 Interaktywny Generator Świętego Mikołaja")

# --- PANEL BOCZNY (KONTROLA PARAMETRÓW) ---
st.sidebar.header("Modyfikuj Mikołaja:")

# 1. Wielkość brzucha
vel_brzuch = st.sidebar.slider("Wielkość brzucha", min_value=1.0, max_value=2.2, value=1.6, step=0.1)

# 2. Kolor skóry
kolor_skory = st.sidebar.selectbox(
    "Kolor skóry",
    options=["#ffdbac", "#f1c27d", "#e0ac69", "#c68642", "#8d5524"],
    format_func=lambda x: f"Odcień {x}"
)

# 3. Wielkość worka
vel_worek = st.sidebar.slider("Wielkość worka", min_value=0.5, max_value=2.0, value=1.0, step=0.1)

# 4. Wielkość brody (rozmiar pojedynczych kółek)
vel_broda = st.sidebar.slider("Wielkość brody", min_value=0.3, max_value=0.9, value=0.6, step=0.05)

# 5. Wielkość/Wysokość czapki
wys_czapki = st.sidebar.slider("Wysokość czapki", min_value=1.5, max_value=3.5, value=2.8, step=0.1)

# 6. Kolor stroju
kolor_stroju = st.sidebar.color_picker("Kolor stroju (czapka, płaszcz, spodnie)", "#FF0000")

# 7. Ilość prezentów
ilosc_prezentow = st.sidebar.slider("Ilość prezentów na ziemi", min_value=0, max_value=15, value=5, step=1)

# --- GENEROWANIE WYKRESU MATPLOTLIB ---
fig, ax = plt.subplots(figsize=(8, 10))
ax.set_facecolor('lightblue')
fig.patch.set_facecolor('lightblue')

# Generator losowości zablokowany ziarnem, aby prezenty nie skakały przy każdym ruchu suwaka
random.seed(42)

# Rysowanie prezentów na ziemi (zorder=0.8, pod butami i brzuchem)
kolory_prezentow = ['#FFD700', '#FF4500', '#008000', '#4169E1', '#8A2BE2', '#FF1493', '#00FFFF']
for _ in range(ilosc_prezentow):
    x_p = random.uniform(-2.8, 2.5)
    y_p = random.uniform(-3.9, -3.2)
    szer_p = random.uniform(0.3, 0.6)
    wys_p = random.uniform(0.3, 0.6)
    kolor_p = random.choice(kolory_prezentow)
    kolor_wstazki = random.choice([k for k in kolory_prezentow if k != kolor_p])
    
    # Pudełko
    pudelko = patches.Rectangle((x_p, y_p), width=szer_p, height=wys_p, color=kolor_p, zorder=0.8)
    ax.add_patch(pudelko)
    
    # Pionowa wstążka
    wstazka_v = patches.Rectangle((x_p + szer_p/2 - 0.04, y_p), width=0.08, height=wys_p, color=kolor_wstazki, zorder=0.85)
    # Pozioma wstążka
    wstazka_h = patches.Rectangle((x_p, y_p + wys_p/2 - 0.04), width=szer_p, height=0.08, color=kolor_wstazki, zorder=0.85)
    ax.add_patch(wstazka_v)
    ax.add_patch(wstazka_h)

# 1. Worek z prezentami (skalowany przez vel_worek)
worek_dol = patches.Ellipse((-1.7, -2.1), width=2.2 * vel_worek, height=1.8 * vel_worek, color='saddlebrown', zorder=1)
worek_gora = patches.Ellipse((-1.4, -1.3), width=1.0 * vel_worek, height=0.7 * vel_worek, color='saddlebrown', zorder=1)
ax.add_patch(worek_dol)
ax.add_patch(worek_gora)

# 2. Nogi i buty
noga_lewa = patches.Rectangle((-0.6, -3.6), width=0.4, height=0.5, color=kolor_stroju, zorder=0.9)
but_lewy = patches.Ellipse((-0.4, -3.6), width=0.6, height=0.3, color='black', zorder=1.1)
noga_prawa = patches.Rectangle((0.2, -3.6), width=0.4, height=0.5, color=kolor_stroju, zorder=0.9)
but_prawy = patches.Ellipse((0.4, -3.6), width=0.6, height=0.3, color='black', zorder=1.1)
ax.add_patch(noga_lewa)
ax.add_patch(but_lewy)
ax.add_patch(noga_prawa)
ax.add_patch(but_prawy)

# 3. Okrągły brzuch (skalowany przez vel_brzuch)
brzuch = patches.Circle((0, -1.8), radius=vel_brzuch, color=kolor_stroju, zorder=1)
ax.add_patch(brzuch)

# Dynamiczna szerokość pasa w zależności od promienia brzucha
szerokosc_pasa = vel_brzuch * 1.775
pas = patches.Rectangle((-szerokosc_pasa/2, -2.5), width=szerokosc_pasa, height=0.35, color='black', zorder=1.5)
ax.add_patch(pas)

# Klamra pasa
klamra_zew = patches.Rectangle((-0.3, -2.55), width=0.6, height=0.45, color='gold', zorder=1.6)
klamra_wew = patches.Rectangle((-0.15, -2.45), width=0.3, height=0.25, color='black', zorder=1.7)
ax.add_patch(klamra_zew)
ax.add_patch(klamra_wew)

# 4. Ręce i rękawiczki
reka_lewa = patches.Ellipse((-1.6, -1.45), width=1.8, height=0.4, angle=20, color=kolor_stroju, zorder=1.5)
mankiet_lewy = patches.Ellipse((-2.4, -1.72), width=0.3, height=0.2, angle=20, color='white', zorder=1.6)
rekawiczka_lewa = patches.Circle((-2.52, -1.76), radius=0.15, color='green', zorder=1.5)

reka_prawa = patches.Ellipse((1.6, -1.25), width=1.8, height=0.4, angle=-20, color=kolor_stroju, zorder=1.5)
mankiet_prawy = patches.Ellipse((2.4, -1.52), width=0.3, height=0.2, angle=-20, color='white', zorder=1.6)
rekawiczka_prawa = patches.Circle((2.52, -1.56), radius=0.15, color='green', zorder=1.5)

ax.add_patch(reka_lewa)
ax.add_patch(mankiet_lewy)
ax.add_patch(rekawiczka_lewa)
ax.add_patch(reka_prawa)
ax.add_patch(mankiet_prawy)
ax.add_patch(rekawiczka_prawa)

# 5. Twarz (wybrany kolor skóry)
twarz = patches.Circle((0, 0), radius=1.5, color=kolor_skory, zorder=2)
ax.add_patch(twarz)

# Włosy (boki głowy pod czapką, zorder=2.1)
wlosy_lewe = patches.Ellipse((-1.2, 0.4), width=0.6, height=1.0, angle=20, color='white', zorder=2.1)
wlosy_prawe = patches.Ellipse((1.2, 0.4), width=0.6, height=1.0, angle=-20, color='white', zorder=2.1)
ax.add_patch(wlosy_lewe)
ax.add_patch(wlosy_prawe)

# Broda (skalowana przez vel_broda)
beard_positions = [
    (-1.2, -0.6), (-0.8, -1.1), (-0.3, -1.4), (0.3, -1.4), (0.8, -1.1), (1.2, -0.6),
    (-0.9, -0.3), (-0.5, -0.8), (0, -1.1), (0.5, -0.8), (0.9, -0.3),
    (-0.5, -0.3), (0, -0.6), (0.5, -0.3)
]
for pos in beard_positions:
    broda_part = patches.Circle(pos, radius=vel_broda, color='white', zorder=3)
    ax.add_patch(broda_part)

was_lewy = patches.Ellipse((-0.4, -0.2), width=0.9, height=0.4, angle=-15, color='white', zorder=5)
was_prawy = patches.Ellipse((0.4, -0.2), width=0.9, height=0.4, angle=15, color='white', zorder=5)
ax.add_patch(was_lewy)
ax.add_patch(was_prawy)

nos = patches.Ellipse((0, -0.1), width=0.4, height=0.3, color='red', zorder=6)
ax.add_patch(nos)

oko_lewe = patches.Circle((-0.5, 0.3), radius=0.12, color='black', zorder=4)
oko_prawe = patches.Circle((0.5, 0.3), radius=0.12, color='black', zorder=4)
blysk_lewy = patches.Circle((-0.46, 0.34), radius=0.03, color='white', zorder=5)
blysk_prawy = patches.Circle((0.54, 0.34), radius=0.03, color='white', zorder=5)
ax.add_patch(oko_lewe)
ax.add_patch(oko_prawe)
ax.add_patch(blysk_lewy)
ax.add_patch(blysk_prawy)

brw_lewa = patches.Ellipse((-0.5, 0.55), width=0.4, height=0.15, angle=10, color='white', zorder=4)
brw_prawa = patches.Ellipse((0.5, 0.55), width=0.4, height=0.15, angle=-10, color='white', zorder=4)
ax.add_patch(brw_lewa)
ax.add_patch(brw_prawa)

# Czapka Mikołaja (wysokość kontrolowana przez wys_czapki, kolor przez kolor_stroju)
czapka_trojkat = patches.Polygon([[-1.4, 0.8], [1.4, 0.8], [0, wys_czapki]], color=kolor_stroju, zorder=4)
ax.add_patch(czapka_trojkat)

futerko = patches.Rectangle((-1.5, 0.6), width=3, height=0.35, color='white', zorder=5)
ax.add_patch(futerko)

pompon = patches.Circle((0, wys_czapki + 0.1), radius=0.25, color='white', zorder=5)
ax.add_patch(pompon)

# Ustawienia wykresu
ax.set_xlim(-3.2, 3.0)
ax.set_ylim(-4.2, 4.0)
ax.set_aspect('equal')
ax.axis('off')

# Wyświetlenie rysunku w Streamlit
st.pyplot(fig)
