import hashlib
from pathlib import Path

from app_dis.config.gestores.gestor_a import GESTOR_A
from app_dis.models.archivo_original import ArchivoOriginal


def _crear_archivo_original(ruta_pdf: Path) -> ArchivoOriginal:
    contenido = ruta_pdf.read_bytes()

    return ArchivoOriginal(
        gestor=GESTOR_A["nombre"],
        nombre_fichero=ruta_pdf.name,
        ruta=str(ruta_pdf),
        hash_sha256=hashlib.sha256(contenido).hexdigest(),
        tamano_bytes=len(contenido),
    )


def main() -> None:
    directorio_salida = GESTOR_A["directorio_salida"]

    for ruta_pdf in sorted(directorio_salida.glob("*.pdf")):
        archivo_original = _crear_archivo_original(ruta_pdf)
        print(f"\n{ruta_pdf.name}:")
        print(archivo_original.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
