import os


def file_info(path):
    name, extension = os.path.splitext(os.path.basename(path))
    return {"назва": name, "розширення": extension}
