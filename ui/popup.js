const REPO = 'https://github.com/ObscureAintSecure/Qualys-Open_in_New_Tab-Extension';

document.getElementById('version').textContent = `Version ${chrome.runtime.getManifest().version}`;

for (const [id, url] of [
  ['report', `${REPO}/issues/new/choose`],
  ['source', REPO],
  ['privacy', `${REPO}/blob/main/PRIVACY.md`],
]) {
  document.getElementById(id).addEventListener('click', () => {
    chrome.tabs.create({ url });
    window.close();
  });
}
