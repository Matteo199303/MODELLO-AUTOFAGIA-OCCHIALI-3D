import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go

# Impostazioni di pagina avanzate per Streamlit Cloud
st.set_page_config(
    page_title="Autofagia & K-Performance HUD",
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

st.title("🧠 Autofagia & Fattore K: Real-Time HUD Model")
st.write("""
Questo prototipo simula il calcolo biologico del **Fattore K di prestazione ottimale** in relazione al livello di
**Autofagia cellulare**, basandosi su 6 biosensori e parametri avanzati di efficienza vagale, sistemica e metabolica:
1. **Sudore**: Glucosio e chetoni locali.
2. **Liquido Interstiziale**: Glucosio sistemico continuo.
3. **Tecnologie Ottiche**: Spettroscopia e ossigenazione.
4. **HRV (RMSSD)**: Efficienza del sistema nervoso autonomo e vagale.
5. **Microbiota**: Varietà batterica intestinale.
6. **Rapporto GKI**: Indice glucosio-chetoni per l'autofagia profonda.

Simula inoltre la proiezione dinamica di questi dati sull'HUD (Heads-Up Display) integrato direttamente nella maschera sportiva monolente interattiva.
""")

# Sidebar per la configurazione dei parametri dei sensori
st.sidebar.header("⚙️ Configurazione Parametri")

sudore = st.sidebar.slider(
    "1. Biosensori Sudore (Glucosio e Chetoni)",
    min_value=0.0, max_value=1.0, value=0.7, step=0.05,
    help="Valori alti indicano elevata presenza di chetoni e deplezione di glucosio localizzato (stimolo autofagico)."
)

interstiziale = st.sidebar.slider(
    "2. Lettura Liquido Interstiziale (Glucosio sistemico)",
    min_value=0.0, max_value=1.0, value=0.4, step=0.05,
    help="Livelli stabili o leggermente bassi ottimizzano la transizione metabolica energetica."
)

ottica = st.sidebar.slider(
    "3. Tecnologie Ottiche (Spettroscopia/Ossigenazione)",
    min_value=0.0, max_value=1.0, value=0.8, step=0.05,
    help="Misura il flusso sanguigno locale e l'efficienza della catena di trasporto degli elettroni."
)

hrv = st.sidebar.slider(
    "4. Monitoraggio HRV (RMSSD / Alta Frequenza)",
    min_value=0.0, max_value=1.0, value=0.75, step=0.05,
    help="Valuta l'efficienza del sistema nervoso autonomo. Un valore alto indica un ottimo recupero ed efficienza vagale."
)

microbiota = st.sidebar.slider(
    "5. Analisi del Microbiota (Varietà Batterica)",
    min_value=0.0, max_value=1.0, value=0.65, step=0.05,
    help="Valuta la varietà batterica che modula il segnale vagale ed energetico."
)

gki = st.sidebar.slider(
    "6. Rapporto Glucosio-Chetoni (GKI)",
    min_value=0.0, max_value=1.0, value=0.8, step=0.05,
    help="Un GKI ottimale (punteggio alto su questa scala) indica uno stato metabolico ideale per l'autofagia cellulare."
)

# --- Logica Matematica del Modello ---
def calcola_parametri(s_sud, s_int, s_ott, s_hrv, s_mic, s_gki):
    autofagia = 0.2 * s_sud + 0.15 * (1.0 - s_int) + 0.15 * s_ott + 0.15 * s_hrv + 0.15 * s_mic + 0.2 * s_gki
    autofagia = np.clip(autofagia, 0.1, 1.0)
    k_ottimale = 1.0 - 4.0 * (autofagia - 0.6)**2
    k_ottimale = np.clip(k_ottimale, 0.1, 1.0)
    return k_ottimale, autofagia

k_res, auto_res = calcola_parametri(sudore, interstiziale, ottica, hrv, microbiota, gki)

# Visualizzazione dei KPI in alto per un impatto visivo immediato
m1, m2, m3 = st.columns(3)
with m1:
    st.metric(label="Livello di Autofagia Stimato (Y)", value=f"{auto_res*100:.1f}%", delta=f"{auto_res - 0.6:+.2f} dall'ottimo (60%)")
with m2:
    st.metric(label="Fattore K di Performance (X)", value=f"{k_res:.2f}", delta="Target: 1.00")
with m3:
    st.metric(label="Stato Connessione HUD", value="Connesso (IRID®)", delta="Ottimale")

# Layout principale a due colonne
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Modello Prestazionale: K-Factor vs Autofagia")

    fig2d, ax2d = plt.subplots(figsize=(8, 5.5))
    fig2d.patch.set_facecolor('#0e1117')
    ax2d.set_facecolor('#1f2937')
    ax2d.spines['bottom'].set_color('#ffffff')
    ax2d.spines['top'].set_color('#374151')
    ax2d.spines['right'].set_color('#374151')
    ax2d.spines['left'].set_color('#ffffff')
    ax2d.tick_params(colors='#ffffff')
    ax2d.xaxis.label.set_color('#ffffff')
    ax2d.yaxis.label.set_color('#ffffff')
    ax2d.title.set_color('#ffffff')

    autofagia_range = np.linspace(0.1, 1.0, 100)
    k_teorico = np.clip(1.0 - 4.0 * (autofagia_range - 0.6)**2, 0.1, 1.0)

    ax2d.plot(k_teorico, autofagia_range, '--', color='#9ca3af', label='Curva Fisiologica di Riferimento')
    ax2d.scatter(k_res, auto_res, color='#ef4444', s=250, zorder=5, label='Stato Atleta Corrente')
    ax2d.annotate(f'K-Ottimale: {k_res:.2f}\nAutofagia: {auto_res:.2f}',
                 xy=(k_res, auto_res), xytext=(k_res - 0.25, auto_res + 0.05),
                 color='#ffffff',
                 arrowprops=dict(facecolor='#ffffff', shrink=0.05, width=1.0, headwidth=6))

    ax2d.set_xlabel("Fattore K Ottimale di Prestazione (X)")
    ax2d.set_ylabel("Livello di Autofagia (Y)")
    ax2d.set_xlim(0, 1.1)
    ax2d.set_ylim(0, 1.1)
    ax2d.grid(True, linestyle=':', alpha=0.3, color='#9ca3af')
    ax2d.legend(facecolor='#1f2937', edgecolor='#374151', labelcolor='#ffffff')
    st.pyplot(fig2d)

    st.markdown(f"""
    ### 💡 Analisi dello Stato Corrente:
    - **Livello Autofagia (Y):** L'autofagia ottimizza la rigenerazione cellulare. Un valore vicino a **60%** massimizza il fattore di performance biologica K.
    """)

with col2:
    st.subheader("🕶️ Simulazione HUD Maschera Sportiva Realistica")

    # --- Geometria Realistica della Maschera Monolente ---
    t_theta = np.linspace(-np.pi/2, np.pi/2, 100)

    # 1. Lente Panoramica Avvolgente
    x_lens_top = 2.2 * np.sin(t_theta)
    y_lens_top = -0.8 * (1.0 - np.cos(t_theta))
    z_lens_top = np.ones(100) * 1.0

    x_lens_bot = 2.0 * np.sin(t_theta)
    y_lens_bot = -0.8 * (1.0 - np.cos(t_theta))
    z_lens_bot = 0.2 - 0.4 * np.exp(-15 * (t_theta)**2)  # Intaglio nasale

    x_lens = np.concatenate([x_lens_top, x_lens_bot[::-1], [x_lens_top[0]]])
    y_lens = np.concatenate([y_lens_top, y_lens_bot[::-1], [y_lens_top[0]]])
    z_lens = np.concatenate([z_lens_top, z_lens_bot[::-1], [z_lens_top[0]]])

    # 2. Telaio Superiore
    x_frame = 2.25 * np.sin(t_theta)
    y_frame = -0.85 * (1.0 - np.cos(t_theta))
    z_frame = np.ones(100) * 1.05

    # 3. Fascia Elastica Laterale (Strap)
    y_strap_dx = np.linspace(y_lens_top[0], -4.5, 50)
    x_strap_dx = np.ones(50) * x_lens_top[0]
    z_strap_dx = np.linspace(z_lens_top[0], 0.4, 50)

    y_strap_sx = np.linspace(y_lens_top[-1], -4.5, 50)
    x_strap_sx = np.ones(50) * x_lens_top[-1]
    z_strap_sx = np.linspace(z_lens_top[-1], 0.4, 50)

    # Esagono sul lato della fascia
    t_hex = np.linspace(0, 2*np.pi, 7)
    x_hex = x_lens_top[0] + 0.1 * np.cos(t_hex)
    y_hex = np.ones(7) * -2.0
    z_hex = 0.6 + 0.2 * np.sin(t_hex)

    fig3d = go.Figure()

    # Disegno elementi 3D
    fig3d.add_trace(go.Scatter3d(x=x_lens, y=y_lens, z=z_lens, mode='lines', line=dict(color='deepskyblue', width=5), name='Lente'))
    fig3d.add_trace(go.Mesh3d(x=np.concatenate([x_lens_top, x_lens_bot]), y=np.concatenate([y_lens_top, y_lens_bot]), z=np.concatenate([z_lens_top, z_lens_bot]), opacity=0.3, color='cyan'))
    fig3d.add_trace(go.Scatter3d(x=x_frame, y=y_frame, z=z_frame, mode='lines', line=dict(color='black', width=9), name='Frame Superiore'))
    fig3d.add_trace(go.Scatter3d(x=x_strap_dx, y=y_strap_dx, z=z_strap_dx, mode='lines', line=dict(color='black', width=12), name='Fascia DX'))
    fig3d.add_trace(go.Scatter3d(x=x_strap_sx, y=y_strap_sx, z=z_strap_sx, mode='lines', line=dict(color='black', width=12), name='Fascia SX'))
    fig3d.add_trace(go.Scatter3d(x=x_hex, y=y_hex, z=z_hex, mode='lines', line=dict(color='white', width=4), name='Logo Hex'))

    # HUD virtuale proiettato al centro del campo visivo
    fig3d.add_trace(go.Scatter3d(
        x=[0.0, 0.0, 0.0],
        y=[-0.1, -0.1, -0.1],
        z=[0.75, 0.55, 0.35],
        mode='text',
        text=[f"AUTOFAGIA: {auto_res*100:.1f}%", f"PERFORMANCE K: {k_res:.2f}", "SENSORI: ATTIVI"],
        textposition="middle center",
        textfont=dict(family="monospace", size=14, color=["lime", "cyan", "orange"]),
        name='HUD Info'
    ))

    fig3d.update_layout(
        scene=dict(
            xaxis=dict(title='X', range=[-4, 4], backgroundcolor="black", gridcolor="gray"),
            yaxis=dict(title='Y', range=[-5, 2], backgroundcolor="black", gridcolor="gray"),
            zaxis=dict(title='Z', range=[-1, 2], backgroundcolor="black", gridcolor="gray"),
            camera=dict(eye=dict(x=1.3, y=1.3, z=0.8))
        ),
        margin=dict(l=0, r=0, b=0, t=0),
        showlegend=False,
        height=500
    )

    st.plotly_chart(fig3d, use_container_width=True)

    st.markdown("""
    ### 🕶️ Dettagli di Design & Tecnologici della Maschera Sportiva:

    * **Tecnologia IRID®® pluripremiata**: Ottieni la lente perfetta in meno di 1 secondo, elettronicamente, automaticamente e senza bisogno di batterie.
    * **La nostra Missione**: Avevamo un unico obiettivo: aiutare gli appassionati a raggiungere nuovi livelli di prestazione attraverso la scienza.

    ---

    - **Lente Unica Curva / Monolente Avvolgente (Shield Lens)**: Fornisce un campo visivo panoramico completo a specchio azzurro-cian, ideale per proteggere gli occhi e ospitare le grafiche digitali AR. Integra un intaglio inferiore ergonomico studiato per adagiarsi comodamente sul setto nasale.
    - **Telaio Superiore Nero (Upper Frame)**: Una montatura nera spessa che protegge e irrigidisce la parte superiore della maschera sportiva.
    - **Fascia Elastica Regolabile (Strap)**: Due larghe bande elastiche nere posizionate lateralmente che si chiudono intorno alla testa, garantendo massima aderenza e stabilità durante gli sforzi ad alta intensità motoria.
    - **Logo Esagonale Bianco**: Emblema decorativo geometrico a forma di esagono di colore bianco posto sul cinturino laterale per richiamare l'estetica tecnologica del brand.
    - **Interfaccia HUD Integrata**: Proietta le informazioni telemetriche (livello di Autofagia, fattore K di prestazione, stato della batteria e connessione dei biosensori) nel piano focale centrale per un monitoraggio sportivo real-time senza distrazioni.
    """)

st.markdown("---")
st.markdown("**\"Dalle piccole innovazioni create inizialmente nelle nostre case, alle tecnologie innovative sviluppate poi in laboratori all'avanguardia, ogni giorno restiamo fedeli alla nostra vocazione.\"**")
