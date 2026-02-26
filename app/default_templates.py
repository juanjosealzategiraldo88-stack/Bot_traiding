DEFAULT_TEMPLATES = [
    {
        "slug": "email-bienvenida",
        "name": "Email de bienvenida",
        "description": "Mensaje inicial para nuevos clientes o usuarios.",
        "body": """Hola {{ nombre }},\n\n¡Bienvenido/a a {{ empresa }}!\nNos encanta tenerte con nosotros desde el {{ fecha_inicio }}.\n\nSi tienes dudas, responde este correo y te ayudamos.\n\nSaludos,\nEquipo de {{ empresa }}""",
    },
    {
        "slug": "propuesta-comercial",
        "name": "Propuesta comercial",
        "description": "Plantilla base para propuesta de servicios.",
        "body": """Propuesta Comercial\n===================\n\nCliente: {{ cliente }}\nServicio: {{ servicio }}\nPrecio: {{ precio }}\nValidez: {{ validez_dias }} días\n\nAlcance:\n{{ alcance }}\n\nQuedamos atentos para avanzar con el siguiente paso.\n\nAtentamente,\n{{ responsable }}""",
    },
]
