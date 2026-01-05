from abc import ABC

from abc import abstractmethod

class Editor(ABC):

    @abstractmethod
    def create_module_and_packages(self):

        pass

    @abstractmethod
    def edit(self):

        pass

    @abstractmethod
    def execute(self):

        pass

    @abstractmethod
    def debug(self):

        pass

class VSCode(Editor):

    def create_module_and_packages(self):

        print("vscode create module and package")

    def edit(self):
        
        print("vscode edit")

    def execute(self):
        
        print("vscode execute")

    def debug(self):
        
        print("vscode debug")


vscode_instance=VSCode()

vscode_instance.create_module_and_packages()

vscode_instance.debug()