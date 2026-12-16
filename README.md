# Pacote de processamento de imagens

Projeto da DIO para aprender a empacotar código Python. A biblioteca usa Pillow para converter imagens em tons de cinza.

## Instalar o Wheel

```bash
python -m pip install dist/vinny_processamento_imagens-0.1.0-py3-none-any.whl
```

```python
from processamento_imagens import tons_de_cinza

tons_de_cinza("entrada.png", "saida.png")
```

## Gerar o Wheel

```bash
python -m pip wheel --no-deps --wheel-dir dist .
```
