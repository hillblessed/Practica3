const themeToggle = document.querySelector('.theme-toggle');
const themeKey = 'practica3-theme';

function showTheme(dark) {
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  themeToggle.setAttribute('aria-pressed', String(dark));
}

try {
  showTheme(localStorage.getItem(themeKey) === 'dark');
} catch {
  showTheme(false);
}

themeToggle.addEventListener('click', () => {
  const dark = document.documentElement.dataset.theme !== 'dark';
  showTheme(dark);
  try {
    localStorage.setItem(themeKey, dark ? 'dark' : 'light');
  } catch {
    // Theme switching remains available when the browser blocks storage.
  }
});
themeToggle.hidden = false;

const examples = {
  average: {
    title: 'Среднее арифметическое',
    input: '(2 + 4 + 6) / 3',
    result: '4.0',
    trace: 'Пункт меню: 5\nЧисла через пробел: 2 4 6',
  },
  add: {
    title: 'Сложение',
    input: '2 + 3',
    result: '5.0',
    trace: 'Пункт меню: 1\nПервое число: 2\nВторое число: 3',
  },
  divide: {
    title: 'Деление',
    input: '7 / 2',
    result: '3.5',
    trace: 'Пункт меню: 4\nПервое число: 7\nВторое число: 2',
  },
};

const controls = document.querySelector('.scenarios');
const scenarioButtons = controls.querySelectorAll('button');
const title = document.querySelector('#scenario-title');
const input = document.querySelector('#scenario-input');
const result = document.querySelector('#scenario-output');
const trace = document.querySelector('#scenario-trace');

for (const button of scenarioButtons) {
  button.addEventListener('click', () => {
    const example = examples[button.dataset.example];
    title.textContent = example.title;
    input.textContent = example.input;
    result.textContent = example.result;
    trace.textContent = example.trace;

    for (const candidate of scenarioButtons) {
      candidate.setAttribute('aria-pressed', String(candidate === button));
    }
  });
}
controls.hidden = false;

if (navigator.clipboard?.writeText) {
  const status = document.querySelector('#copy-status');
  for (const button of document.querySelectorAll('.copy')) {
    const command = button.previousElementSibling;
    let reset;
    button.hidden = false;

    button.addEventListener('click', async () => {
      clearTimeout(reset);
      try {
        await navigator.clipboard.writeText(command.textContent);
        button.textContent = 'Скопировано';
        status.textContent = 'Команда скопирована.';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(command);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        button.textContent = 'Выделено';
        status.textContent = 'Команда выделена для ручного копирования.';
      }

      reset = setTimeout(() => {
        button.textContent = 'Копировать';
      }, 1800);
    });
  }
}
