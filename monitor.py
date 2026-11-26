from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer


class ColetaEventHandler(FileSystemEventHandler):
    """Registra eventos de arquivos e diretórios."""

    @staticmethod
    def _log_event(tipo: str, event: FileSystemEvent) -> None:
        if event.is_directory:
            logging.info("%s | diretório | %s", tipo, event.src_path)
        else:
            logging.info("%s | arquivo | %s", tipo, event.src_path)

        if getattr(event, "dest_path", None):
            logging.info("DESTINO | %s", event.dest_path)

    def on_created(self, event: FileSystemEvent) -> None:
        self._log_event("CRIADO", event)

    def on_modified(self, event: FileSystemEvent) -> None:
        # Eventos de modificação podem ocorrer várias vezes durante uma cópia.
        self._log_event("ALTERADO", event)

    def on_deleted(self, event: FileSystemEvent) -> None:
        self._log_event("EXCLUÍDO", event)

    def on_moved(self, event: FileSystemEvent) -> None:
        self._log_event("MOVIDO", event)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Monitora movimentações em uma pasta usando Watchdog."
    )
    parser.add_argument(
        "pasta",
        type=Path,
        help="Caminho da pasta local ou compartilhada que será monitorada.",
    )
    parser.add_argument(
        "--log",
        type=Path,
        default=None,
        help="Arquivo opcional para salvar os registros.",
    )
    parser.add_argument(
        "--nao-recursivo",
        action="store_true",
        help="Monitora somente o primeiro nível da pasta.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    pasta = args.pasta.expanduser()

    if not pasta.exists() or not pasta.is_dir():
        print(f"Erro: a pasta não existe ou não é um diretório: {pasta}", file=sys.stderr)
        return 2

    handlers: list[logging.Handler] = [logging.StreamHandler()]
    if args.log:
        args.log.parent.mkdir(parents=True, exist_ok=True)
        handlers.append(logging.FileHandler(args.log, encoding="utf-8"))

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=handlers,
    )

    observer = Observer()
    observer.schedule(
        ColetaEventHandler(),
        str(pasta.resolve()),
        recursive=not args.nao_recursivo,
    )

    logging.info("Monitoramento iniciado: %s", pasta.resolve())
    logging.info("Pressione Ctrl+C para encerrar.")

    observer.start()
    try:
        while observer.is_alive():
            observer.join(timeout=1)
    except KeyboardInterrupt:
        logging.info("Encerrando monitoramento...")
        observer.stop()
    finally:
        observer.join()

    logging.info("Monitoramento finalizado.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
