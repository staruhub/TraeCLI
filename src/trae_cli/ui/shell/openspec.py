"""OpenSpec integration for Trae CLI shell mode."""

from __future__ import annotations

import asyncio
import shutil
from typing import TYPE_CHECKING

from trae_cli.ui.shell.console import console
from trae_cli.ui.shell.metacmd import meta_command
from trae_cli.utils.logging import logger

if TYPE_CHECKING:
    from trae_cli.ui.shell import ShellApp


# Cache OpenSpec availability to avoid repeated checks
_openspec_available: bool | None = None


def _check_openspec_available() -> bool:
    """Check if openspec CLI is available in the system PATH."""
    global _openspec_available
    if _openspec_available is None:
        _openspec_available = shutil.which("openspec") is not None
    return _openspec_available


def _show_install_message() -> None:
    """Display installation instructions when OpenSpec is not found."""
    console.print("[red]OpenSpec is not installed.[/red]")
    console.print()
    console.print("To install OpenSpec, run:")
    console.print("  [cyan]npm install -g openspec[/cyan]")
    console.print()
    console.print("Or visit: [underline]https://github.com/openspec-dev/openspec[/underline]")


@meta_command
async def openspec(app: ShellApp, args: list[str]) -> None:
    """Execute OpenSpec commands from within Trae CLI.

    Examples:
      /openspec list              # List changes and specs
      /openspec show <item>       # Show change or spec details
      /openspec validate --strict # Validate with strict mode
      /openspec                   # Show OpenSpec help
    """
    # Check if OpenSpec is available
    if not _check_openspec_available():
        _show_install_message()
        return

    # Build command
    cmd = ["openspec"] + args
    logger.debug("Executing OpenSpec command: {cmd}", cmd=" ".join(cmd))

    try:
        # Create subprocess
        process = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        # Stream stdout and stderr concurrently
        async def stream_output(stream, is_error=False):
            while True:
                line = await stream.readline()
                if not line:
                    break
                text = line.decode("utf-8", errors="replace").rstrip()
                if is_error:
                    console.print(text, markup=False, highlight=False)
                else:
                    console.print(text, markup=False, highlight=False)

        # Wait for both streams to finish
        await asyncio.gather(
            stream_output(process.stdout, is_error=False),
            stream_output(process.stderr, is_error=True),
        )

        # Wait for process to complete
        returncode = await process.wait()

        if returncode != 0:
            logger.debug("OpenSpec command failed with exit code {code}", code=returncode)

    except FileNotFoundError:
        # This shouldn't happen if our check works, but handle it anyway
        _show_install_message()
        logger.error("OpenSpec command not found despite availability check")
    except Exception as e:
        console.print(f"[red]Error executing OpenSpec command: {e}[/red]")
        logger.exception("Failed to execute OpenSpec command")
