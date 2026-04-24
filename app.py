"""
Marçal Barber Shop — Website
Flask application server
"""

from flask import Flask, render_template, redirect
import urllib.parse

app = Flask(__name__)

# ─── Configurações da Barbearia ───────────────────────────────────────────────

CONFIG = {
    "nome": "Marçal Barber Shop",
    "slogan": "Aqui você sempre será bem-vindo e bem atendido",
    "endereco": "Av. Imigrantes, 5998 – Aponiã",
    "cidade": "Porto Velho – RO",
    "telefone": "(69) 99340-5254",
    "whatsapp_numero": "5569993405254",
    "instagram": "https://www.instagram.com/marcalbarbershop",
    "horario": {
        "dias": "Segunda a Sábado",
        "horas": "09:00 – 18:00",
    },
    "servicos": [
        {
            "nome": "Corte Masculino",
            "descricao": "Corte personalizado de acordo com seu estilo",
            "icone": "content_cut",
        },
        {
            "nome": "Barba",
            "descricao": "Modelagem e aparagem profissional",
            "icone": "face",
        },
        {
            "nome": "Corte + Barba",
            "descricao": "Combo completo com desconto especial",
            "icone": "star",
        },
        {
            "nome": "Degradê",
            "descricao": "Degradê perfeito com acabamento preciso",
            "icone": "auto_awesome",
        },
        {
            "nome": "Sobrancelha",
            "descricao": "Design e limpeza de sobrancelha",
            "icone": "visibility",
        },
        {
            "nome": "Hidratação",
            "descricao": "Tratamento capilar para cabelos saudáveis",
            "icone": "water_drop",
        },
    ],
    "galeria": [
        {"src": "images/gallery/cut1.jpg", "alt": "Degradê com barba modelada"},
        {"src": "images/gallery/cut2.jpg", "alt": "Degradê clássico lateral"},
        {"src": "images/gallery/corte5.jpg", "alt": "Barbeiro cortando com pente e máquina"},
        {"src": "images/gallery/cut3.jpg", "alt": "Corte texturizado vista traseira"},
        {"src": "images/gallery/cut4.jpg", "alt": "Corte pompadour com degradê"},
        {"src": "images/gallery/corte6.jpg", "alt": "Barbeiro fazendo acabamento profissional"},
        {"src": "images/gallery/barbeiro.jpg", "alt": "Barbeiro atendendo cliente na cadeira"},
        {"src": "images/gallery/ambiente.jpg", "alt": "Profissional no ambiente da barbearia"},
    ],
    "depoimentos": [
        {
            "nome": "Bruno Rafael",
            "texto": "Melhor barbearia de Porto Velho! Atendimento nota 10 e o corte sempre sai perfeito.",
            "estrelas": 5,
        },
        {
            "nome": "Tiago Araújo",
            "texto": "Ambiente muito agradável, profissionais capacitados. Recomendo demais!",
            "estrelas": 5,
        },
        {
            "nome": "Lucas Mendes",
            "texto": "Faço meu corte aqui há mais de um ano. Qualidade e preço justo, sempre saio satisfeito.",
            "estrelas": 5,
        },
    ],
}


# ─── Rotas ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Página principal."""
    return render_template("index.html", config=CONFIG)


@app.route("/agendar")
def agendar():
    """Redireciona para o WhatsApp com mensagem pré-preenchida."""
    mensagem = "Olá! Gostaria de agendar um horário na Marçal Barber Shop. 💈"
    url = (
        f"https://wa.me/{CONFIG['whatsapp_numero']}"
        f"?text={urllib.parse.quote(mensagem)}"
    )
    return redirect(url)


# ─── Inicialização ───────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
