![Status: Utilitário em desenvolvimento](https://img.shields.io/badge/Status-Utilit%C3%A1rio%20em%20desenvolvimento-blue) | [![Licença MIT](https://img.shields.io/github/license/felipetjmg1-bit/EVA-IA)](LICENSE) | [![Patrocinar](https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-ea4aaa?logo=githubsponsors)](https://github.com/sponsors/felipetjmg1-bit)

<p align="center"><img src="PROJECT-OVERVIEW.svg" alt="Diagrama explicativo de EVA IA" width="100%"></p>


# EVA IA — Esqueleto de Publicação de Model Card

## Visão geral

O README apresenta EVA IA como projeto do Ecossistema Aurora voltado à soberania digital brasileira. Na árvore pública examinada, porém, o conteúdo executável visível limita-se a um utilitário Python para criar um repositório de modelo privado no Hugging Face e enviar um Model Card; os diretórios de agentes, API, núcleo e hardware contêm apenas arquivos placeholder. Não há implementação de modelo de IA visível.

## Objetivo e valor

**Problema/escopo:** Esqueleto Python da EVA IA com utilitário para publicar um Model Card em repositório privado no Hugging Face.

**Valor verificável hoje:** o repositório torna explícitos seus artefatos, interfaces e limitações para que mantenedores e contribuidores possam avaliar o que existe sem confundir demonstração, proposta e produção.

## Arquitetura e tecnologias

O fluxo executável atual é `upload_model_card.py`: valida variáveis de ambiente, cria ou confirma um repositório privado no Hugging Face Hub e publica um Model Card. Os diretórios agents/, api/, core/ e hardware_integration/ continuam como placeholders. O repositório agora possui CI para instalação, compilação e testes.

```mermaid
flowchart LR
  O[Operador] --> H[Utilitário hf_setup.py]
  H --> HF[Hugging Face Hub]
  H --> M[Envio de Model Card]
  N[Placeholders de agents/API/core/hardware]
```

- Python (linguagem detectada pelo GitHub; arquivos .py na árvore).
- Dependências de runtime efetivamente usadas: `huggingface_hub` e `python-dotenv`.
- `upload_model_card.py` usa `HfApi` para criar/validar repositório privado e publicar `README.md` como Model Card.
- TensorFlow, PyTorch, FastAPI e Web3 foram removidos do manifesto porque não são usados pelo fluxo executável atual; isso não representa uma implementação de modelo ou blockchain.

## Início rápido

Os comandos abaixo refletem instruções, manifestos ou pontos de entrada presentes no repositório. Dependências externas, segredos e serviços estão indicados quando aplicável; a presença de um comando não equivale a uma execução validada.

1. Crie e ative um ambiente virtual: `python -m venv .venv` e `source .venv/bin/activate` (no Windows, use `.venv\\Scripts\\activate`).
2. Instale as dependências: `python -m pip install -r requirements.txt`.
3. Copie `.env.example` para `.env` e configure `HUGGINGFACE_TOKEN` e `HF_REPO_ID`. O arquivo `.env` está no `.gitignore` e nunca deve ser versionado.
4. Execute os testes: `python -m pip install pytest` e `python -m pytest -q`.
5. Publique o Model Card: `python upload_model_card.py --repo-id namespace/nome-do-modelo`. O repositório criado pelo utilitário é privado; a execução exige credencial válida com permissão de escrita.


## Exemplo de uso

A interface executável é `upload_model_card.py`. O comando recebe `--repo-id` ou usa `HF_REPO_ID`; a credencial vem de `HUGGINGFACE_TOKEN`. O utilitário cria o repositório como privado, confirma essa condição antes do upload e envia somente o Model Card. Os testes usam uma API simulada e não fazem publicação real.

## Estado e limitações

**Estado de entrega:** utilitário de publicação de Model Card em desenvolvimento.

- As alegações do README sobre processamento local, operação offline, segurança cibernética e proteção de dados não são comprovadas pelo código visível.
- O Model Card anuncia capacidades multimodais, armazenamento em cristal 5D, sensores olfativos e blockchain DREX/TON, mas nenhum componente correspondente aparece implementado na árvore examinada.
- O repositório ainda não contém modelo de IA treinado, API de inferência ou integração blockchain funcional.
- A publicação real exige `HUGGINGFACE_TOKEN` como segredo local/CI e um ID de repositório válido. Nunca inclua tokens em código, issues, logs ou commits.
- Os testes automatizados validam o Model Card, as configurações e o fluxo de publicação com API simulada; não comprovam uma publicação remota.

## Contribuição

Leia [CONTRIBUTING.md](CONTRIBUTING.md) antes de abrir uma issue ou pull request. Para reportes de segurança, siga a orientação específica do repositório, se houver.

## Licença

Este repositório está licenciado sob **MIT**; consulte [LICENSE](LICENSE).

## Patrocínio e apoio

O desenvolvimento aberto exige tempo para manutenção, documentação, testes, revisão de contribuições e resposta a issues. Se este projeto for útil, considere apoiar a continuidade pelo [GitHub Sponsors](https://github.com/sponsors/felipetjmg1-bit). O apoio não representa promessa de funcionalidades, prazo de entrega ou suporte comercial.

[![Patrocinar felipetjmg1-bit](https://img.shields.io/badge/Patrocinar%20no-GitHub%20Sponsors-ea4aaa?logo=githubsponsors)](https://github.com/sponsors/felipetjmg1-bit)


**Empresa responsável:** Impulso Digital Soluções em IA.


## Fluxo passo a passo

Consulte o [guia textual com as etapas do projeto](docs/PROCESSO-PASSO-A-PASSO.md). O infográfico acima resume visualmente o mesmo fluxo.

## Engenharia e manutenção

Consulte o [baseline de engenharia](docs/ENGINEERING_BASELINE.md) para maturidade observada, arquitetura verificável, plano de validação, segurança e critérios de release.

## Governança e manutenção

- [Baseline de engenharia](docs/ENGINEERING_BASELINE.md)
- [Como contribuir](CONTRIBUTING.md)
- [Política de segurança](SECURITY.md)
- [Histórico de alterações](CHANGELOG.md)
- [Como citar este projeto](CITATION.cff)
- [Pipeline de CI](.github/workflows/ci.yml)

A maturidade e as capacidades descritas devem corresponder ao código e às evidências disponíveis. Consulte o baseline antes de reproduzir, integrar ou divulgar resultados.
