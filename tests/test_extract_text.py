import re
from pathlib import Path

import pytest
from pypdf.errors import PdfReadError

from app_dis.pdf import MultiPagePdfError, extract_text


def _escapar_texto_pdf(texto: str) -> str:
    return (
        texto.replace("\\", "\\\\")
        .replace("(", "\\(")
        .replace(")", "\\)")
    )


def _crear_pdf(ruta: Path, contenidos: list[bytes]) -> None:
    ids_paginas = []
    ids_contenidos = []
    siguiente_id = 4

    for _ in contenidos:
        ids_paginas.append(siguiente_id)
        ids_contenidos.append(siguiente_id + 1)
        siguiente_id += 2

    kids = " ".join(f"{page_id} 0 R" for page_id in ids_paginas)
    objetos: list[bytes] = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        f"<< /Type /Pages /Kids [{kids}] /Count {len(contenidos)} >>".encode(),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]

    for page_id, content_id, contenido in zip(
        ids_paginas, ids_contenidos, contenidos
    ):
        objetos.append(
            (
                f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
                f"/Resources << /Font << /F1 3 0 R >> >> "
                f"/Contents {content_id} 0 R >>"
            ).encode()
        )
        objetos.append(
            f"<< /Length {len(contenido)} >>\nstream\n".encode()
            + contenido
            + b"\nendstream"
        )

    salida = bytearray(b"%PDF-1.4\n")
    offsets = [0]

    for numero, objeto in enumerate(objetos, start=1):
        offsets.append(len(salida))
        salida.extend(f"{numero} 0 obj\n".encode())
        salida.extend(objeto)
        salida.extend(b"\nendobj\n")

    inicio_xref = len(salida)
    salida.extend(f"xref\n0 {len(objetos) + 1}\n".encode())
    salida.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        salida.extend(f"{offset:010d} 00000 n \n".encode())

    salida.extend(
        (
            f"trailer\n<< /Size {len(objetos) + 1} /Root 1 0 R >>\n"
            f"startxref\n{inicio_xref}\n%%EOF\n"
        ).encode()
    )
    ruta.write_bytes(bytes(salida))


def _crear_pdf_con_texto(ruta: Path, textos: list[str]) -> None:
    contenidos = [
        (
            f"BT /F1 12 Tf 72 720 Td "
            f"({_escapar_texto_pdf(texto)}) Tj ET"
        ).encode("latin-1")
        for texto in textos
    ]
    _crear_pdf(ruta, contenidos)


def test_extrae_el_texto_de_un_pdf_de_una_pagina(tmp_path):
    ruta = tmp_path / "albaran.pdf"
    _crear_pdf_con_texto(ruta, ["N: DCS30340000024020260021698"])

    texto = extract_text(ruta)

    assert "N: DCS30340000024020260021698" in texto


def test_extrae_el_texto_conservando_columnas_del_layout(tmp_path):
    ruta = tmp_path / "albaran.pdf"
    contenido = b"BT /F1 12 Tf 72 720 Td (NIMA:) Tj 180 0 Td (3400000240) Tj ET"
    _crear_pdf(ruta, [contenido])

    texto = extract_text(ruta)

    assert re.search(r"NIMA:\s{2,}3400000240", texto)


def test_rechaza_un_pdf_con_varias_paginas(tmp_path):
    ruta = tmp_path / "lote.pdf"
    _crear_pdf_con_texto(ruta, ["Albaran 1", "Albaran 2"])

    with pytest.raises(MultiPagePdfError, match="2 páginas"):
        extract_text(ruta)


def test_rechaza_un_pdf_sin_paginas(tmp_path):
    ruta = tmp_path / "vacio.pdf"
    _crear_pdf(ruta, [])

    with pytest.raises(ValueError, match="no contiene páginas"):
        extract_text(ruta)


def test_rechaza_archivo_de_entrada_inexistente(tmp_path):
    with pytest.raises(FileNotFoundError):
        extract_text(tmp_path / "no_existe.pdf")


def test_rechaza_entrada_que_no_es_archivo(tmp_path):
    ruta = tmp_path / "carpeta.pdf"
    ruta.mkdir()

    with pytest.raises(IsADirectoryError):
        extract_text(ruta)


def test_rechaza_archivo_no_pdf(tmp_path):
    ruta = tmp_path / "invalido.pdf"
    ruta.write_text("esto no es un PDF")

    with pytest.raises(PdfReadError):
        extract_text(ruta)


def test_rechaza_archivo_de_cero_bytes(tmp_path):
    ruta = tmp_path / "cero_bytes.pdf"
    ruta.write_bytes(b"")

    with pytest.raises(PdfReadError):
        extract_text(ruta)
