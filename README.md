# RoboDC FastAPI

API moderna para controle do RoboDC com suporte a ROS1 e ROS2 (nav2).

## Características

- **FastAPI**: Framework moderno e de alta performance
- **Suporte ROS1 e ROS2**: Configurável via variável de ambiente
- **Imports Condicionais**: Carrega apenas as dependências da versão ROS configurada
- **Controle de Navegação**: Endpoints para navegação usando move_base (ROS1) ou nav2 (ROS2)
- **Controle de LED**: Controle de expressões faciais via Bluetooth
- **Documentação Automática**: Swagger UI e ReDoc integrados

## Estrutura do Projeto

```
fastapi_app/
├── main.py              # Aplicação principal FastAPI
├── config.py            # Configurações e constantes
├── requirements.txt     # Dependências
├── .env.example         # Exemplo de variáveis de ambiente
├── routers/            # Endpoints da API
│   ├── ros.py          # Endpoints de navegação
│   ├── led.py          # Endpoints de controle de LED
│   └── metadata.py     # Endpoints de metadados
├── services/           # Lógica de negócio
│   ├── ros_base.py     # Interface abstrata ROS
│   ├── ros1_service.py # Implementação ROS1
│   └── ros2_service.py # Implementação ROS2
└── schemas/            # Modelos Pydantic
    └── __init__.py     # Schemas de request/response
```

## Configuração

### Variáveis de Ambiente

Copie `.env.example` para `.env` e configure:

```bash
ROS_VERSION=ros1              # ou ros2
ROS_NODE_NAME=robodc_api_node
DEBUG=False
BLUETOOTH_ADDRESS=8C:AA:B5:93:69:EE
BLUETOOTH_PORT=1
```

### Instalação

**Dependências base:**
```bash
cd fastapi_app
pip install -r requirements.txt
```

**Para ROS1:**
```bash
pip install -r requirements-ros1.txt
```

**Para ROS2:**
```bash
pip install -r requirements-ros2.txt
```

> ⚠️ **Importante**: Você só precisa instalar as dependências da versão do ROS que for usar. A API só importará os módulos da versão configurada em `ROS_VERSION`.

## Executando

### ROS1
```bash
export ROS_VERSION=ros1
uvicorn main:app --host 0.0.0.0 --port 8000
```

### ROS2
```bash
export ROS_VERSION=ros2
uvicorn main:app --host 0.0.0.0 --port 8000
```

## Documentação da API

Após iniciar a aplicação, acesse:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints Principais

### ROS
- `GET /ros/goal` - Lista locais disponíveis
- `GET /ros/goTo/{location}` - Navega até um local
- `GET /ros/status` - Status atual da navegação
- `DELETE /ros/cancel` - Cancela navegação

### LED
- `POST /led/changeExpression` - Muda expressão (lista)
- `GET /led/changeExpression/{expressionNumber}` - Muda expressão (número)
- `GET /led/changeExpressionByBits/{expressionBits}` - Muda expressão (bits)
- `GET /led/getExpressionsList` - Lista expressões disponíveis

### Metadata
- `GET /metadata/version` - Versão da API

## Diferenças entre ROS1 e ROS2

A API detecta automaticamente qual versão do ROS usar baseado na variável `ROS_VERSION`:

- **ROS1**: Usa `actionlib` e `move_base`
- **ROS2**: Usa `rclpy` e `nav2` (NavigateToPose)

### Imports Condicionais

A API utiliza **imports condicionais** para evitar erros quando uma versão do ROS não está instalada:

1. Os módulos ROS são importados **apenas quando a classe correspondente é instanciada**
2. Apenas a classe da versão configurada (`ROS1Service` ou `ROS2Service`) é carregada
3. Se você configurar `ROS_VERSION=ros1` mas não tiver ROS1 instalado, receberá um erro claro e informativo

**Vantagens:**
- ✅ Você só precisa instalar a versão do ROS que vai usar
- ✅ Não há conflito entre dependências ROS1 e ROS2
- ✅ A API funciona mesmo que apenas uma versão esteja disponível
- ✅ A interface é idêntica em ambos os casos, garantindo compatibilidade

### Arquivos de Dependências

- `requirements.txt` - Dependências base do FastAPI (sempre necessário)
- `requirements-ros1.txt` - Dependências específicas do ROS1 (opcional)
- `requirements-ros2.txt` - Dependências específicas do ROS2 (opcional)
