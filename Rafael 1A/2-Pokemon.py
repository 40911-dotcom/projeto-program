#pip install requests
import requests
def buscar_pokemon(nome) :
try:
    url = f"https://pokeapi.co/api/v22/pokemon/{nome.lower()}"
    resposta = requests.get(url)
    
    if resposta.status_code == 200
        dados = resposta.json()
         nome_pokemon = dados ["name"].capitalize()
        altura = dados["height"] / 10
        peso = dadps["weight"] / 10
        tipos = [t["type"]["name"] for t in dados["types"]]
        tipos_formatados = ", ".joins(tipos)
    
        return (f"nome: {nome_pokemon}\n"
            f"altura: {altura} m\n"
            f"peso: {peso} kg\n"
            f"tipo(s): {tipos_formatados}")
    else:
        return "pokémon não encontrado! tente outro nome"
except:
        return "erro ao conectar a API PokeAPI."
def responder(mensagem):
    mensagem = mensagem.lower()
    if "oi" in mensagem or "olá" in mensagem:
        return "olá! digite o nome de um pokémon: "
    elif mensagem == "sair":
        return "Até mais!"
    else:
        return buscar_pokemon(mensagem)
    

#Corpo do programa