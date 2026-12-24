from pathlib import Path

import pytest
from pypdf import PdfReader, PdfWriter
from pypdf.errors import PdfReadError

import app_dis.pdf as pdf_module
from app_dis.pdf import split_pdf


def _crear_pdf(ruta: Path, numero_paginas: int) -> None:
    writer = PdfWriter()

    for index in range(numero_paginas):
        writer.add_blank_page(
            width=200 + index * 10,
            height=300 + index * 10,
        )

    with ruta.open("wb") as output_file:
        writer.write(output_file)


def _crear_pdf_cifrado(ruta: Path) -> None:
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=300)
    writer.encrypt("secreto")

    with ruta.open("wb") as output_file:
        writer.write(output_file)


def test_crea_un_pdf_por_cada_pagina(tmp_path):
    source = tmp_path / "lote_001.pdf"
    output_dir = tmp_path / "salida"

    _crear_pdf(source, numero_paginas=3)

    split_pdf(source, output_dir)

    generated = sorted(output_dir.iterdir())

    assert len(generated) == 3

    for index, path in enumerate(generated):
        assert path.name == f"lote_001_pagina_{index + 1:03}.pdf"

        reader = PdfReader(path)
        assert len(reader.pages) == 1

        # Comprueba que cada PDF conserva las dimensiones
        # de su página original.
        expected_width = 200 + index * 10
        expected_height = 300 + index * 10

        assert float(reader.pages[0].mediabox.width) == expected_width
        assert float(reader.pages[0].mediabox.height) == expected_height


def test_rechaza_archivo_de_entrada_inexistente(tmp_path):
    with pytest.raises(FileNotFoundError):
        split_pdf(tmp_path / "no_existe.pdf", tmp_path / "salida")


def test_rechaza_entrada_que_no_es_archivo(tmp_path):
    source_dir = tmp_path / "carpeta.pdf"
    source_dir.mkdir()

    with pytest.raises(IsADirectoryError):
        split_pdf(source_dir, tmp_path / "salida")


def test_rechaza_archivo_no_pdf(tmp_path):
    source = tmp_path / "invalido.pdf"
    source.write_text("esto no es un PDF")

    with pytest.raises(PdfReadError):
        split_pdf(source, tmp_path / "salida")


def test_rechaza_pdf_sin_paginas(tmp_path):
    source = tmp_path / "vacio.pdf"
    _crear_pdf(source, numero_paginas=0)

    with pytest.raises(ValueError, match="no contiene páginas"):
        split_pdf(source, tmp_path / "salida")


def test_rechaza_archivo_de_cero_bytes(tmp_path):
    source = tmp_path / "cero_bytes.pdf"
    source.write_bytes(b"")

    with pytest.raises(PdfReadError):
        split_pdf(source, tmp_path / "salida")


def test_rechaza_pdf_cifrado_sin_generar_archivos(tmp_path):
    source = tmp_path / "cifrado.pdf"
    output_dir = tmp_path / "salida"

    _crear_pdf_cifrado(source)

    with pytest.raises(ValueError, match="protegido con contraseña"):
        split_pdf(source, output_dir)

    assert not output_dir.exists()


def test_no_sobrescribe_archivos_existentes(tmp_path):
    source = tmp_path / "lote_001.pdf"
    output_dir = tmp_path / "salida"
    output_dir.mkdir()

    _crear_pdf(source, numero_paginas=3)

    existing = output_dir / "lote_001_pagina_002.pdf"
    existing.write_bytes(b"contenido original")

    with pytest.raises(FileExistsError):
        split_pdf(source, output_dir)

    assert existing.read_bytes() == b"contenido original"
    assert not (output_dir / "lote_001_pagina_001.pdf").exists()
    assert not (output_dir / "lote_001_pagina_003.pdf").exists()


def test_limpia_archivos_parciales_si_falla_la_escritura(
    tmp_path, monkeypatch
):
    source = tmp_path / "lote_001.pdf"
    output_dir = tmp_path / "salida"

    _crear_pdf(source, numero_paginas=3)

    original_write = pdf_module.PdfWriter.write
    calls = 0

    def write_con_fallo(writer, stream):
        nonlocal calls
        calls += 1

        if calls == 2:
            raise OSError("fallo simulado")

        return original_write(writer, stream)

    monkeypatch.setattr(
        pdf_module.PdfWriter,
        "write",
        write_con_fallo,
    )

    with pytest.raises(OSError, match="fallo simulado"):
        split_pdf(source, output_dir)

    assert not output_dir.exists()
