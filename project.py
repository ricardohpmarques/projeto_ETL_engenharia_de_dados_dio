import pandas as pd
import openai 

# --- CONFIGURAÇÃO ---
openai.api_key = "sua-chave-aqui"

usuario_teste = [
     {
        "id": 1,
        "nome": "Programador Trainee",
        "conta": {"agência": "0001", "número": "10001-1", "saldo": -500.0},
        "noticias": []
    },
    {
        "id": 2,
        "nome": "Programador Júnior",
        "conta": {"agência": "0001", "número": "20002-2", "saldo": 500.0},
        "noticias": []
    },
    {
        "id": 3,
        "nome": "Programador Pleno",
        "conta": {"agência": "0001", "número": "30003-3", "saldo": 1500.0},
        "noticias": []
    },
    {
        "id": 4,
        "nome": "Programador Pleno Plus+",
        "conta": {"agência": "0001", "número": "40004-4", "saldo": 15000.0},
        "noticias": []
    },
    {
        "id": 5,
        "nome": "Programador Sênior",
        "conta": {"agência": "0001", "número": "50005-5", "saldo": 150000.0},
        "noticias": []
    }
]

print(f"Extração concluída: {len(usuario_teste)} usuários carregados.")

# --- 2. TRANSFORMAÇÃO ---
def generate_ai_news(usuario):
    """Usa o GPT para gerar uma mensagem personalizada baseada no saldo."""
    
    prompt = (f"Você é um gerente de banco. Escreva uma dica de investimento ÚNICA para {usuario['nome']}. "
          f"Se o saldo for negativo ({usuario['conta']['saldo']}), dê um conselho sobre economia. "
          f"Se for alto ({usuario['conta']['saldo']}), sugira ações ou CDB.")
    
    try:
        
        response = openai.ChatCompletion.create(
            model="gpt-4", 
            messages=[{"role": "user", "content": prompt}] 
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        # Se você quiser ver o erro que deu, pode descomentar a linha abaixo:
        # print(f"Erro na IA: {e}") 
        return "Invista no seu futuro conosco e alcance seus objetivos!"

# Aplicando a transformação
for usuario in usuario_teste:
    print(f"Gerando mensagem para {usuario['nome']}...")
    noticias = generate_ai_news(usuario)
    usuario['noticias'].append({
        "icone": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "descrição": noticias
    })

# --- 3. CARREGAMENTO ---
print("\n--- Resultado do Carregamento Simulado ---")
for usuario in usuario_teste:
    print(f"ID: {usuario['id']} | Nome: {usuario['nome']}")
    print(f"Mensagem: {usuario['noticias'][0]['descrição']}")
    print("-" * 30)

# Salvar em CSV
df_final = pd.DataFrame(usuario_teste)
df_final.to_csv('resultado_pipeline.csv', index=False)
print("\nArquivo 'resultado_pipeline.csv' gerado com sucesso!")