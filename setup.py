from setuptools import find_packages, setup

setup(
    name="vinny-processamento-imagens",
    version="0.1.0",
    description="Conversão de imagens para tons de cinza com Pillow",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=["Pillow>=10"],
)
