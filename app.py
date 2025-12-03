from flask import Flask, render_template, request, redirect
import json
import random

app = Flask(__name__)

# Charger les citations depuis le fichier JSON
def load_quotes():
    try:
        with open("quotes.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

# Sauvegarder les citations dans le fichier JSON
def save_quotes(quotes):
    with open("quotes.json", "w", encoding="utf-8") as f:
        json.dump(quotes, f, indent=4, ensure_ascii=False)

@app.route("/")
def home():
    quotes = load_quotes()
    
    if not quotes:
        random_quote = "Aucune citation pour le moment. Ajoutez-en une !"
    else:
        random_quote = random.choice(quotes)
    
    return render_template("index.html", quote=random_quote)

@app.route("/add", methods=["POST"])
def add_quote():
    new_quote = request.form.get("quote")

    if new_quote and new_quote.strip():
        quotes = load_quotes()
        quotes.append(new_quote.strip())
        save_quotes(quotes)

    return redirect("/")

if __name__ == "_main_":
    app.run(debug=False, host="0.0.0.0", port=10000)