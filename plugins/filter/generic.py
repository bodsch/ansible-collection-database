# python 3 headers, required if submitting to Ansible


import os

from ansible.utils.display import Display

display = Display()


class FilterModule:
    """ """

    def filters(self):
        return {
            "is_absolute_path": self.is_absolute_path,
        }

    def is_absolute_path(self, data):
        """
        Plattformunabhängige Prüfung eines absoluten Pfads.

        :param path: Der zu prüfende Pfadstring
        :return: True für absoluten Pfad, False für relativen Pfad
        """
        display.vv(f"is_absolute_path({data})")

        return os.path.isabs(data)
