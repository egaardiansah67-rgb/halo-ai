import gradio as gr
import random
import json

# Judul aplikasi
judul = "🤖 EGA AI"
deskripsi = "Masih dalam pengembangan ."

# Memuat data dari JSON
def load_chat_data(json_file='data.json'):
    try:
        with open(json_file, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"File {json_file} tidak ditemukan.")
        return {"responses": [{"patterns": [], "responses": ["Maaf, data tidak ditemukan."]}]}

# Memuat data percakapan
chat_data = load_chat_data()

# Hitung total jawaban - DIPERBAIKI
total_responses = sum(len(item["responses"]) for item in chat_data["responses"])
print(f"✅ Loaded {total_responses}+ responses from {len(chat_data['responses'])} categories")

# Fungsi untuk mencari respons - DIPERBAIKI
def find_response_by_pattern(message):
    message_lower = message.lower()
    
    for item in chat_data["responses"]:
        for pattern in item["patterns"]:
            if pattern.lower() in message_lower:
                return random.choice(item["responses"])
    
    # Jika tidak ditemukan, kembalikan respons default
    default_responses = [
        "Maaf, saya tidak mengerti pertanyaan Anda. Bisa tolong ulangi dengan cara yang berbeda?",
        "Saya belum belajar tentang itu. Ada pertanyaan lain?",
        "Wah, pertanyaan yang menarik! Tapi saya belum bisa menjawabnya.",
        "Bisa Anda coba tanyakan sesuatu yang lain?"
    ]
    return random.choice(default_responses)

# Fungsi chat
def chat(message, history):
    history = history or []
    response = find_response_by_pattern(message)
    history.append((message, response))
    return history, history

# Buat antarmuka
with gr.Blocks(title=judul, theme=gr.themes.Soft()) as demo:
    gr.Markdown(f"# {judul}")
    gr.Markdown(deskripsi)
    
    with gr.Tab("💬 Chat"):
        chatbot = gr.Chatbot(label="Percakapan", height=400)
        state = gr.State()
        txt = gr.Textbox(show_label=False, placeholder="Ketik pesan Anda...", container=False)
        txt.submit(chat, [txt, state], [chatbot, state]).then(lambda: "", None, txt)
    
    with gr.Tab("ℹ️ Info"):
        gr.Markdown(f"""
        ### 📋 Informasi Sistem
        - **Total Jawaban**: {total_responses}+ responses
        - **Kategori**: {len(chat_data['responses'])} categories
        - **Port**: 3000
        
        ### 💡 Cara Penggunaan:
        1. Ketik pesan Anda di kotak teks
        2. Tekan Enter atau klik kirim
        3. Chatbot akan merespons dengan jawaban yang sesuai
        
        ### 🎯 Contoh Pertanyaan:
        - Halo / Hai / Hello
        - Apa kabar?
        - Siapa nama kamu?
        - Terima kasih
        - Rekomendasi buku/film/makanan
        - Cerita lucu
        - Dan masih banyak lagi...
        """)

# Jalankan di port 3000
if __name__ == "__main__":
    try:
        print("🚀 Starting SmartChat AI Server...")
        print(f"📊 Loaded {total_responses}+ responses")
        print("🌐 Server will run at: http://localhost:3000")
        print("⏹️ Press Ctrl+C to stop the server")
        print("-" * 50)
        
        demo.launch(
            server_name="0.0.0.0",
            server_port=3000,
            share=False,
            show_error=True,
            debug=False
        )
    except OSError as e:
        if "10048" in str(e):
            print(f"❌ Port 3000 is busy! Try using a different port.")
            print("💡 You can change the port number in the code")
        else:
            print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")