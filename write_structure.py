from pathlib import Path
from colorama import init, Fore, Style  # Rangli chiqish uchun colorama

# Colorama-ni ishga tushirish (Windows uchun zarur)
init(autoreset=True)

# Define the base directory relative to the script's location
BASE_DIR = Path(__file__).parent

class Structure:
    def __init__(self, base_dir=BASE_DIR, file_name='structure.txt', hide_hidden=True,
                 hide_folders=['.git', '__pycache__', 'venv', 'migrations', 'fonts', 'css', 'js', 'static', 'staticfiles', 'media'],
                 hide_extensions=['.css', '.js', '.html', '.pyc', '.po', '.mo', '.svg', '.jpg', '.jpeg', '.img', '.png', '.ico', '.map']):
        self.base_dir = Path(base_dir)
        self.file_path = self.base_dir / file_name
        self.hide_hidden = hide_hidden
        self.hide_folders = hide_folders
        self.hide_extensions = hide_extensions
        self.output_lines = []
        self.colored_output_lines = []  # Rangli chiqish uchun alohida ro'yxat

        # Ensure the base directory exists
        if not self.base_dir.exists():
            print(f"Error: Directory {self.base_dir} does not exist.")
            return

        # Create or clear the output file
        try:
            self.file_path.touch(exist_ok=True)
            with open(self.file_path, 'w') as f:
                f.write('')  # Clear the file
        except Exception as e:
            print(f"Error creating file: {e}")
            return

    def _should_ignore(self, item):
        """Check if an item should be ignored based on hide_hidden, hide_folders, and hide_extensions settings."""
        if not self.hide_hidden:
            return False
        if item.startswith('.') or item.startswith('__') or item in self.hide_folders:
            return True
        return any(item.endswith(ext) for ext in self.hide_extensions)

    def _get_colored_name(self, item):
        """Fayl yoki papka nomini rang bilan qaytaradi."""
        if item.is_dir():
            return f"{Fore.BLUE}{item.name}{Style.RESET_ALL}"  # Papkalar ko'k rangda
        elif item.name.endswith('.py'):
            return f"{Fore.GREEN}{item.name}{Style.RESET_ALL}"  # Python fayllari yashil
        elif item.name.endswith('.conf') or item.name.endswith('.log'):
            return f"{Fore.YELLOW}{item.name}{Style.RESET_ALL}"  # Config yoki log fayllari sariq
        else:
            return f"{Fore.WHITE}{item.name}{Style.RESET_ALL}"  # Boshqa fayllar oq

    def _scan_directory(self, folder_path, depth=0, prefix=""):
        """Recursively scan directories and build the tree structure."""
        folder_path = Path(folder_path)
        items = sorted(folder_path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))

        # Filter items
        items = [item for item in items if not self._should_ignore(item.name)]

        # Add the current directory name at depth 0
        if depth == 0:
            self.output_lines.append(f"{folder_path.name}/\n│")
            self.colored_output_lines.append(f"{Fore.BLUE}{folder_path.name}/{Style.RESET_ALL}\n│")

        # Process each item
        for i, item in enumerate(items):
            is_last = i == len(items) - 1
            item_prefix = "└── " if is_last else "├── "
            indent = "    " if is_last else "│   "

            # Oddiy (rangli bo'lmagan) chiqish
            self.output_lines.append(f"{prefix}{item_prefix}{item.name}{'' if item.is_file() else '/'}")
            # Rangli chiqish
            colored_name = self._get_colored_name(item)
            self.colored_output_lines.append(f"{prefix}{item_prefix}{colored_name}{'' if item.is_file() else '/'}")

            if is_last:
                try:
                    self.output_lines.append(f"{prefix}"[:-3])
                    self.colored_output_lines.append(f"{prefix}"[:-3])
                except Exception as e:
                    print(f"Error adding line for {item.name}: {e}")

            # If it's a directory, recurse into it
            if item.is_dir():
                self._scan_directory(item, depth + 1, prefix + indent)

    def write_structure(self):
        """Write the collected structure to the file and print colored output to console."""
        try:
            # Faylga rangsiz chiqishni yozish
            with open(self.file_path, 'w') as f:
                for line in self.output_lines:
                    f.write(f"{line}\n")
            # Konsolga rangli chiqishni ko'rsatish
            for line in self.colored_output_lines:
                print(line)
            print(f"Structure written to {self.file_path}")
            return True
        except Exception as e:
            print(f"Error writing to file: {e}")
            return False

    def run(self):
        """Run the structure generation process."""
        self.output_lines = []  # Reset output lines
        self.colored_output_lines = []  # Reset colored output lines
        self._scan_directory(self.base_dir)
        return self.write_structure()

# Instantiate and run the structure generator
if __name__ == "__main__":
    structure = Structure()
    structure.run()