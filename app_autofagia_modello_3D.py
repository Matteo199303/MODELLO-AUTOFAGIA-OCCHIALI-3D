import streamlit as st
import numpy as np
import plotly.graph_objects as go

# Impostazioni di pagina avanzate per Streamlit Cloud
st.set_page_config(
    page_title="AUTOPHAGY VISION AI - Autofagia & K-Performance HUD 3D",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizzato per ottimizzare l'interfaccia utente su schermi cloud
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stMetric {
        background-color: #1f2937;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #374151;
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

st.title("▒ AUTOPHAGY VISION AI")

# Pannello informativo con la descrizione ufficiale fornita dall'utente
with st.expander("ℹ– Informazioni Scientifiche e Cliniche", expanded=True):
    st.markdown("""
    ### AUTOPHAGY VISION AI
    **Smart Biometric Glasses | Metabolic Intelligence**

    Occhiali biometrici intelligenti progettati per stimare e monitorare in tempo reale gli indicatori metabolici associati al flusso autofagico durante il movimento, attraverso sensori avanzati e algoritmi di intelligenza artificiale.

    ### Scopo Clinico e Funzionale
    * **Monitoraggio dell'Autofagia in Tempo Reale**: Utilizzando sensori non invasivi (sudore, spettroscopia ottica) e l'integrazione di dati continui (glucosio interstiziale, HRV), il sistema stima l'attivazione dei processi di pulizia e rinnovamento cellulare (autofagia).
    * **Calcolo del Fattore K di Performance**: Calcola dinamicamente l'indice di efficienza bioenergetica. Questo permette di prevenire sia lo stress cellulare disfunzionale dovuto a un'eccessiva deplezione energetica, sia la stagnazione metabolica derivante da una mancanza di stimoli biologici.
    * **Feedback Visivo Diretto (HUD)**: Attraverso un display a realtà aumentata integrato nella lente avvolgente, l'atleta riceve costantemente indicazioni immediate sul proprio stato metabolico senza distrazioni durante l'attività fisica, permettendo aggiustamenti istantanei del ritmo, dell'idratazione e dell'integrazione nutrizionale.
    """)

# Sidebar per la configurazione dei parametri dei sensori
st.sidebar.header("⚙️ Configurazione Biosensori")

sudore = st.sidebar.slider("1. Biosensori Sudore (Glucosio/Chetoni)", 0.0, 1.0, 0.7, 0.05)
interstiziale = st.sidebar.slider("2. Liquido Interstiziale (Glucosio sistemico)", 0.0, 1.0, 0.4, 0.05)
ottica = st.sidebar.slider("3. Tecnologie Ottiche (Spettroscopia)", 0.0, 1.0, 0.8, 0.05)
hrv = st.sidebar.slider("4. Monitoraggio HRV (RMSSD)", 0.0, 1.0, 0.75, 0.05)
microbiota = st.sidebar.slider("5. Analisi Microbiota (Varietà)", 0.0, 1.0, 0.65, 0.05)
gki = st.sidebar.slider("6. Rapporto Glucosio-Chetoni (GKI)", 0.0, 1.0, 0.8, 0.05)

# --- Logica Matematica del Modello ---
def calcola_parametri(s_sud, s_int, s_ott, s_hrv, s_mic, s_gki):
    autofagia = (0.2 * s_sud +
                 0.15 * (1.0 - s_int) +
                 0.15 * s_ott +
                 0.15 * s_hrv +
                 0.15 * s_mic +
                 0.2 * s_gki)
    autofagia = np.clip(autofagia, 0.1, 1.0)
    k_ottimale = 1.0 - 4.0 * (autofagia - 0.6)**2
    k_ottimale = np.clip(k_ottimale, 0.1, 1.0)
    return k_ottimale, autofagia

k_res, auto_res = calcola_parametri(sudore, interstiziale, ottica, hrv, microbiota, gki)

# Visualizzazione dei KPI in alto
m1, m2 = st.columns(2)
with m1:
    st.metric(label="Livello di Autofagia Stimato (Y)", value=f"{auto_res*100:.1f}%")
with m2:
    st.metric(label="Fattore K di Performance (Z)", value=f"{k_res:.2f}")

# --- Grafico 1: Mappa dello Spazio Fisiologico (Sopra) ---
st.subheader("📈 Mappa dello Spazio Fisiologico")
passi = 50
indice_fisiologico = np.linspace(0.0, 1.0, passi)
X_grid, Y_grid = np.meshgrid(indice_fisiologico, np.linspace(0.1, 1.0, passi))
Z_K_grid = np.clip(1.0 - 4.0 * (Y_grid - 0.6)**2, 0.1, 1.0)

fig_5d = go.Figure()
fig_5d.add_trace(go.Surface(
    x=X_grid,
    y=Y_grid,
    z=Z_K_grid,
    colorscale='Plasma',
    colorbar=dict(title='Fattore K', orientation='h', y=-0.15),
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
    title='Mappa del Modello AUTOPHAGY VISION AI',
    scene=dict(
        xaxis=dict(title='Parametri Combinati (X)'),
        yaxis=dict(title='Autofagia (Y)'),
        zaxis=dict(title='Fattore K (Z)', range=[0, 1.1])
    ),
    height=500,
    margin=dict(l=0, r=0, b=0, t=40)
)
st.plotly_chart(fig_5d, use_container_width=True)

# --- Grafico 2: Modello Occhiali Smart 3D (Sotto) ---
st.subheader("🕶️ Simulatore Occhiali Smart HUD")
t_theta = np.linspace(-np.pi/2, np.pi/2, 100)

x_lens_top = 2.2 * np.sin(t_theta)
y_lens_top = -0.8 * (1.0 - np.cos(t_theta))
z_lens_top = np.ones(100) * 1.0

x_lens_bot = 2.0 * np.sin(t_theta)
y_lens_bot = -0.8 * (1.0 - np.cos(t_theta))
z_lens_bot = 0.2 - 0.4 * np.exp(-15 * (t_theta)**2)

x_lens = np.concatenate([x_lens_top, x_lens_bot[::-1], [x_lens_top[0]]])
y_lens = np.concatenate([y_lens_top, y_lens_bot[::-1], [y_lens_top[0]]])
z_lens = np.concatenate([z_lens_top, z_lens_bot[::-1], [z_lens_top[0]]])

x_frame = 2.25 * np.sin(t_theta)
y_frame = -0.85 * (1.0 - np.cos(t_theta))
z_frame = np.ones(100) * 1.05

y_strap_dx = np.linspace(y_lens_top[0], -4.5, 50)
x_strap_dx = np.ones(50) * x_lens_top[0]
z_strap_dx = np.linspace(z_lens_top[0], 0.4, 50)

y_strap_sx = np.linspace(y_lens_top[-1], -4.5, 50)
x_strap_sx = np.ones(50) * x_lens_top[-1]
z_strap_sx = np.linspace(z_lens_top[-1], 0.4, 50)

t_hex = np.linspace(0, 2*np.pi, 7)
x_hex = x_lens_top[0] + 0.1 * np.cos(t_hex)
y_hex = np.ones(7) * -2.0
z_hex = 0.6 + 0.2 * np.sin(t_hex)

fig_occhiali = go.Figure()

fig_occhiali.add_trace(go.Scatter3d(x=x_lens, y=y_lens, z=z_lens, mode='lines', line=dict(color='deepskyblue', width=4)))
fig_occhiali.add_trace(go.Mesh3d(x=np.concatenate([x_lens_top, x_lens_bot]), y=np.concatenate([y_lens_top, y_lens_bot]), z=np.concatenate([z_lens_top, z_lens_bot]), opacity=0.3, color='cyan'))

fig_occhiali.add_trace(go.Scatter3d(x=x_frame, y=y_frame, z=z_frame, mode='lines', line=dict(color='black', width=8)))
fig_occhiali.add_trace(go.Scatter3d(x=x_strap_dx, y=y_strap_dx, z=z_strap_dx, mode='lines', line=dict(color='black', width=10)))
fig_occhiali.add_trace(go.Scatter3d(x=x_strap_sx, y=y_strap_sx, z=z_strap_sx, mode='lines', line=dict(color='black', width=10)))
fig_occhiali.add_trace(go.Scatter3d(x=x_hex, y=y_hex, z=z_hex, mode='lines', line=dict(color='white', width=4)))

fig_occhiali.add_trace(go.Scatter3d(
    x=[0.0, 0.0, 0.0],
    y=[-0.1, -0.1, -0.1],
    z=[0.75, 0.55, 0.35],
    mode='text',
    text=[f"AUTOFAGIA: {auto_res*100:.1f}%", f"K-FACTOR: {k_res:.2f}", "HUD: ACTIVE"],
    textposition="middle center",
    textfont=dict(family="monospace", size=14, color=["lime", "cyan", "orange"])
))

fig_occhiali.update_layout(
    title="Simulatore 3D - Occhiali Sportivi AUTOPHAGY VISION AI",
    scene=dict(
        xaxis=dict(range=[-4, 4], backgroundcolor="black", gridcolor="gray"),
        yaxis=dict(range=[-5, 2], backgroundcolor="black", gridcolor="gray"),
        zaxis=dict(range=[-1, 2], backgroundcolor="black", gridcolor="gray"),
        camera=dict(eye=dict(x=1.3, y=1.3, z=0.8))
    ),
    height=550,
    margin=dict(l=0, r=0, b=0, t=40),
    showlegend=False
)
st.plotly_chart(fig_occhiali, use_container_width=True)
