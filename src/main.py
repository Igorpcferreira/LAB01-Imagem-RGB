"""
LAB01 - Imagem RGB
Leitura, exibição e separação de canais RGB com OpenCV (cv2).

Observação importante:
- O OpenCV lê imagens em BGR por padrão (Blue, Green, Red).
- Neste laboratório, exibimos a imagem original e separamos os canais,
  exibindo cada canal como imagem em escala de cinza (intensidade).
"""

from __future__ import annotations

import argparse
import os
import sys

import cv2


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="LAB01 - Imagem RGB: exibe imagem original e os canais R, G e B (intensidade em cinza)."
    )
    parser.add_argument(
        "--image",
        "-i",
        default=os.path.join("assets", "fruta01.jpg"),
        help="Caminho para a imagem JPEG (default: assets/fruta01.jpg)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    image_path = args.image
    img = cv2.imread(image_path, cv2.IMREAD_COLOR)  # BGR
    if img is None:
        print(f"[ERRO] Não foi possível ler a imagem: {image_path}", file=sys.stderr)
        print("Dica: verifique o caminho e se o arquivo existe/está acessível.", file=sys.stderr)
        return 1

    # 1) Exibir imagem original
    cv2.imshow("Imagem Original (BGR - OpenCV)", img)

    # 2) Separar canais (OpenCV retorna B, G, R)
    b_channel, g_channel, r_channel = cv2.split(img)

    # 3) Exibir cada canal como escala de cinza (intensidade)
    cv2.imshow("Canal Azul (B) - Intensidade", b_channel)
    cv2.imshow("Canal Verde (G) - Intensidade", g_channel)
    cv2.imshow("Canal Vermelho (R) - Intensidade", r_channel)

    # Aguarda qualquer tecla
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
