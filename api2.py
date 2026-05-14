import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
from io import BytesIO
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# CONFIGURAÇÕES
API_KEY = "d5ef6a09"
BASE_URL = "https://www.omdbapi.com/"

# CONFIGURAÇÃO DA JANELA
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Busca de Filmes")
app.geometry("900x650")

# FUNÇÃO DE BUSCA
def buscar_filme():
    titulo = entrada_filme.get()

    if not titulo:
        messagebox.showwarning("Aviso", "Digite o nome de um filme ou série.")
        return

    try:
        params = {
            "apikey": API_KEY,
            "t": titulo,
            "plot": "full",
            "lang": "pt-BR"
        }

        response = requests.get(BASE_URL, params=params, timeout=10, verify=False)
        dados = response.json()

        if dados.get("Response") == "False":
            messagebox.showerror("Erro", "Filme ou série não encontrado.")
            return

        # IMAGEM (POSTER)
        poster_url = dados.get("Poster")

        if poster_url and poster_url != "N/A":
            try:
                imagem_response = requests.get(
                    poster_url,
                    timeout=10,
                    verify=False
                )

                imagem = Image.open(BytesIO(imagem_response.content))
                imagem = imagem.resize((250, 350))

                poster = ImageTk.PhotoImage(imagem)

                label_imagem.configure(image=poster, text="")
                label_imagem.image = poster

            except Exception:
                label_imagem.configure(text="Erro ao carregar imagem", image=None)

        else:
            label_imagem.configure(text="Sem imagem disponível", image=None)

        # INFORMAÇÕES
        titulo_filme.configure(
            text=f"{dados.get('Title')} ({dados.get('Year')})"
        )

        nota.configure(
            text=f"⭐ Nota IMDb: {dados.get('imdbRating')}"
        )

        tipo.configure(
            text=f"🎬 Tipo: {dados.get('Type').capitalize()}"
        )

        sinopse.configure(
            text=f"📖 Sinopse:\n\n{dados.get('Plot')}"
        )

    except requests.exceptions.RequestException as e:
        messagebox.showerror("Erro de rede", f"Erro na requisição:\n{e}")

# TÍTULO
titulo_app = ctk.CTkLabel(
    app,
    text="🎥 Busca de Filmes e Séries",
    font=("Arial", 28, "bold")
)
titulo_app.pack(pady=20)

# FRAME DE PESQUISA
frame_busca = ctk.CTkFrame(app)
frame_busca.pack(pady=10)

entrada_filme = ctk.CTkEntry(
    frame_busca,
    width=400,
    placeholder_text="Digite o nome do filme ou série"
)
entrada_filme.grid(row=0, column=0, padx=10, pady=10)

botao_buscar = ctk.CTkButton(
    frame_busca,
    text="Buscar",
    command=buscar_filme
)
botao_buscar.grid(row=0, column=1, padx=10)

# FRAME PRINCIPAL
frame_principal = ctk.CTkFrame(app)
frame_principal.pack(fill="both", expand=True, padx=20, pady=20)

# IMAGEM
label_imagem = ctk.CTkLabel(frame_principal, text="")
label_imagem.grid(row=0, column=0, padx=20, pady=20)

# INFORMAÇÕES
frame_info = ctk.CTkFrame(frame_principal)
frame_info.grid(row=0, column=1, sticky="n", padx=20)

titulo_filme = ctk.CTkLabel(
    frame_info,
    text="",
    font=("Arial", 24, "bold"),
    wraplength=450,
    justify="left"
)
titulo_filme.pack(anchor="w", pady=10)

nota = ctk.CTkLabel(frame_info, text="", font=("Arial", 18))
nota.pack(anchor="w", pady=5)

tipo = ctk.CTkLabel(frame_info, text="", font=("Arial", 18))
tipo.pack(anchor="w", pady=5)

sinopse = ctk.CTkLabel(
    frame_info,
    text="",
    font=("Arial", 16),
    wraplength=450,
    justify="left"
)
sinopse.pack(anchor="w", pady=20)

app.mainloop()