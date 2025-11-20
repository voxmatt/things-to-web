import subprocess
import json
import sys

def get_todos(list_name="Today"):
    """
    Retrieves to-dos from a specified Things 3 list using JavaScript for Automation (JXA).
    Returns a list of dictionaries.
    """
    jxa_script = f'''
    try {{
        const things = Application('Things3');
        const list = things.lists.byName('{list_name}');
        if (!list) {{
            JSON.stringify({{error: "List not found"}});
        }} else {{
            const todos = list.toDos();
            const output = todos.map(t => ({{
                id: t.id(),
                title: t.name(),
                notes: t.notes(),
                status: t.status(),
                due_date: t.dueDate() ? t.dueDate().toISOString() : null
            }}));
            JSON.stringify(output);
        }}
    }} catch (e) {{
        JSON.stringify({{error: e.message}});
    }}
    '''

    try:
        result = subprocess.run(
            ['osascript', '-l', 'JavaScript', '-e', jxa_script],
            capture_output=True,
            text=True,
            check=True
        )
        
        output = result.stdout.strip()
        # JXA might return 'undefined' if the last expression is undefined, but we return JSON string.
        
        data = json.loads(output)
        
        if isinstance(data, dict) and 'error' in data:
            print(f"Error from Things 3: {data['error']}", file=sys.stderr)
            return []
            
        return data

    except subprocess.CalledProcessError as e:
        print(f"Error running osascript: {e}", file=sys.stderr)
        return []
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON from JXA: {e}. Output was: {output}", file=sys.stderr)
        return []

if __name__ == "__main__":
    # Simple test
    todos = get_todos()
    print(json.dumps(todos, indent=2))
