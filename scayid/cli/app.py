"""Typer-based CLI application."""

from __future__ import annotations

import platform
import sys
import time
from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress

from scayid import __version__
from scayid.cli.ui.banner import print_banner
from scayid.cli.ui.panels import print_about, print_help, print_identity_panel
from scayid.config.settings import settings
from scayid.services.identity_service import ExportConfig, IdentityService

app = typer.Typer(
    name="scayid",
    help="Next-generation identity generator with coherence engine and multi-format export.",
    no_args_is_help=False,
    add_completion=False,
)
console = Console()


def _parse_formats(format_value: str, include_vcf_qr: bool = True) -> list[str]:
    formats = [f.strip().lower() for f in format_value.split(",") if f.strip()]
    if include_vcf_qr:
        for extra in ("vcf", "qr"):
            if extra not in formats:
                formats.append(extra)
    return formats or ["txt", "html", "vcf", "qr"]


@app.callback(invoke_without_command=True)
def main_callback(ctx: typer.Context) -> None:
    if ctx.invoked_subcommand is None:
        print_help()


@app.command("generate")
def generate(
    generate_flag: bool = typer.Option(False, "-g", "--generate", help="Generate a new identity"),
    picture: bool = typer.Option(False, "-p", "--picture", help="Include profile picture"),
    profession: str | None = typer.Option(None, "-r", "--role", help="Profession or role"),
    nationality: str | None = typer.Option(
        None, "-n", "--nationality", help="Nationality or country code"
    ),
    gender: str | None = typer.Option(None, "--gender", help="Gender: male or female"),
    format: str = typer.Option("txt", "-f", "--format", help="Output format: txt,json,csv,html"),
    output: Path = typer.Option(Path("./output"), "-o", "--output", help="Output directory"),
    seed: int | None = typer.Option(None, "--seed", help="Deterministic seed"),
    source: str = typer.Option("faker", "--source", help="Data source: faker or web"),
    theme: str = typer.Option("hacker", "--theme", help="HTML theme: hacker, minimal, corporate"),
    offline: bool = typer.Option(False, "--offline", help="Offline mode (no avatar download)"),
    banner: bool = typer.Option(True, "--banner/--no-banner", help="Show banner"),
    hack: bool = typer.Option(False, "-x", "--hack", help="Fun hack mode animation"),
) -> None:
    """Generate a single synthetic identity."""
    if hack:
        _hack_mode()
        return

    if not generate_flag and not picture and profession is None:
        print_help()
        raise typer.Exit(code=0)

    if banner:
        print_banner()

    service = IdentityService(source=source)
    config = ExportConfig(
        formats=_parse_formats(format),
        output_dir=output,
        include_avatar=picture,
        theme=theme,
        offline=offline or settings.offline_mode,
    )

    with Progress() as progress:
        task = progress.add_task("[cyan]Generating identity...", total=40)
        for _ in range(40):
            time.sleep(0.01)
            progress.update(task, advance=1)

        result = service.generate_and_export(
            gender=gender,
            nationality=nationality,
            profession=profession,
            seed=seed,
            source=source,
            config=config,
        )

    print_identity_panel(result.identity)
    for file_path in result.files:
        console.print(f"[bold white on green]✔ Saved: {file_path}[/bold white on green]")
    console.print(f"[bold cyan]Output directory: {result.output_dir}[/bold cyan]")


@app.command("batch")
def batch(
    count: int = typer.Option(5, "--count", "-c", min=1, max=500, help="Number of identities"),
    profession: str | None = typer.Option(None, "-r", "--role"),
    nationality: str | None = typer.Option(None, "-n", "--nationality"),
    gender: str | None = typer.Option(None, "--gender"),
    format: str = typer.Option("json", "-f", "--format"),
    output: Path = typer.Option(Path("./output"), "-o", "--output"),
    seed: int | None = typer.Option(None, "--seed"),
    picture: bool = typer.Option(False, "-p", "--picture"),
    source: str = typer.Option("faker", "--source"),
) -> None:
    """Generate multiple identities in one run."""
    print_banner()
    service = IdentityService(source=source)
    config = ExportConfig(
        formats=_parse_formats(format, include_vcf_qr=False),
        output_dir=output,
        include_avatar=picture,
    )

    with Progress() as progress:
        task = progress.add_task(f"[magenta]Generating {count} identities...", total=count)
        results = service.batch_generate(
            count,
            gender=gender,
            nationality=nationality,
            profession=profession,
            base_seed=seed,
            config=config,
        )
        progress.update(task, completed=count)

    console.print(f"[bold green]✔ Generated {len(results)} identities in {output}[/bold green]")
    for result in results:
        console.print(f"  • {result.identity.name} -> {result.output_dir}")


@app.command("doctor")
def doctor() -> None:
    """Check environment, dependencies, and connectivity."""
    checks: list[tuple[str, bool, str]] = []

    py_ok = sys.version_info >= (3, 10)
    checks.append(("Python >= 3.10", py_ok, platform.python_version()))

    import importlib.metadata

    import faker  # noqa: F401

    faker_version = importlib.metadata.version("Faker")
    checks.append(("Faker installed", True, faker_version))

    import rich  # noqa: F401

    checks.append(("Rich installed", True, getattr(rich, "__version__", "ok")))

    write_ok = True
    write_detail = "ok"
    try:
        test_dir = Path("./output")
        test_dir.mkdir(parents=True, exist_ok=True)
        test_file = test_dir / ".doctor_test"
        test_file.write_text("ok", encoding="utf-8")
        test_file.unlink()
    except OSError as exc:
        write_ok = False
        write_detail = str(exc)
    detail = str(Path("./output").resolve()) if write_ok else write_detail
    checks.append(("Output directory writable", write_ok, detail))

    online = True
    try:
        import requests

        response = requests.get("https://api.dicebear.com/7.x/adventurer/png?seed=test", timeout=5)
        online = response.status_code == 200
    except Exception:
        online = False
    checks.append(("DiceBear API reachable", online, "optional for avatars"))

    table_rows = []
    all_ok = True
    for name, ok, detail in checks:
        status = "[green]PASS[/green]" if ok else "[red]FAIL[/red]"
        if not ok and name != "DiceBear API reachable":
            all_ok = False
        table_rows.append(f"{status}  {name}: {detail}")

    console.print(Panel("\n".join(table_rows), title="Scayid Doctor", border_style="cyan"))
    if all_ok:
        console.print("[bold green]Environment looks healthy.[/bold green]")
    else:
        console.print("[bold yellow]Some checks failed. Review the report above.[/bold yellow]")
        raise typer.Exit(code=1)


@app.command("version")
def version() -> None:
    """Show version information."""
    console.print(f"Scayid v{__version__}")


@app.command("about")
def about() -> None:
    """Show about information."""
    print_about()


@app.command("banner")
def banner_cmd() -> None:
    """Show the Scayid banner."""
    print_banner()


def _hack_mode() -> None:
    console.print(Panel("[bold red]HACK MODE INITIATED...[/bold red]", style="bold red"))
    with Progress() as progress:
        task = progress.add_task("[cyan]Bypassing firewalls...", total=100)
        for _ in range(100):
            time.sleep(0.01)
            progress.update(task, advance=1)
    console.print("[bold green]Access Granted! Welcome, Operator.[/bold green]")


def main() -> None:
    app()


if __name__ == "__main__":
    main()
