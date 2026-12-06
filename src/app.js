'use strict';

const languageButtons = document.querySelectorAll('[data-locale]');
const copyFields = document.querySelectorAll('[data-copy]');
const labelFields = document.querySelectorAll('[data-label]');
const description = document.querySelector('meta[name="description"]');
const header = document.querySelector('.site-header');
const languageGroup = document.querySelector('.languages');
const languageStatus = document.querySelector('.language-status');

function setLanguage(locale) {
  const copy = fieldNotesContent[locale];
  // A translation can move the current heading behind the sticky header.
  const fragment = document.getElementById(location.hash.slice(1));
  const fragmentTop = fragment?.getBoundingClientRect().top;
  const fragmentWasVisible = fragmentTop >= header.getBoundingClientRect().bottom && fragmentTop < innerHeight;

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

  if (fragmentWasVisible) {
    const updatedTop = fragment.getBoundingClientRect().top;
    if (updatedTop < header.getBoundingClientRect().bottom || updatedTop >= innerHeight) {
      fragment.scrollIntoView({ block: 'start' });
    }
  }
}

function enableLanguageSwitcher() {
  // Leave the static English page usable if the translation file is unavailable.
  if (typeof fieldNotesContent === 'undefined') {
    return;
  }

  const keys = ['title', 'description'];
  for (const field of copyFields) {
    keys.push(field.dataset.copy);
  }
  for (const field of labelFields) {
    keys.push(field.dataset.label);
  }

  for (const button of languageButtons) {
    const copy = fieldNotesContent[button.dataset.locale];
    if (!copy || !keys.every(key => typeof copy[key] === 'string' && copy[key].trim())) {
      return;
    }
  }

  for (const button of languageButtons) {
    button.addEventListener('click', () => setLanguage(button.dataset.locale));
  }
  languageStatus.hidden = true;
  languageGroup.hidden = false;
}

enableLanguageSwitcher();
