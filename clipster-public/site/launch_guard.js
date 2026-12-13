/* Disable campaign-launch actions in the captured UI until a destination is provided. */
(() => {
  const launchLabel = /^(?:launch campaign|launch a campaign|launch your campaign|launch now)$/i;
  const labelFor = element => (element.innerText || element.getAttribute('aria-label') || element.getAttribute('title') || '').trim().replace(/\s+/g, ' ');

  function disableLaunchActions(root = document) {
    const elements = root.querySelectorAll ? root.querySelectorAll('a, button, [role="button"]') : [];
    for (const element of elements) {
      if (!launchLabel.test(labelFor(element))) continue;
      if (element.tagName === 'BUTTON') element.disabled = true;
      if (element.tagName === 'A') element.removeAttribute('href');
      element.setAttribute('aria-disabled', 'true');
      element.setAttribute('tabindex', '-1');
      element.style.pointerEvents = 'none';
      element.style.cursor = 'not-allowed';
    }
  }

  disableLaunchActions();
  new MutationObserver(records => {
    for (const record of records) {
      const owner = record.target.nodeType === Node.ELEMENT_NODE
        ? record.target.closest?.('a, button, [role="button"]')
        : record.target.parentElement?.closest?.('a, button, [role="button"]');
      if (owner) disableLaunchActions(owner.parentElement || document);
      for (const node of record.addedNodes) {
        if (node.nodeType === Node.ELEMENT_NODE) disableLaunchActions(node);
      }
    }
  }).observe(document.documentElement, { childList: true, subtree: true });

  document.addEventListener('click', event => {
    const action = event.target.closest?.('a, button, [role="button"]');
    if (action && launchLabel.test(labelFor(action))) {
      event.preventDefault();
      event.stopImmediatePropagation();
    }
  }, true);
  document.addEventListener('keydown', event => {
    if ((event.key === 'Enter' || event.key === ' ') && event.target.matches?.('a, button, [role="button"]') && launchLabel.test(labelFor(event.target))) {
      event.preventDefault();
      event.stopImmediatePropagation();
    }
  }, true);
})();
