import os
from jinja2 import Environment, FileSystemLoader

class CodeGenerator:
    def __init__(self, template_dir):
        self.env = Environment(loader=FileSystemLoader(template_dir))

        self.env.trim_blocks = True
        self.env.lstrip_blocks = True

    def generate_file(self, template_name, data_dict, output_path):
        template = self.env.get_template(template_name)
        rendered_code = template.render(data_dict)
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(rendered_code)
        print(f"[Success] Generated: {output_path}")