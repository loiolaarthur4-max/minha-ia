import google.generativeai as genai

# Substitua o texto abaixo pela sua chave que voce pegou no site
genai.configure(api_key="AIzaSyAAmvLafTLVTZYES5Rd926mPRlXD3Khc2U")

model = genai.GenerativeModel('gemini-2.5-flash')

print("\n--- IA DO ENGENHEIRO ATIVA ---")
print("(Digite sua pergunta ou 'sair' para parar)\n")

while True:
    comando = input("VOCÊ > ")
    
    if comando.lower() == 'sair':
        print("Desligando sistemas...")
        break
    
    try:
        # A IA enviando a pergunta para a internet
        resposta = model.generate_content(comando)
        print(f"\nIA > {resposta.text}\n")
    except Exception as e:
        print(f"\n[ERRO]: Verifique sua internet ou a Chave API. {e}\n")
