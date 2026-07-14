import os
import sys
import time
from dotenv import load_dotenv
from google import genai

def main():
    # Garante suporte a UTF-8 no terminal Windows para acentuações corretas
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")

    load_dotenv()
    
    # Valida se a chave de API está presente
    if not os.environ.get("GEMINI_API_KEY"):
        print("Erro: A variável GEMINI_API_KEY não foi encontrada no arquivo .env ou no ambiente.")
        sys.exit(1)

    # Inicializa o cliente Gemini (busca automaticamente GEMINI_API_KEY no ambiente)
    client = genai.Client()

    # Define a pergunta (aceita como argumento ou solicita input do usuário)
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
    else:
        try:
            question = input("Digite sua pergunta para o Gemini: ")
        except (KeyboardInterrupt, EOFError):
            print("\nExecução cancelada pelo usuário.")
            sys.exit(0)
            
    if not question.strip():
        # Pergunta padrão caso o usuário não envie nada
        question = "Diga uma curiosidade interessante sobre o universo."
        print(f"Nenhuma pergunta digitada. Usando a pergunta padrão: '{question}'\n")

    print(f"Enviando pergunta para o Gemini: '{question}'...")
    
    max_retries = 5
    for attempt in range(max_retries):
        try:
            start_time = time.time()
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=question
            )
            duration = time.time() - start_time
            print(f"-> Resposta gerada em {duration:.2f} segundos.")
            break
        except Exception as e:
            is_503 = (hasattr(e, 'code') and e.code == 503) or "503" in str(e)
            if is_503 and attempt < max_retries - 1:
                wait_time = (attempt + 1) * 2
                print(f"-> Modelo sob alta demanda (503). Aguardando {wait_time}s para tentar novamente... (Tentativa {attempt + 1}/{max_retries})")
                time.sleep(wait_time)
            else:
                print(f"\nErro ao obter resposta da API: {e}")
                sys.exit(1)

    print("\n=== Resposta do Gemini ===")
    print(response.text)
    print("==========================")

if __name__ == "__main__":
    main()
