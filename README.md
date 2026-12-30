# Sistema de Registro de Ocorrências em Python

Projeto Final da disciplina INF032, Tópicos Avançados II, Programação em Python, do curso de Análise e Desenvolvimento de Sistemas do IFBA.

O sistema registra e acompanha ocorrências, com cadastro, listagem, consulta, alteração, cancelamento como exclusão lógica, busca com filtros e relatório por status. Os dados são salvos em arquivo JSON, com tratamento de exceções na leitura e na gravação.

Este projeto é a evolução em Python do [Sistema de Registro de Ocorrências em C](https://github.com/InaldoSantos/Sistema-Registro-Ocorrencias), desenvolvido na disciplina INF029. O problema e os requisitos nasceram lá, e a versão em Python reimplementa e amplia o sistema com persistência em JSON, datas automáticas, filtros de busca e relatório.

## Status

Em desenvolvimento, por etapas com aprovação:

- Etapa 0, requisitos e estrutura do registro: concluída
- Etapa 1, menu e validação de entrada: concluída
- Etapa 2, registrar ocorrência: concluída
- Etapa 3, listar e consultar: concluída
- Etapa 4, alterar dados e status: concluída
- Etapa 5, cancelar e filtrar: concluída
- Etapa 6, persistência em JSON: concluída
- Etapa 7, relatório e exportação: concluída
- Etapa 8, relatório técnico e vídeo: concluída

## Como executar

Requer Python 3 instalado. Na pasta do projeto:

```
py sistema_ocorrencias.py
```

Se o comando py não responder, use python no lugar.

## Conteúdo da disciplina aplicado

Listas e dicionários, estruturas condicionais e de repetição, funções, manipulação de arquivos e tratamento de exceções com try e except.
