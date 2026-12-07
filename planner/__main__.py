import argparse
from .service import Planner

def main(argv=None):
    parser=argparse.ArgumentParser(description="Student planner using a local JSON file.")
    parser.add_argument("--data",default="data/planner.json",help="planner JSON file (default: data/planner.json)")
    commands=parser.add_subparsers(dest="command",required=True)
    add=commands.add_parser("add"); add.add_argument("title"); add.add_argument("--due",required=True)
    commands.add_parser("list")
    for command in ["complete","delete"]: commands.add_parser(command).add_argument("id",type=int)
    args=parser.parse_args(argv); planner=Planner(args.data)
    try:
        if args.command=="add": print("Added task",planner.add(args.title,args.due)["id"])
        elif args.command=="complete": print("Completed task",planner.complete(args.id)["id"])
        elif args.command=="delete": planner.delete(args.id); print("Deleted task",args.id)
        else:
            tasks=planner.tasks()
            if not tasks: print("No tasks.")
            for task in tasks: print(f'{task["id"]}: [{"x" if task["completed"] else " "}] {task["title"]} (due {task["due"]})')
    except (ValueError,OSError) as error: parser.error(str(error))
    return 0
if __name__=="__main__": raise SystemExit(main())
