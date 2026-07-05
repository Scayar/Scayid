"""Rich panels for CLI output."""

from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from scayid import __version__
from scayid.core.models.identity import Identity

console = Console()


def print_help() -> None:
    console.print(
        Panel(
            """
[bold cyan]Usage:[/bold cyan] scayid [COMMAND] [OPTIONS]

[bold cyan]Commands:[/bold cyan]
  generate   Generate a new identity
  batch      Generate multiple identities
  doctor     Check environment health
  version    Show version information

[bold cyan]Examples:[/bold cyan]
  scayid generate -g
  scayid generate -p --gender male -n US -r "Developer"
  scayid batch --count 5 -f json -o ./output
  scayid doctor
""",
            title="[bold green]Scayid CLI[/bold green]",
            style="bold magenta",
        )
    )


def print_about() -> None:
    console.print(
        Panel(
            f"""
Tool Name: Scayid
Version: {__version__}
Author: Scayar
Website: scayar.com
Telegram: @im_scayar
Email: Scayar.exe@gmail.com
""",
            title="[bold green]About Scayid[/bold green]",
            style="bold magenta",
        )
    )


def print_identity_panel(identity: Identity) -> None:
    table = Table(title="[🕵️‍♂️] SCAYID PROFILE", show_header=False, box=None, expand=True)
    data = identity.to_flat_dict()
    rows = [
        ("Name", data.get("name", "—")),
        ("Gender", data.get("gender", "—")),
        ("Birthday", data.get("birthday", "—")),
        ("Country", data.get("country", "—")),
        ("Phone", data.get("telephone", "—")),
        ("Email", data.get("email", "—")),
        ("Profession", data.get("occupation", "—")),
        ("Company", data.get("company_name", "—")),
        ("Salary", data.get("monthly_salary", "—")),
    ]
    for label, value in rows:
        table.add_row(f"[bold green]{label}:", str(value))

    console.print(
        Panel(
            table,
            title="[bold green]SCAYID PROFILE[/bold green]",
            border_style="bold magenta",
        )
    )

    if identity.score:
        stats = (
            f"[bold]Completeness:[/bold] {identity.score.completeness}%  "
            f"[bold]Coherence:[/bold] {identity.score.coherence}%  "
            f"[bold]Realism:[/bold] {identity.score.realism}%  "
            f"[bold]Threat:[/bold] {identity.score.threat_level}"
        )
        console.print(stats)
