
from pathlib import Path

from mcp.server.fastmcp import FastMCP

PROJECT_ROOT = Path(__file__).resolve().parents[3]

mcp = FastMCP("autonomous-ai-filesystem")

PROTECTED_DIRS = {
    ".git",
    "__pycache__",
    "node_modules",
}

PROTECTED_SUFFIXES = {
    ".pem",
    ".key",
    ".p12",
    ".pfx",
}


def resolve_project_path(relative_path: str) -> Path:
    """Resolve a project path and block traversal and sensitive paths."""
    target = (PROJECT_ROOT / relative_path).resolve()

    if not target.is_relative_to(PROJECT_ROOT):
        raise ValueError("Access outside the project directory is forbidden")

    parts = target.relative_to(PROJECT_ROOT).parts

    for part in parts:
        lower = part.lower()

        if (
            lower in PROTECTED_DIRS
            or lower.startswith(".venv")
            or lower == ".env"
            or lower.startswith(".env.")
            or lower.endswith(tuple(PROTECTED_SUFFIXES))
        ):
            raise ValueError("Access to protected files or directories is forbidden")

    return target


@mcp.tool()
def list_files(relative_path: str = ".") -> list[str]:
    """List permitted files and directories."""
    directory = resolve_project_path(relative_path)

    if not directory.is_dir():
        raise ValueError("The requested path is not a directory")

    results = []

    for item in directory.iterdir():
        if item.is_symlink():
            continue

        try:
            resolve_project_path(str(item.relative_to(PROJECT_ROOT)))
            results.append(str(item.relative_to(PROJECT_ROOT)))
        except ValueError:
            continue

    return sorted(results)


@mcp.tool()
def read_file(relative_path: str) -> str:
    """Read an allowed UTF-8 text file."""
    file_path = resolve_project_path(relative_path)

    if file_path.is_symlink() or not file_path.is_file():
        raise ValueError("File does not exist or is not a regular file")

    return file_path.read_text(encoding="utf-8")


@mcp.tool()
def write_file(relative_path: str, content: str) -> str:
    """Create or update an allowed UTF-8 project file."""
    file_path = resolve_project_path(relative_path)

    if file_path.is_symlink():
        raise ValueError("Writing through symbolic links is forbidden")

    if file_path.exists() and not file_path.is_file():
        raise ValueError("The requested path is not a regular file")

    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content, encoding="utf-8")

    return f"Successfully wrote {relative_path}"


if __name__ == "__main__":
    mcp.run(transport="stdio")
