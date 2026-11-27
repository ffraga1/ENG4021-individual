import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


chave = os.getenv("GROQ_API_KEY")
modelo = "openai/gpt-oss-20b"
endereco = "https://api.groq.com/openai/v1/chat/completions"

recomendacao = (
    "Recomenda-se rastreamento mamográfico anual devido ao histórico "
    "familiar de câncer de mama em parente de primeiro grau."
)

pedido = f"""
Reescreva a recomendação abaixo usando uma linguagem simples e acessível
para uma pessoa idosa.

Regras:
1. Preserve completamente o sentido da recomendação.
2. Mantenha a informação de que o exame deve ser anual.
3. Não crie diagnósticos, tratamentos ou informações médicas novas.
4. Use no máximo três frases curtas.
5. Retorne somente o texto simplificado.

Recomendação:
{recomendacao}
""".strip()


def testar_api():
    if not chave:
        print("A variável GROQ_API_KEY não foi configurada.")
        return

    corpo = {
        "model": modelo,
        "messages": [
            {
                "role": "user",
                "content": pedido
            }
        ],
        "temperature": 0.2
    }

    requisicao = Request(
        endereco,
        data=json.dumps(corpo).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {chave}",
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:
        with urlopen(requisicao, timeout=30) as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))
            texto = dados["choices"][0]["message"]["content"]

            print(f"Código da resposta: {resposta.status}")
            print("\nRecomendação original:")
            print(recomendacao)
            print("\nVersão simplificada:")
            print(texto.strip())

    except HTTPError as erro:
        detalhe = erro.read().decode("utf-8")
        print(f"Erro HTTP {erro.code}: {detalhe}")
    except URLError as erro:
        print(f"Não foi possível acessar a API: {erro.reason}")
    except (KeyError, IndexError, json.JSONDecodeError):
        print("A API respondeu, mas o formato retornado não era o esperado.")


if __name__ == "__main__":
    testar_api()
