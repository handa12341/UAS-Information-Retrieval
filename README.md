# UAS Information Retrieval - Web Crawler Search Application

**Nama:** Rayhanda Sanjaya  
**NIM:** 24146103  
**Mata Kuliah:** Information Retrieval (SIF502)  

## Deskripsi
Program ini menggunakan Scrapy untuk crawling data buku dari Books to Scrape dengan:
- 1000 buku
- 50 halaman
- 5 atribut (judul, harga, rating, ketersediaan, link)

## Parameter
- Framework: Scrapy
- UI: Streamlit
- Data: JSON
- Total Buku: 1000

## Hasil
- Total Data: 1000 buku
- Fitur Pencarian: Judul & Rating
- Tampilan: Card 3 kolom

## Cara Menjalankan
```bash
# Install library
pip install -r requirements.txt

# Jalankan crawler
cd scrapy_project
scrapy crawl books -o ../data/books.json
cd ..

# Jalankan aplikasi
streamlit run app.py
