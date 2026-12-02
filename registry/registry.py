
import json
from pathlib import Path

class PromptRegistry:

    def __init__(self, project_dir):
        self.project_dir = Path(project_dir)
        self.registry_file = self.project_dir / "registry" / "prompt_registry.json"

        with open(self.registry_file, "r") as file:
            self.data = json.load(file)

    def list_prompts(self):
        return self.data["prompts"]

    def get(self, prompt_id, version):
        for prompt in self.data["prompts"]:
            if (
                prompt["prompt_id"] == prompt_id
                and str(prompt["version"]) == str(version)
            ):
                prompt_path = self.project_dir / prompt["file_path"]

                with open(prompt_path, "r") as file:
                    return json.load(file)

        raise ValueError(
            f"Prompt {prompt_id}, version {version} not found"
        )
