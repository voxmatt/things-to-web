import argparse
import json
import sys
from extractor import get_todos
# from generator import generate_site # Will implement later

def main():
    parser = argparse.ArgumentParser(description="Export Things 3 todos to a static website.")
    parser.add_argument('--list', default="Today", help="The name of the Things 3 list to sync.")
    parser.add_argument('--repo', help="Path to the local git repository to publish to.")
    parser.add_argument('--mock', action='store_true', help="Run with mock data.")
    
    args = parser.parse_args()
    
    if args.mock:
        print("Running in mock mode...")
        todos = [
            {"id": "1", "title": "Buy milk", "notes": "2% fat", "status": "open", "due_date": "2023-10-27T10:00:00.000Z"},
            {"id": "2", "title": "Walk the dog", "notes": "", "status": "completed", "due_date": None},
            {"id": "3", "title": "Write code", "notes": "Finish the Things 3 project", "status": "open", "due_date": None}
        ]
    else:
        print(f"Fetching todos from list '{args.list}'...")
        todos = get_todos(args.list)
    
    print(f"Found {len(todos)} todos.")
    # print(json.dumps(todos, indent=2))
    
    # TODO: Generate site
    # generate_site(todos, args.repo)

if __name__ == "__main__":
    main()
