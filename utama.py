import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Katalog Semen", layout="wide")

# Banner
if os.path.exists("banner_semen.jpg"):
    st.image("banner_semen.jpg")

st.title("🏗️ Katalog Produk Semen")
st.divider()

try:
    if os.path.exists("data_semen1.csv"):
        df = pd.read_csv("data_semen1.csv")

        # Bersihin data harga (biar ga error Rp150.000 dll)
        df['harga'] = (
            df['harga']
            .astype(str)
            .str.replace('Rp', '', regex=False)
            .str.replace('.', '', regex=False)
            .str.replace(',', '', regex=False)
            .str.strip()
            .astype(int)
        )

        # Drop data yang ga ada foto
        df = df.dropna(subset=['foto'])

        daftar_kategori = df['kategori'].unique()

        for kat in daftar_kategori:
            st.header(f"Jenis Semen {kat.capitalize()}")
            data_per_kat = df[df['kategori'] == kat]

            cols = st.columns(3)

            for index, row in data_per_kat.reset_index(drop=True).iterrows():
                nama_foto = str(row['foto']).strip()

                with cols[index % 3]:
                    if os.path.exists(nama_foto):
                        st.image(nama_foto)

                        st.subheader(row['nama'])
                        st.markdown(f"### 💰 Rp {row['harga']:,}")
                        st.markdown(f"**Status:** {row['status']}")
                        st.markdown(f"**Stok:** {row['stok']}")

                        no_hp = "62812354890"
                        pesan = f"Halo, saya ingin membeli {row['nama']}"
                        link_wa = f"https://wa.me/{no_hp}?text={pesan.replace(' ', '%20')}"

                        st.link_button("🛒 Pesan", link_wa)

                    else:
                        st.warning(f"Foto '{nama_foto}' tidak ditemukan")

            st.divider()

    else:
        st.error("File 'data_semen1.csv' tidak ditemukan!")

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")

# Footer
st.divider()
st.subheader("📍 Hubungi Kami")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **Alamat Toko:**  
    Jl. Industri Bangunan No. 45  
    Kota Konstruksi, Indonesia
    """)

with col2:
    no_hp = "62812354890"
    pesan = "Halo, saya ingin membeli semen."
    link_wa = f"https://wa.me/{no_hp}?text={pesan.replace(' ', '%20')}"
    
    st.link_button("📱 Pesan via WhatsApp", link_wa)

st.caption("© 2026 Toko Semen Digital")