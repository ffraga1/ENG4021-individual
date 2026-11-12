# Dicionário de Dados do MedMap

Este documento apresenta os dados que fazem parte do banco do MedMap. A estrutura foi organizada para conectar cada usuário ao seu perfil de saúde, ao histórico familiar e aos cuidados que precisam ser acompanhados.

O Django cria automaticamente um campo de identificação chamado `id` em cada tabela. Esse número é usado internamente para diferenciar os registros.

## Usuário

Guarda as informações utilizadas no cadastro e no acesso ao MedMap.

Nome

Campo de texto com até 100 caracteres. Armazena o nome informado pela pessoa no momento do cadastro.

E-mail

Campo próprio para endereço de e-mail. O valor precisa ser único, então duas contas não podem usar o mesmo e-mail.

Senha

Campo de texto com até 128 caracteres. É usado para armazenar a senha vinculada à conta do usuário.

## Perfil

Reúne os dados pessoais e de saúde básicos de cada usuário.

Usuário

Liga o perfil à conta correspondente. Essa ligação funciona como uma chave estrangeira. Se o usuário for excluído, seu perfil também será apagado automaticamente.

Nome

Campo de texto com até 100 caracteres. Guarda o nome que aparece no perfil.

Data de nascimento

Campo de data. Permite registrar o dia, o mês e o ano de nascimento.

Sexo

Campo de texto com até 20 caracteres. Armazena a informação cadastrada pelo usuário.

## Histórico familiar

Guarda informações de saúde dos familiares para ajudar na identificação de possíveis riscos e na preparação do relatório preventivo.

Perfil

Liga o histórico familiar ao perfil de saúde correspondente. Se o perfil for excluído, os registros de histórico ligados a ele também serão apagados.

Parente

Campo de texto com até 50 caracteres. Indica o grau de parentesco, como mãe, pai, avó ou irmão.

Doença

Campo de texto com até 150 caracteres. Registra a doença ou condição de saúde apresentada pelo familiar.

Idade do diagnóstico

Campo numérico que aceita apenas valores positivos. Guarda a idade em que o familiar recebeu o diagnóstico. O preenchimento é opcional, porque nem sempre o usuário conhece essa informação.

## Cuidado

Organiza consultas, exames, vacinas e outros cuidados que o usuário precisa acompanhar.

Perfil

Liga o cuidado ao perfil de saúde correspondente. Se o perfil for excluído, os cuidados relacionados a ele também serão apagados.

Tipo

Campo de texto com até 30 caracteres. Identifica a categoria do cuidado, como consulta, exame ou vacina.

Nome

Campo de texto com até 150 caracteres. Guarda o nome do cuidado que será acompanhado.

Data

Campo de data. Registra quando o cuidado aconteceu ou quando está previsto.

## Relação entre os dados

Um usuário pode ter um ou mais perfis ligados à sua conta. Cada perfil pode reunir vários registros de histórico familiar e vários cuidados. Dessa forma, as informações ficam separadas por pessoa e podem ser atualizadas sem misturar os dados de perfis diferentes.

As relações usam exclusão em cascata. Isso significa que, quando um usuário é apagado, seus perfis também são removidos. Da mesma forma, ao excluir um perfil, o histórico familiar e os cuidados ligados a ele são apagados junto. Essa regra evita que fiquem informações soltas no banco de dados.
