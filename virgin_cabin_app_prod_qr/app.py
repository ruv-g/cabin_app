import streamlit as st
import pandas as pd
import qrcode
from PIL import Image
import io, os

st.markdown("""
<style>
:root { --virgin-red:#D10028; --virgin-gold:#FFD100; }
.stApp { background-color: var(--virgin-red) !important; color: white !important; font-family: Arial, Helvetica, sans-serif !important; }
html, body, [class^="css"], [class*="css"], div, span, p, label, h1, h2, h3, h4 { color: white !important; }
.metric-card { background: white !important; color: black !important; border-radius: 12px; padding: 16px; box-shadow: 0 2px 12px rgba(0,0,0,.25); border: 1px solid rgba(255,255,255,.2); }
table { background: white !important; color: black !important; border-radius: 10px; overflow: hidden; }
.stSelectbox div { background: white !important; color: black !important; }
.stButton>button { background-color: var(--virgin-gold) !important; color: black !important; border-radius: 8px !important; font-weight: 600 !important; padding: 0.6rem 1.0rem !important; }
</style>
""", unsafe_allow_html=True)

st.title("Virgin Atlantic — Cabin Materials")

BASE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE, "cabin_materials.csv"))

# Global totals
g1,g2,g3,g4 = st.columns(4)
with g1: st.markdown('<div class="metric-card">', unsafe_allow_html=True); st.metric("Total weight (kg)", round(df["weight_kg"].sum(),1)); st.markdown('</div>', unsafe_allow_html=True)
with g2: st.markdown('<div class="metric-card">', unsafe_allow_html=True); st.metric("Avg recyclable (%)", round(df["avg_recyclable_pct"].mean(),1)); st.markdown('</div>', unsafe_allow_html=True)
with g3: st.markdown('<div class="metric-card">', unsafe_allow_html=True); st.metric("Est. CO₂ saved / year (t)", round(df["est_co2_saved_kg"].sum()/1000.0,2)); st.markdown('</div>', unsafe_allow_html=True)
with g4: st.markdown('<div class="metric-card">', unsafe_allow_html=True); st.metric("Total components", int(df["num_components"].sum())); st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")

part = st.selectbox("Select a material", df["material"])
row = df[df["material"] == part].iloc[0]

p1,p2,p3,p4 = st.columns(4)
with p1: st.markdown('<div class="metric-card">', unsafe_allow_html=True); st.metric("Weight (kg)", int(row["weight_kg"])); st.markdown('</div>', unsafe_allow_html=True)
with p2: st.markdown('<div class="metric-card">', unsafe_allow_html=True); st.metric("Avg recyclable (%)", int(row["avg_recyclable_pct"])); st.markdown('</div>', unsafe_allow_html=True)
with p3: st.markdown('<div class="metric-card">', unsafe_allow_html=True); st.metric("Est. CO₂ saved (t)", round(float(row["est_co2_saved_kg"])/1000.0,2)); st.markdown('</div>', unsafe_allow_html=True)
with p4: st.markdown('<div class="metric-card">', unsafe_allow_html=True); st.metric("# of components", int(row["num_components"])); st.markdown('</div>', unsafe_allow_html=True)

left, right = st.columns(2)
with left:
    st.subheader("Specification")
    spec_df = pd.DataFrame({"Property":["Cabin Material","Composition","Certifications"], "Value":[row["cabin_material"], row["composition"], row["certifications"]]})
    st.dataframe(spec_df, hide_index=True, use_container_width=True)
with right:
    st.subheader("Lifecycle & Maintenance")
    life_df = pd.DataFrame({"Property":["Repair/Refurb History","End-of-Life Guidance"], "Value":[row["repair_history"], row["end_of_life"]]})
    st.dataframe(life_df, hide_index=True, use_container_width=True)

st.subheader("Component Breakdown")
st.markdown("\n".join([f"- {c.strip()}" for c in str(row["component_list"]).split(";") if c.strip()]))

st.subheader("Digital Passport (QR)")
# Show the exact URL used (now pointing to the production marketplace)
qr_url = str(row["qr_url"])
qr = qrcode.QRCode(box_size=8, border=3); qr.add_data(qr_url); qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
buf = io.BytesIO(); img.save(buf, format="PNG"); buf.seek(0)
cA, cB = st.columns([1,2])
with cA: st.image(buf, width=160)
with cB: st.code(qr_url)
