COMMANDS=["exit","list","open <world>","summarize <world>","create",
          "expand <world>"]
from pathlib import Path
from displayer import *
from summarize import summarize
from build_world import build_world

def list_world_files(directory="worlds"):
    """Return a list of all files in directory ending with .world"""
    base = Path(directory)
    # non-recursive: only files directly in world/
    return [str(p) for p in base.glob("*.world") if p.is_file()]

def file_exists(path: str) -> bool:
    """Return True only if path is absolute and points to an existing file."""
    p = Path(path)
    return p.is_file()

while True:
    print()
    cmd=input("Enter command: ")
    if cmd.startswith("list"):
        worlds = list_world_files()
        for world in worlds:
            world=world.lstrip("worlds\\")
            world=world.rstrip(".world")
            print(f"world{world}")

    elif cmd.startswith("open"):
        cmd=cmd.split(" ")
        if file_exists(f"worlds/{cmd[1]}.world"):
            if file_exists(f"markdowns/{cmd[1]}.md"):
                open_markdown_rendered(f"markdowns/{cmd[1]}.md")
            else:
                generate_markdown(cmd[1])
                open_markdown_rendered(f"markdowns/{cmd[1]}.md")
        else:
            print("world does not exist")

    elif cmd.startswith("summarize"):
        cmd=cmd.split(" ")
        if file_exists(f"worlds/{cmd[1]}.world"):
            summary=summarize(cmd[1])
            print(summary["title"])
            print("-"*len(summary["title"]))
            print(summary["summary"])

        else:
            print("world does not exist")

    elif cmd.startswith("create"):
        seed=input("Enter the seed for this world: ")
        build_world(seed=seed)
        worlds=list_world_files()
        world=worlds[-1]
        world = world.lstrip("worlds\\")
        world = world.rstrip(".world")
        world=f"world{world}"
        generate_markdown(world)
        open_markdown_rendered(f"markdowns/{world}.md")

    elif cmd.startswith("expand"):
        cmd=cmd.split(" ")
        if file_exists(f"worlds/{cmd[1]}.world"):
            build_world(world_name=cmd[1])
            generate_markdown(world_name=cmd[1])
            open_markdown_rendered(f"markdowns/{cmd[1]}.md")

        else:
            print("world does not exist")

    elif cmd=="exit":
        break
    else:
        print("Invalid Command, List of allowed commands:")
        for command in COMMANDS:
            print(command)