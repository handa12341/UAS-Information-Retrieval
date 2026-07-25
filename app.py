import streamlit as st
import json
import os

# Konfigurasi halaman
st.set_page_config(page_title="Book Search App", layout="wide")

# Judul
st.title("📚 Book Search (Scraped via Scrapy)")
st.markdown("---")

# Path file data
DATA_PATH = "data/books.json"

# Load data
if os.path.exists(DATA_PATH):
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    st.success(f"✅ Berhasil memuat {len(data)} buku!")
else:
    st.warning("⚠️ Data belum tersedia. Jalankan crawler terlebih dahulu.")
    st.stop()

# Input pencarian
st.subheader("🔍 Cari Buku")
query = st.text_input("Cari judul buku atau rating:", placeholder="Contoh: Python, 4, 5")

# Filter data
filtered_data = []
if query:
    query_lower = query.lower()
    for book in data:
        title_match = query_lower in book.get("title", "").lower()
        rating_match = query_lower in str(book.get("rating", "")).lower()
        if title_match or rating_match:
            filtered_data.append(book)
else:
    filtered_data = data

# Tampilkan jumlah hasil
st.info(f"📊 Menampilkan {len(filtered_data)} hasil")

# Tampilkan data dalam bentuk card
if filtered_data:
    cols = st.columns(3)
    for idx, book in enumerate(filtered_data[:30]):  # Batasi 30 untuk tampilan
        with cols[idx % 3]:
            with st.container():
                st.markdown(f"""
                <div style="border:1px solid #ddd; padding:15px; border-radius:10px; margin-bottom:10px;">
                    <h4>📖 {book.get('title', 'No Title')}</h4>
                    <p><strong>Harga:</strong> £{book.get('price', 'N/A')}</p>
                    <p><strong>Rating:</strong> ⭐ {book.get('rating', 'N/A')}</p>
                    <p><strong>Ketersediaan:</strong> {book.get('availability', 'N/A')}</p>
                    <a href="{book.get('link', '#')}" target="_blank">🔗 Detail</a>
                </div>
                """, unsafe_allow_html=True)
else:
    st.warning("Tidak ada buku yang cocok dengan pencarian Anda.")

# Footer
st.markdown("---")
st.caption("Made with untuk UAS Information Retrieval")