from django.apps import AppConfig


class UikitConfig(AppConfig):
    name = "uikit"
    label = "uikit"
    verbose_name = "Django UIKit"

    def ready(self) -> None:
        # Future: register checks, signals, etc.
        pass
