import sys
import os

def format_html_lists(html_content):
    lines = html_content.splitlines()
    processed_lines = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped_line = line.strip()

        # Case 1: Bullet point list (•)
        if stripped_line.startswith('•'):
            list_block = []
            start_indent = ' ' * (len(line) - len(line.lstrip(' ')))
            
            while i < n and lines[i].strip().startswith('•'):
                current_line = lines[i]
                bullet_index = current_line.find('•')
                content = current_line[bullet_index + 1:].strip()
                list_block.append(f"{start_indent}    <li>{content}</li>")
                i += 1
            
            processed_lines.append(f"{start_indent}<ul>")
            processed_lines.extend(list_block)
            processed_lines.append(f"{start_indent}</ul>")
            continue

        # Case 2: Paragraph-strong list (<p><strong>...)
        # A list is defined as 2 or more consecutive items
        is_p_strong_item = stripped_line.startswith('<p><strong>') and stripped_line.endswith('</p>')
        is_next_item_p_strong = False
        if i + 1 < n:
            next_line = lines[i+1].strip()
            is_next_item_p_strong = next_line.startswith('<p><strong>') and next_line.endswith('</p>')

        if is_p_strong_item and is_next_item_p_strong:
            list_block = []
            start_indent = ' ' * (len(line) - len(line.lstrip(' ')))

            while i < n:
                current_line_stripped = lines[i].strip()
                if current_line_stripped.startswith('<p><strong>') and current_line_stripped.endswith('</p>'):
                    # Extract content between <p> and </p>
                    content = current_line_stripped[3:-4]
                    list_block.append(f"{start_indent}    <li>{content}</li>")
                    i += 1
                else:
                    break
            
            processed_lines.append(f"{start_indent}<ul>")
            processed_lines.extend(list_block)
            processed_lines.append(f"{start_indent}</ul>")
            continue

        # If no list pattern is matched, just add the line
        processed_lines.append(line)
        i += 1

    return '\n'.join(processed_lines)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Error: Please provide an HTML file name or a directory to process.")
        print("Usage 1 (single file): python autohtml.py your_file.html")
        print("Usage 2 (all files in dir): python autohtml.py .")
        sys.exit(1)
        
    path = sys.argv[1]
    
    if os.path.isfile(path):
        files_to_process = [path]
    elif os.path.isdir(path):
        files_to_process = [os.path.join(path, f) for f in os.listdir(path) if f.endswith(('.html', '.htm'))]
    else:
        print(f"Error: '{path}' is not a valid file or directory.")
        sys.exit(1)

    if not files_to_process:
        print("No HTML files found to process.")
        sys.exit(0)

    for input_filename in files_to_process:
        print(f"Processing '{input_filename}'...")
        try:
            with open(input_filename, 'r', encoding='utf-8') as f:
                original_html = f.read()
        except Exception as e:
            print(f"  -> Could not read file: {e}")
            continue
            
        fixed_html = format_html_lists(original_html)
        
        base_name, extension = os.path.splitext(input_filename)
        output_filename = f"{base_name}_fixed{extension}"
        
        try:
            with open(output_filename, 'w', encoding='utf-8') as f:
                f.write(fixed_html)
            print(f"  -> Corrected file saved as: '{output_filename}'")
        except Exception as e:
            print(f"  -> Could not write file: {e}")

    print("\nAll tasks complete.")
