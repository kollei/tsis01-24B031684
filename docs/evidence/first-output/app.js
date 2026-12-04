'use strict';

const languageButtons = document.querySelectorAll('[data-locale]');
const copyFields = document.querySelectorAll('[data-copy]');
const labelFields = document.querySelectorAll('[data-label]');
const description = document.querySelector('meta[name="description"]');

function setLanguage(locale) {
  const copy = fieldNotesContent[locale];
  document.documentElement.lang = locale;
  document.title = copy.title;
  description.content = copy.description;

  for (const field of copyFields) {
    field.textContent = copy[field.dataset.copy];
  }
  for (const field of labelFields) {
    field.setAttribute('aria-label', copy[field.dataset.label]);
  }
  for (const button of languageButtons) {
    button.setAttribute('aria-pressed', String(button.dataset.locale === locale));
  }
}

for (const button of languageButtons) {
  button.addEventListener('click', () => setLanguage(button.dataset.locale));
}
