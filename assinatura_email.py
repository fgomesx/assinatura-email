import sys
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw, ImageFont, ImageTk
import os
import webbrowser

APP_GITHUB = "https://github.com/fgomesx/assinatura-email"

def resource_path(relative_path):
    """ Retorna o caminho correto para recursos, mesmo no .exe """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# ===== CONFIGURAÇÕES =====
CANVAS_WIDTH = 600  # Dimensão (largura)
CANVAS_HEIGHT = 180 # Dimensão (Altura)
TEXT_COLOR = (255, 255, 255)    # Cor da fonte
LINE_COLOR = (169, 169, 169)    # Cor linha divisória
FONT_PATH = resource_path("fonts/OpenSans-Regular.ttf")  # Fonte local
FONT_BOLD = resource_path("fonts/OpenSans-Bold.ttf")   # Fonte negrito local
ICON_EMAIL = resource_path("icons/email.png")  # Ícones da assinatura
ICON_PHONE = resource_path("icons/phone.png")
ICON_ADDRESS = resource_path("icons/address.png")

preview_image = None  # referência global para o preview

def montar_imagem():
    """Monta a imagem da assinatura e retorna um objeto PIL.Image"""
    nome = entry_nome.get()
    cargo = entry_cargo.get()
    email = entry_email.get()
    contato = entry_contato.get()
    endereco = entry_endereco.get()
    fundo = caminho_imagem.get()

    if not all([nome, cargo, email, contato, endereco, fundo]):
        return None

    base = Image.open(fundo).convert("RGBA").resize((CANVAS_WIDTH, CANVAS_HEIGHT))
    draw = ImageDraw.Draw(base)

    # LOGO OPCIONAL
    logo_path = caminho_logo.get()
    if logo_path and os.path.exists(logo_path):
        logo = Image.open(logo_path).convert("RGBA")

        # Redimensiona mantendo proporção
        max_w, max_h = 150, 150
        logo.thumbnail((max_w, max_h))

        # Posição do logo (exemplo: canto direito)
        logo_x = CANVAS_WIDTH - logo.width - 30
        logo_y = 15

        base.paste(logo, (logo_x, logo_y), logo)

    font_nome = ImageFont.truetype(FONT_BOLD, 20)
    font_cargo = ImageFont.truetype(FONT_PATH, 13)
    font_texto = ImageFont.truetype(FONT_PATH, 12)

    x_text = 20
    y = 30

    draw.text((x_text, y), nome, fill=TEXT_COLOR, font=font_nome)
    y += 26
    
    draw.text((x_text, y), cargo, fill=TEXT_COLOR, font=font_cargo)
    y += 18

    # Linha divisória
    line_start_x = x_text
    line_end_x = x_text + 280   # comprimento da linha
    line_y = y

    draw.line(
        (line_start_x, line_y, line_end_x, line_y),
        fill=LINE_COLOR,
        width=1
    )

    y += 12

    def linha_com_icone(icone_path, texto, y_pos):
        icon = Image.open(icone_path).convert("RGBA").resize((16, 16))
        base.paste(icon, (x_text, y_pos), icon)
        draw.text((x_text + 24, y_pos - 1), texto, fill=TEXT_COLOR, font=font_texto)

    linha_com_icone(ICON_EMAIL, email, y)
    y += 22
    linha_com_icone(ICON_PHONE, contato, y)
    y += 22
    linha_com_icone(ICON_ADDRESS, endereco, y)

    return base

def atualizar_preview(*args):
    global preview_image
    img = montar_imagem()
    if img:
        img_preview = img.resize((500, 150))
        preview_image = ImageTk.PhotoImage(img_preview)
        label_preview.config(image=preview_image, text="")

def gerar_assinatura():
    img = montar_imagem()
    if not img:
        messagebox.showerror("Erro!", "Preencha todos os campos e selecione a imagem de fundo")
        return

    caminho = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png")])
    if caminho:
        img.save(caminho)
        messagebox.showinfo("Concluído", "Assinatura gerada com sucesso!")

def selecionar_imagem():
    img = filedialog.askopenfilename(filetypes=[("Imagens", "*.png *.jpg *.jpeg")])
    if img:
        caminho_imagem.set(img)
        atualizar_preview()

def selecionar_logo():
    logo = filedialog.askopenfilename(
        filetypes=[("Imagens", "*.png *.jpg *.jpeg")]
    )
    if logo:
        caminho_logo.set(logo)
        atualizar_preview()

