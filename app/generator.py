from jinja2 import Environment, StrictUndefined


env = Environment(undefined=StrictUndefined, autoescape=False)


def render_template(body: str, variables: dict) -> str:
    template = env.from_string(body)
    return template.render(**variables)
