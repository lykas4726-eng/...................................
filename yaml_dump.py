import yaml


def to_yaml(data):
    return yaml.safe_dump(data, allow_unicode=True, sort_keys=False)
