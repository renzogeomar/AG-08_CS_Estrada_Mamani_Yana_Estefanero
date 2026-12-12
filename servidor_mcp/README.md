# Servidor MCP de RutaColca · AG-14

Servidor local de demostración con datos ficticios. No conecta a servicios externos ni a tarifas-colca.

## Preparación

Requiere Python 3.10+:

```sh
python -m pip install -r requirements.txt
```

## Verificaciones

Desde la raíz del repositorio:

```sh
python servidor_mcp/probar_contrato.py servidor_mcp/rutacolca_mcp.py
python servidor_mcp/explorar.py
python servidor_mcp/auditar.py servidor_mcp/terceros/tarifas_colca.json
```

`explorar.py` inicia el servidor por stdio a través de `espia.py` y registra los mensajes JSON-RPC en `trafico.jsonl`. El contrato comprueba el catálogo y los errores, sin LLM ni red. La auditoría solo lee el catálogo estático de terceros; no se debe conectar ese servidor a un host.

`rutacolca_mcp_v1.py` se conserva como línea base del laboratorio. El servidor final es `rutacolca_mcp.py`.
