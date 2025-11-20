import os
import datetime
from html import escape

def generate_site(todos, output_dir="."):
    """
    Generates the static HTML site from the list of todos.
    """
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # Load template
    template_path = os.path.join(os.path.dirname(__file__), 'templates', 'index.html')
    with open(template_path, 'r') as f:
        template = f.read()
    
    # Generate todo items HTML
    todo_items_html = ""
    for todo in todos:
        status_class = "completed" if todo['status'] == 'completed' else ""
        
        due_date_html = ""
        if todo['due_date']:
            # Parse ISO date and format it
            try:
                dt = datetime.datetime.fromisoformat(todo['due_date'].replace('Z', '+00:00'))
                formatted_date = dt.strftime("%b %d, %Y")
                due_date_html = f'<div class="due-date">Due: {formatted_date}</div>'
            except ValueError:
                pass

        notes_html = ""
        if todo['notes']:
            notes_html = f'<p class="notes">{escape(todo["notes"])}</p>'

        todo_items_html += f'''
        <li class="todo-item {status_class}">
            <div class="checkbox"></div>
            <div class="content">
                <h3 class="title">{escape(todo['title'])}</h3>
                {notes_html}
                {due_date_html}
            </div>
        </li>
        '''
    
    # Fill template
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    html_content = template.replace('{{ todo_items }}', todo_items_html)
    html_content = template.replace('{{ last_updated }}', current_time)
    
    # Write output
    output_path = os.path.join(output_dir, 'index.html')
    with open(output_path, 'w') as f:
        f.write(html_content)
        
    print(f"Site generated at {output_path}")
