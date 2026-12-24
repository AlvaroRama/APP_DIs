from io import BytesIO
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def split_pdf(source: Path, output_dir: Path) -> None:

    if not source.exists():
        raise FileNotFoundError(f"El archivo de entrada no existe: {source}")
    
    if not source.is_file():
        raise IsADirectoryError(f"La ruta de entrada no es un archivo: {source}")

    reader = PdfReader(str(source))

    if reader.is_encrypted:
        raise ValueError(f"El PDF está protegido con contraseña: {source}")

    page_count = len(reader.pages)
    if page_count == 0:
        raise ValueError(f"El PDF no contiene páginas: {source}")

    destinations = [
        output_dir / f"{source.stem}_pagina_{page_number:03d}.pdf"
        for page_number in range(1, page_count + 1)
    ]

    existing = [destination.name for destination in destinations if destination.exists()]
    if existing:
        raise FileExistsError(
            f"Ya existen archivos de destino en {output_dir}: {', '.join(existing)}"
        )

    directory_created = not output_dir.exists()
    output_dir.mkdir(parents=True, exist_ok=True)

    created: list[Path] = []
    try:
        for page, destination in zip(reader.pages, destinations):
            writer = PdfWriter()
            writer.add_page(page)

            buffer = BytesIO()
            writer.write(buffer)

            with destination.open("xb") as output_file:
                created.append(destination)
                output_file.write(buffer.getvalue())
    except BaseException:
        for path in created:
            try:
                path.unlink(missing_ok=True)
            except OSError:
                pass
        if directory_created:
            try:
                output_dir.rmdir()
            except OSError:
                pass
        raise
