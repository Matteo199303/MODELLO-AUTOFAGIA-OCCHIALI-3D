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

ottica = st.sidebar.slider(
    "2. Tecnologie Ottiche (Spettroscopia)",
    min_value=0.0, max_value=1.0, value=0.8, step=0.05
)

hrv = st.sidebar.slider(
    "3. Monitoraggio HRV (RMSSD)",
    min_value=0.0, max_value=1.0, value=0.75, step=0.05
)

# --- Logica Matematica del Modello ---
def calcola_parametri(s_sud, s_ott, s_hrv):
    autofagia = 0.4 * s_sud + 0.3 * s_ott + 0.3 * s_hrv
    autofagia = np.clip(autofagia, 0.1, 1.0)
    k_ottimale = 1.0 - 4.0 * (autofagia - 0.6)**2
    k_ottimale = np.clip(k_ottimale, 0.1, 1.0)
    return k_ottimale, autofagia

k_res, auto_res = calcola_parametri(sudore, ottica, hrv)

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

indice_corrente_combinato = (sudore + ottica + hrv) / 3.0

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
    height=150, # Altezza ridotta per la mappa principale
    margin=dict(l=0, r=0, b=0, t=10)
)

st.plotly_chart(fig_5d, use_container_width=True)

# --- Modello 3D Tom Ford - Aviator Oversize in Acetato ---
st.subheader("Modello 3D - Tom Ford Aviator Oversize")
st.caption("Aviator oversize con montatura in acetato nero lucido")

t = np.linspace(0.0, 2.0 * np.pi, 100)

def aviator_lens(cx):
    x = cx + 1.25 * np.cos(t)
    z = 0.55 + 0.15 * np.cos(t) + 1.15 * np.sin(t)
    z = np.where(z < 0.05, 0.05 - 0.75 * (0.05 - z), z)
    y = np.ones_like(t) * 0.0
    return x, y, z


def lens_mesh(cx):
    cx_inner = cx
    r = np.linspace(0.0, 1.0, 18)
    angle = np.linspace(0.0, 2.0 * np.pi, 44)
    rr, aa = np.meshgrid(r, angle)
    x = cx_inner + 1.25 * rr * np.cos(aa)
    z = 0.55 + 0.15 * np.cos(aa) + 1.15 * rr * np.sin(aa)
    z = np.where(z < 0.05, 0.05 - 0.75 * (0.05 - z), z)
    y = np.ones_like(x) * -0.02
    return x, y, z


fig_glasses = go.Figure()

# Lenti gradiente fumé
for cx in (-1.48, 1.48):
    lx, ly, lz = lens_mesh(cx)
    fig_glasses.add_trace(go.Mesh3d(
        x=lx.flatten(),
        y=ly.flatten(),
        z=lz.flatten(),
        intensity=lz.flatten(),
        colorscale=[[0, "#24384a"], [0.55, "#64798a"], [1, "#9aab9c"]],
        opacity=0.58,
        flatshading=True,
        showscale=False,
        name="Lenti gradiente"
    ))

    bx, by, bz = aviator_lens(cx)
    fig_glasses.add_trace(go.Scatter3d(
        x=bx,
        y=by,
        z=bz,
        mode="lines",
        line=dict(color="#17120f", width=18),
        name="Montatura acetato"
    ))
    fig_glasses.add_trace(go.Scatter3d(
        x=bx,
        y=by - 0.12,
        z=bz,
        mode="lines",
        line=dict(color="#c19a6b", width=3),
        name="Dettaglio acetato"
    ))

# Ponte doppio in acetato nero
bridge_t = np.linspace(-0.45, 0.45, 40)
fig_glasses.add_trace(go.Scatter3d(
    x=bridge_t,
    y=np.ones_like(bridge_t) * 0.02,
    z=0.55 + 0.22 * np.sqrt(np.clip(1 - (bridge_t / 0.45) ** 2, 0, 1)),
    mode="lines",
    line=dict(color="#17120f", width=14),
    name="Ponte"
))

# Sopra-arco largo caratteristico degli aviator oversize
for cx in (-1.48, 1.48):
    arc = np.linspace(-1.25, 1.25, 60)
    x = cx + arc
    z = 1.75 - 0.18 * (arc / 1.25) ** 2
    y = np.zeros_like(arc)
    fig_glasses.add_trace(go.Scatter3d(
        x=x,
        y=y,
        z=z,
        mode="lines",
        line=dict(color="#17120f", width=8),
        name="Arco superiore"
    ))

# Cerniere e aste
for side in (-1, 1):
    hinge_x = side * 2.73
    fig_glasses.add_trace(go.Scatter3d(
        x=[hinge_x, side * 3.15],
        y=[0.0, 0.0],
        z=[0.55, 0.62],
        mode="lines",
        line=dict(color="#17120f", width=16),
        name="Cerniera"
    ))
    temple_t = np.linspace(0.0, 1.0, 30)
    fig_glasses.add_trace(go.Scatter3d(
        x=side * (3.15 + 1.15 * temple_t),
        y=0.25 * np.sin(np.pi * temple_t),
        z=0.62 - 1.75 * temple_t,
        mode="lines",
        line=dict(color="#17120f", width=14),
        name="Asta in acetato"
    ))

# Naselli
for cx in (-0.55, 0.55):
    fig_glasses.add_trace(go.Scatter3d(
        x=[cx - 0.16, cx + 0.16],
        y=[0.14, 0.14],
        z=[0.18, 0.18],
        mode="lines",
        line=dict(color="#b69a72", width=7),
        name="Nasello"
    ))

# Mini marchio visivo
fig_glasses.add_trace(go.Scatter3d(
    x=[-0.25, 0.25],
    y=[-0.15, -0.15],
    z=[1.92, 1.92],
    mode="text",
    text=["TOM", "FORD"],
    textfont=dict(color="#d5c4a1", size=13),
    textposition="middle center",
    showlegend=False
))

fig_glasses.update_layout(
    title="Tom Ford Aviator Oversize - Acetato",
    scene=dict(
        xaxis=dict(title="", range=[-4.8, 4.8], showbackground=False, showgrid=False, zeroline=False),
        yaxis=dict(title="", range=[-1.5, 1.5], showbackground=False, showgrid=False, zeroline=False),
        zaxis=dict(title="", range=[-1.3, 2.2], showbackground=False, showgrid=False, zeroline=False),
        camera=dict(eye=dict(x=1.35, y=-2.6, z=0.75)),
        aspectmode="manual",
        aspectratio=dict(x=2.0, y=0.8, z=1.0)
    ),
    height=560,
    margin=dict(l=0, r=0, b=0, t=45),
    paper_bgcolor="#0e1117",
    plot_bgcolor="#0e1117",
    font=dict(color="#fafafa"),
    showlegend=False
)

st.plotly_chart(fig_glasses, use_container_width=True)