# Créditos
def abrir_creditos():
    janela = tk.Toplevel(root)
    janela.title("Sobre")
    janela.resizable(False, False)
    janela.geometry("320x240")
    janela.transient(root)
    janela.grab_set()

    # Ícone da janela
    try:
        janela.iconbitmap(resource_path("icons/app_icon.ico"))
    except:
        pass

    frame = tk.Frame(janela, padx=20, pady=20)
    frame.pack(expand=True, fill="both")

    tk.Label(
        frame,
        text="Gerador de Assinatura de E-mail",
        font=("Arial", 12, "bold")
    ).pack(pady=(0, 8))

    tk.Label(
        frame,
        text="Versão 1.0\n"
             "Licença: MIT License",
        justify="center"
    ).pack(pady=5)

    # Link GitHub
    def abrir_github(event):
        webbrowser.open(APP_GITHUB)

    link = tk.Label(
        frame,
        text="🔗 GitHub do projeto",
        fg="blue",
        cursor="hand2",
        font=("Arial", 10, "underline")
    )
    link.pack(pady=5)
    link.bind("<Button-1>", abrir_github)

    tk.Label(
        frame,
        text="© 2025 FGOMESX",
        font=("Arial", 8),
        fg="gray"
    ).pack(pady=(12, 0))

    tk.Button(
        frame,
        text="OK",
        width=12,
        command=janela.destroy
    ).pack(pady=12)

# ===== INTERFACE =====
root = tk.Tk()
root.title("Gerador de Assinatura de E-mail")
root.iconbitmap(resource_path("icons/app_icon.ico"))
root.geometry("560x560")
root.resizable(False, False)

main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# ===== FORMULÁRIO =====
form_frame = tk.Frame(main_frame)
form_frame.pack(fill="x")

labels = ["Nome completo", "Cargo", "E-mail", "Telefone", "Endereço"]
entries = []

for i, text in enumerate(labels):
    tk.Label(form_frame, text=text).grid(row=i, column=0, sticky="w", pady=6)
    entry = tk.Entry(form_frame, width=50)
    entry.grid(row=i, column=1, pady=6)
    entry.bind("<KeyRelease>", atualizar_preview)
    entries.append(entry)

entry_nome, entry_cargo, entry_email, entry_contato, entry_endereco = entries

# Fundo
tk.Label(form_frame, text="Imagem de fundo (600x180)").grid(row=5, column=0, sticky="w", pady=6)

# Logo
tk.Label(form_frame, text="Logo da empresa (opcional)").grid(row=6, column=0, sticky="w", pady=6)

caminho_imagem = tk.StringVar()
caminho_logo = tk.StringVar()

tk.Entry(form_frame, textvariable=caminho_imagem, width=40).grid(row=5, column=1, sticky="w")
tk.Button(form_frame, text="Selecionar", command=selecionar_imagem).grid(row=5, column=1, sticky="e")

tk.Entry(form_frame, textvariable=caminho_logo, width=40).grid(row=6, column=1, sticky="w")
tk.Button(
    form_frame,
    text="Selecionar",
    command=lambda: selecionar_logo()
).grid(row=6, column=1, sticky="e")

# ===== PREVIEW =====
preview_frame = tk.Frame(main_frame, padx=10, pady=6, relief="groove", borderwidth=2)
preview_frame.pack(fill="both", expand=True)

# ===== BOTÕES =====
buttons_frame = tk.Frame(main_frame)
buttons_frame.pack(fill="x", pady=15)

buttons_frame.columnconfigure(0, weight=1)
buttons_frame.columnconfigure(1, weight=1)

# Botão créditos (canto esquerdo)
tk.Button(
    buttons_frame,
    text="Sobre / Créditos",
    width=22,
    command=abrir_creditos
).grid(row=0, column=0, sticky="w")

# Botão salvar (canto direito)
tk.Button(
    buttons_frame,
    text="Salvar Assinatura",
    width=22,
    command=gerar_assinatura
).grid(row=0, column=1, sticky="e")

tk.Label(preview_frame, text="Pré-visualização", font=("Arial", 12, "bold")).pack(pady=3)
label_preview = tk.Label(preview_frame, text="Preencha os campos para visualizar", fg="gray")
label_preview.pack(expand=True)

root.mainloop()
