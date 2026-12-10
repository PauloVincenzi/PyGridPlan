"""CLI:
python -m pygridplan export-dxf PLANO.json SAIDA.dxf
python -m pygridplan generate PEDIDO.json PASTA [--k 4] [--seed 0] [--batches 9]
python -m pygridplan furniture-minimums [--profile P]
"""

import argparse
import io
import sys
import time
from pathlib import Path

from pydantic import ValidationError

from pygridplan.export.dxf import export_dxf
from pygridplan.export.report import write_report
from pygridplan.generators.cpsat import (
    DEFAULT_BATCHES, FEWER_CODE, GRID, MAX_ASPECT, GenerationError, generate_alternatives,
)
from pygridplan.model.catalog import load_catalog
from pygridplan.model.furniture import load_furniture, profile_label, room_specs, set_spec
from pygridplan.model.plan import Plan, load_plan, save_plan
from pygridplan.model.request import load_request
from pygridplan.validation.checks import check_recommendations, validate_geometry
from pygridplan.validation.furniture import STAIR_MAX_SIDE_MM, furniture_minimums, staircase


def _input_error(exc: Exception) -> int:
    """Entrada inválida: mensagem em português, sem traceback."""
    if isinstance(exc, ValidationError):
        for err in exc.errors():
            where = ".".join(str(p) for p in err["loc"]) or "arquivo"
            print(f"ERRO: {where}: {err['msg']}", file=sys.stderr)
    else:
        print(f"ERRO: {exc}", file=sys.stderr)
    return 1


def _export(args: argparse.Namespace) -> int:
    try:
        plan = load_plan(args.plan)
    except (ValidationError, ValueError, OSError) as exc:
        return _input_error(exc)
    catalog = load_catalog()
    errors = validate_geometry(plan)
    for issue in errors:
        print(f"ERRO: {issue.message}", file=sys.stderr)
    if errors:
        return 1
    for issue in check_recommendations(plan, catalog):
        print(f"AVISO: {issue.message}", file=sys.stderr)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    item_names = {iid: item.name for iid, item in load_furniture().items.items()}
    export_dxf(plan, args.output, catalog, item_names=item_names)
    return 0


def _generate(args: argparse.Namespace) -> int:
    try:
        request = load_request(args.request)
        data = load_furniture()
        room_specs(request, data)  # ids de mobiliário inválidos são erro de entrada, antes de gerar
    except (ValidationError, ValueError, OSError) as exc:
        return _input_error(exc)
    catalog = load_catalog()
    start = time.perf_counter()
    try:
        alternatives = generate_alternatives(request, catalog, k=args.k, seed=args.seed, batches=args.batches)
    except GenerationError as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 1
    args.output.mkdir(parents=True, exist_ok=True)
    item_names = {iid: item.name for iid, item in data.items.items()}
    profile_name = data.profiles[request.furniture_profile].name
    for n, alt in enumerate(alternatives, 1):
        save_plan(alt.plan, args.output / f"alt-{n}.json")
        notes = {rid: f"mobiliário não cabe (perfil {profile_name})"
                 for w in alt.warnings if w.code == "furniture_no_fit" for rid in w.room_ids}
        export_dxf(alt.plan, args.output / f"alt-{n}.dxf", catalog, item_names=item_names, notes=notes)
        print(f"alt-{n}  nota {alt.score.total:.2f}".replace(".", ",") + f"  avisos {len(alt.warnings)}")
    for issue in alternatives[0].warnings:
        if issue.code == FEWER_CODE:
            print(f"AVISO: {issue.message}", file=sys.stderr)
    minimums = furniture_minimums(room_specs(request, data), Plan(site=request.site).wall_ext_mm, MAX_ASPECT)
    write_report(alternatives, catalog, args.output / "report.html", profile_label(request, data), minimums,
                 item_names)
    print(f"{len(alternatives)} alternativas em {time.perf_counter() - start:.1f} s → {args.output / 'report.html'}")
    return 0


def _furniture_minimums(args: argparse.Namespace) -> int:
    """Largura e área do retângulo mínimo de cada conjunto no perfil: medidas úteis na grade do gerador, dentro da
    proporção máxima (design 7.5)."""
    data = load_furniture()
    profile = args.profile or data.default_profile
    try:
        specs = {sid: set_spec(sid, profile, data) for sid in data.room_sets}
    except ValueError as exc:
        return _input_error(exc)
    wall_ext = Plan.model_fields["wall_ext_mm"].default

    def comma(value: float) -> str:
        return f"{value:.2f}".replace(".", ",")

    print(f"perfil {data.profiles[profile].name}: largura e área úteis mínimas")
    for sid, spec in specs.items():
        rect = staircase(spec, GRID, wall_ext, MAX_ASPECT).min_rect
        head = f"{data.room_sets[sid].type:<16}{sid:<17}"
        if rect is None:
            print(head + f"não cabe com lado até {comma(STAIR_MAX_SIDE_MM / 1000)} m")
            continue
        w, d = rect
        print(head + f"{comma(w / 1000)} m  {comma(w * d / 1e6)} m²")
    return 0


def _positive(cast):
    def parse(text: str):
        value = cast(text)
        if value <= 0:
            raise argparse.ArgumentTypeError("precisa ser maior que zero")
        return value
    return parse


def main(argv: list[str] | None = None) -> int:
    # consoles do Windows (cp1252) não têm todos os caracteres das mensagens: substitui em vez de quebrar
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(prog="pygridplan")
    sub = parser.add_subparsers(dest="command", required=True)
    export = sub.add_parser("export-dxf", help="exporta um plano JSON para DXF")
    export.add_argument("plan", type=Path)
    export.add_argument("output", type=Path)
    gen = sub.add_parser("generate", help="gera K plantas alternativas a partir de um pedido JSON")
    gen.add_argument("request", type=Path)
    gen.add_argument("output", type=Path)
    gen.add_argument("--k", type=_positive(int), default=4)
    gen.add_argument("--seed", type=int, default=0)
    gen.add_argument("--batches", type=_positive(int), default=DEFAULT_BATCHES,
                     help="lotes de busca do CP-SAT por resolução (mais lotes = busca mais longa; resultado "
                          "reprodutível). O 1º lote só carrega o modelo: o mínimo útil é 2")
    mins = sub.add_parser("furniture-minimums", help="largura e área mínimas de cada conjunto de mobiliário")
    mins.add_argument("--profile", help="perfil de mobiliário (padrão: o de data/furniture.yaml)")
    args = parser.parse_args(argv)
    commands = {"export-dxf": _export, "generate": _generate, "furniture-minimums": _furniture_minimums}
    return commands[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
