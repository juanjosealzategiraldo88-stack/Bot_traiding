const templateSelect = document.getElementById('templateSelect');
const templatePreview = document.getElementById('templatePreview');
const variablesInput = document.getElementById('variablesInput');
const generateBtn = document.getElementById('generateBtn');
const result = document.getElementById('result');

let templates = [];

async function loadTemplates() {
  const response = await fetch('/api/templates');
  templates = await response.json();

  templateSelect.innerHTML = '';
  templates.forEach((template) => {
    const option = document.createElement('option');
    option.value = template.slug;
    option.textContent = `${template.name} (${template.slug})`;
    templateSelect.appendChild(option);
  });

  renderPreview();
}

function renderPreview() {
  const selected = templates.find((t) => t.slug === templateSelect.value);
  templatePreview.textContent = selected ? selected.body : 'Sin plantilla';
}

async function generate() {
  result.textContent = 'Generando...';

  let variables;
  try {
    variables = JSON.parse(variablesInput.value);
  } catch {
    result.textContent = 'JSON inválido en variables.';
    return;
  }

  const response = await fetch(`/api/templates/${templateSelect.value}/render`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ variables }),
  });

  const payload = await response.json();
  if (!response.ok) {
    result.textContent = payload.detail || 'Error al generar';
    return;
  }

  result.textContent = payload.rendered;
}

templateSelect.addEventListener('change', renderPreview);
generateBtn.addEventListener('click', generate);

loadTemplates();
