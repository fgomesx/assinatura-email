import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw, ImageFont, ImageTk
import os

# ===== CONFIGURAÇÕES =====
CANVAS_WIDTH = 600  # Dimensão (largura)
CANVAS_HEIGHT = 180 # Dimensão (Altura)
TEXT_COLOR = (255, 255, 255)    # Cor da fonte
LINE_COLOR = (128, 128, 128)
FONT_PATH = "fonts/OpenSans-Regular.ttf"  # Fonte local
FONT_BOLD = "fonts/OpenSans-Bold.ttf"   # Fonte negrito local
ICON_EMAIL = "icons/email.png"  # Ícones da assinatura
ICON_PHONE = "icons/phone.png"
ICON_ADDRESS = "icons/address.png"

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
        messagebox.showinfo("Concluído!", "Assinatura gerada com sucesso!")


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

# ===== INTERFACE =====
root = tk.Tk()
root.title("Gerador de Assinatura de E-mail")
root.geometry("560x540")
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

# Logo (opcional)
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

# Botão gerar
tk.Button(main_frame, text="Salvar", width=30, command=gerar_assinatura).pack(pady=20)

# ===== PREVIEW =====
preview_frame = tk.Frame(main_frame, padx=10, pady=10, relief="groove", borderwidth=2)
preview_frame.pack(fill="both", expand=True)

tk.Label(preview_frame, text="Pré-visualização", font=("Arial", 12, "bold")).pack(pady=8)
label_preview = tk.Label(preview_frame, text="Preencha os campos para visualizar", fg="gray")
label_preview.pack(expand=True)

root.mainloop()
