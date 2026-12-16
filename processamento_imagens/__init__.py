from PIL import Image, ImageOps


def tons_de_cinza(origem, destino):
    """Converte uma imagem para tons de cinza e grava o resultado."""
    with Image.open(origem) as imagem:
        ImageOps.exif_transpose(imagem).convert("L").save(destino)
