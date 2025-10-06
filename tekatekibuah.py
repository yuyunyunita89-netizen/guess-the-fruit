import streamlit as st
import random

# Judul aplikasi
st.title("🍇 Game Tebak Buah - Level Susah 🍍")
st.write("Kamu kalah jika salah 3 kali. Selamat bermain!\n")

# Data pertanyaan dan jawaban
pertanyaan = {
    "Buah tropis ini disebut 'raja buah', berduri tajam, aromanya kuat.": "durian",
    "Buah ini sering disebut 'queen of fruits', kulitnya ungu tebal, isinya putih manis.": "manggis",
    "Buah ini sering diasosiasikan dengan cinta, warnanya merah dan berbentuk hati.": "stroberi",
    "Buah ini sering dipakai simbol kesehatan, katanya 'an apple a day keeps the doctor away'.": "apel",
    "Buah berwarna kuning, sering dimakan monyet, kaya kalium.": "pisang",
    "Buah oranye kecil, asam manis, sering dibuat permen rasa citrus.": "jeruk",
    "Buah hijau berduri kecil, rasanya manis asam, biasa dipakai di sate.": "nanas",
    "Buah ini tumbuh di pohon tinggi, luar cokelat keras, dalam putih berair.": "kelapa",
    "Buah hijau lonjong, sering diolah jadi jus segar, manis kalau matang.": "mangga",
    "Buah merah besar, berair banyak, bijinya hitam kecil.": "semangka",
    "Buah bulat hijau bintang jika dipotong, rasanya manis segar.": "belimbing",
    "Buah kecil ungu/hijau, bisa difermentasi jadi minuman anggur.": "anggur",
    "Buah oranye, daging tebal, biji hitam besar, bisa dimakan rujak.": "pepaya",
    "Buah berbulu cokelat luar, dalam hijau dengan biji hitam kecil.": "kiwi",
    "Buah merah kecil dari Cina, kulit tipis, isi putih bening, biji hitam.": "leci"
}

# Inisialisasi state (agar nilai tidak hilang setiap interaksi)
if "skor" not in st.session_state:
    st.session_state.skor = 0
if "salah" not in st.session_state:
    st.session_state.salah = 0
if "soal_tersisa" not in st.session_state:
    st.session_state.soal_tersisa = list(pertanyaan.items())
if "current_question" not in st.session_state:
    st.session_state.current_question = random.choice(st.session_state.soal_tersisa)

# Tampilkan soal
tanya, jawaban = st.session_state.current_question
st.subheader("Pertanyaan:")
st.info(tanya)

# Input jawaban pemain
jawaban_user = st.text_input("Jawabanmu (ketik nama buah):", "")

# Tombol cek jawaban
if st.button("Cek Jawaban"):
    if jawaban_user.lower().strip() == jawaban:
        st.success("✅ Benar!")
        st.session_state.skor += 1
    else:
        st.error(f"❌ Salah! Jawaban yang benar: **{jawaban.capitalize()}**")
        st.session_state.salah += 1

    # Hapus soal yang sudah dijawab
    st.session_state.soal_tersisa.remove((tanya, jawaban))

    # Cek kondisi akhir
    if st.session_state.salah >= 3:
        st.warning("😢 Kamu kalah, sudah salah 3 kali.")
        st.balloons()
        st.write(f"**Skor akhir:** {st.session_state.skor}")
        st.stop()
    elif not st.session_state.soal_tersisa:
        st.success("🎉 Selamat! Semua pertanyaan selesai.")
        st.write(f"**Skor akhir:** {st.session_state.skor}")
        st.balloons()
        st.stop()
    else:
        # Lanjut ke soal berikutnya
        st.session_state.current_question = random.choice(st.session_state.soal_tersisa)
        st.rerun()

# Tampilkan skor & status permainan
st.sidebar.header("Status Permainan")
st.sidebar.write(f"✅ Skor: {st.session_state.skor}")
st.sidebar.write(f"❌ Salah: {st.session_state.salah} / 3")
st.sidebar.write(f"🧩 Sisa pertanyaan: {len(st.session_state.soal_tersisa)}")

# Tombol reset
if st.sidebar.button("🔁 Mulai Ulang"):
    st.session_state.skor = 0
    st.session_state.salah = 0
    st.session_state.soal_tersisa = list(pertanyaan.items())
    st.session_state.current_question = random.choice(st.session_state.soal_tersisa)
    st.rerun()
