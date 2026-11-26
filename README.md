# Automação de Coletas com Python

Projeto demonstrativo de automação para monitorar uma pasta e registrar movimentações de arquivos. Foi reconstruído como exemplo independente para portfólio; não contém arquivos, caminhos de rede, credenciais ou dados da antiga empresa.

## Funcionalidades
- Monitora uma pasta local ou compartilhada informada por argumento.
- Registra criação, alteração, exclusão e movimentação de arquivos.
- Permite definir a pasta monitorada sem editar o código.
- Exibe eventos no terminal com data e hora.

## Requisitos
- Python 3.10+
- Windows, Linux ou macOS

## Instalação
```bash
python -m venv .venv
```

Windows:
```cmd
.venv\Scripts\activate
pip install -r requirements.txt
```

Linux/macOS:
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

## Uso
Informe o caminho da pasta que deseja monitorar:

```bash
python monitor.py "C:\\MinhaPasta\\Coletas"
```

Linux:
```bash
python monitor.py "/home/usuario/coletas"
```

Para encerrar, pressione `Ctrl+C`.

## Estrutura
- `monitor.py`: observador de arquivos baseado em Watchdog.
- `requirements.txt`: dependências do projeto.

## Observação
Este repositório é uma implementação demonstrativa independente. Integrações corporativas, notificações, interface gráfica e inicialização como serviço podem ser adicionadas em versões futuras.
