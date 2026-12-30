import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go

# Impostazioni di pagina ottimizzate anche per mobile
st.set_page_config(
    page_title="AUTOPHAGY VISION AI - HUD",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS personalizzato con Media Queries per una reattività mobile perfetta
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stMetric {
        background-color: #1f2937;
        padding: 10px 15px;
        border-radius: 10px;
        border: 1px solid #374151;
        margin-bottom: 10px;
    }
    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }
    @media (max-width: 640px) {
        .block-container {
            padding: 0.5rem;
        }
        h1 {
            font-size: 1.8rem !important;
        }
    }
    </style>
""", unsafe_allow_html=True)

st.title("–– AUTOPHAGY VISION AI ––")

with st.expander("ℹ– Informazioni sul Progetto", expanded=False):
    st.markdown("""
    ### Descrizione del Sistema
    Gli occhiali sportivi intelligenti **AUTOPHAGY VISION AI** rappresentano uno strumento di bio-sensing e telemetria avanzata di grado professionale, progettato per atleti d'lite e ottimizzatori biologici.
    
    ### Scopo Clinico e Funzionale
    * **Monitoraggio dell'Autofagia in Tempo Reale**: Sensori non invasivi stimano l'attivazione dei processi di pulizia cellulare.
    * **Calcolo del Fattore K di Performance**: Calcola dinamicamente l'indice di efficienza bioenergetica.
    * **Feedback Visivo Diretto (HUD)**: Display a realt aumentata per ottimizzare ritmo e nutrizione.
    """)

# Sidebar per la configurazione dei parametri dei sensori
st.sidebar.header("⚙– Parametri")

sudore = st.sidebar.slider(
    "1. Biosensori Sudore (Glucosio/Chetoni)",
    min_value=0.0, max_value=1.0, value=0.7, step=0.05
)

interstiziale = st.sidebar.slider(
    "2. Liquido Interstiziale (Glucosio sistemico)",
    min_value=0.0, max_value=1.0, value=0.4, step=0.05
)

ottica = st.sidebar.slider(
    "3. Tecnologie Ottiche (Spettroscopia)",
    min_value=0.0, max_value=1.0, value=0.8, step=0.05
)

hrv = st.sidebar.slider(
    "4. Monitoraggio HRV (RMSSD)",
    min_value=0.0, max_value=1.0, value=0.75, step=0.05
)

microbiota = st.sidebar.slider(
    "5. Analisi Microbiota (Variet)",
    min_value=0.0, max_value=1.0, value=0.65, step=0.05
)

gki = st.sidebar.slider(
    "6. Rapporto Glucosio-Chetoni (GKI)",
    min_value=0.0, max_value=1.0, value=0.8, step=0.05
)

# --- Logica Matematica del Modello ---
def calcola_parametri(s_sud, s_int, s_ott, s_hrv, s_mic, s_gki):
    autofagia = 0.2 * s_sud + 0.15 * (1.0 - s_int) + 0.15 * s_ott + 0.15 * s_hrv + 0.15 * s_mic + 0.2 * s_gki
    autofagia = np.clip(autofagia, 0.1, 1.0)
    k_ottimale = 1.0 - 4.0 * (autofagia - 0.6)**2
    k_ottimale = np.clip(k_ottimale, 0.1, 1.0)
    return k_ottimale, autofagia

k_res, auto_res = calcola_parametri(sudore, interstiziale, ottica, hrv, microbiota, gki)

# Su schermi mobili le colonne si impilano automaticamente in modo ordinato
m1, m2, m3 = st.columns([1, 1, 1])
with m1:
    st.metric(label="Autofagia Stimata (Y)", value=f"{auto_res*100:.1f}%")
with m2:
    st.metric(label="Fattore K (Z)", value=f"{k_res:.2f}")
with m3:
    st.metric(label="Stato HUD", value="Attivo")

# --- Creazione del Grafico Superficie 3D ---
passi = 35 # Ridotto leggermente per migliorare la reattivit e fluidit mobile
indice_fisiologico = np.linspace(0.0, 1.0, passi)
X_grid, Y_grid = np.meshgrid(indice_fisiologico, np.linspace(0.1, 1.0, passi))
Z_K_grid = np.clip(1.0 - 4.0 * (Y_grid - 0.6)**2, 0.1, 1.0)

fig_5d = go.Figure()
fig_5d.add_trace(go.Surface(
    x=X_grid,
    y=Y_grid,
    z=Z_K_grid,
    colorscale='Plasma',
    colorbar=dict(
        title='Fattore K',
        orientation='h', # Orizzontale per ottimizzare lo spazio su schermi stretti
        y=-0.15
    ),
    name='Spazio dei Parametri'
))

indice_corrente_combinato = (sudore + (1.0 - interstiziale) + ottica + hrv + microbiota) / 5.0

fig_5d.add_trace(go.Scatter3d(
    x=[indice_corrente_combinato],
    y=[auto_res],
    z=[k_res],
    mode='markers',
    marker=dict(size=10, color='cyan', symbol='diamond', line=dict(color='white', width=2)),
    name='Stato Atleta'
))

fig_5d.update_layout(
    scene=dict(
        xaxis=dict(title='Parametri (X)'),
        yaxis=dict(title='Autofagia (Y)'),
        zaxis=dict(title='Fattore K (Z)', range=[0, 1.1])
    ),
    height=450, # Altezza contenuta adatta ai display mobile
    margin=dict(l=0, r=0, b=0, t=10)
)

st.plotly_chart(fig_5d, use_container_width=True)
