# Teste da Groq API para simplificar recomendações de saúde

## Objetivo

Nesta atividade, testei a Groq API como uma possível camada de acessibilidade para o MedMap. A proposta foi enviar uma recomendação preventiva já pronta e verificar se a API conseguiria apresentá-la de forma mais simples, principalmente para pessoas idosas ou pouco acostumadas com termos médicos. A API não foi usada para criar diagnósticos ou decidir cuidados de saúde.

## Como o teste foi feito

Criei o arquivo `teste_groq.py` e usei uma recomendação fictícia sobre mamografia anual. O código envia o texto para o modelo `openai/gpt-oss-20b`, pede uma resposta curta e exige que o sentido e a frequência do cuidado sejam preservados. Nenhum nome, histórico real ou outro dado de paciente foi utilizado.

A chave de acesso fica fora do código, na variável de ambiente `GROQ_API_KEY`, evitando que uma credencial seja publicada no GitHub.

## Resultado obtido

A requisição foi concluída com código HTTP 200, confirmando que a comunicação com a API funcionou. O resultado do teste foi:

Texto original:

> Recomenda-se rastreamento mamográfico anual devido ao histórico familiar de câncer de mama em parente de primeiro grau.

Texto simplificado:

> Faça mamografia todo ano. Isso é importante porque alguém da sua família tem câncer de mama. Assim você pode descobrir cedo se algo acontecer.

A resposta manteve a mamografia anual e apresentou a orientação em frases mais diretas. O teste também mostrou que a saída precisa passar por uma revisão antes de ser exibida no aplicativo, porque o modelo pode acrescentar uma explicação geral mesmo quando recebe a orientação de apenas simplificar o conteúdo.

## Como executar

No terminal, defina a chave e rode o arquivo:

```bash
export GROQ_API_KEY="sua_chave"
python APIs/teste_groq.py
```

O mesmo teste também pode ser executado no Google Colab usando `getpass`, sem deixar a chave escrita no notebook.

## Conclusão

O teste confirmou que a Groq API pode ajudar a tornar as recomendações do MedMap mais fáceis de entender. Para uma integração futura, a resposta deverá ser limitada a textos preventivos já aprovados pelo sistema e revisada antes de chegar ao usuário. Assim, a API funcionaria como apoio de linguagem e acessibilidade, não como responsável por decisões médicas.
