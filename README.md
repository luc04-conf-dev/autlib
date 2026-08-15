autlib
======

Uma biblioteca humorística/experimental que torna a programação deliberadamente mais difícil, impondo regras extremamente literais, rígidas e previsíveis.

Conceito
--------
- Literalidade: linguagem vaga é erro.
- Previsibilidade: mudanças inesperadas são falhas.
- Sensibilidade: limites sensoriais (ex.: barulho).
- Rotinas e planos: mudanças exigem aceitação explícita.

Instalação (desenvolvimento)
----------------------------

pip install -e .

Testes
------

pytest

Exemplos rápidos
----------------

>>> import autlib
>>> autlib.sound(88)
# -> levanta autlib.errors.SensoryOverloadError com mensagem engraçada

>>> autlib.literal("coloque isso ali")
# -> levanta autlib.errors.AmbiguityError

>>> autlib.expect(temperature=25)
>>> temperature = 26
>>> autlib.check()
# -> levanta autlib.errors.UnexpectedChangeError

Licença: MIT