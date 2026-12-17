const { app, BrowserWindow, Menu, session } = require('electron');
const path = require('path');
const BLOCK = ['doubleclick.net','googlesyndication.com','googleadservices.com','adservice.google.com','imasdk.googleapis.com','google-analytics.com','googletagmanager.com','googletagservices.com','2mdn.net','adsystem.com','adnxs.com','taboola.com','outbrain.com','popads.net','popcash.net','propellerads.com','exoclick.com','juicyads.com','adsterra.com','moatads.com','scorecardresearch.com','amazon-adsystem.com'];
const PATHS = /\/pagead\/|\/api\/stats\/ads|\/ptracking|\/get_midroll|\/youtubei\/v1\/log_event/;
function blocked(u) {
  let x; try { x = new URL(u); } catch (e) { return false; }
  const h = x.hostname;
  return BLOCK.some(b => h === b || h.endsWith('.' + b)) || PATHS.test(x.pathname);
}
function create() {
  const w = new BrowserWindow({ width: 1280, height: 720, backgroundColor: '#08090b', autoHideMenuBar: true, webPreferences: { contextIsolation: true } });
  Menu.setApplicationMenu(null);
  w.loadFile(path.join(__dirname, '..', 'www', 'index.html'));
  w.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));
  w.webContents.on('before-input-event', (e, i) => { if (i.key === 'F11' && i.type === 'keyDown') w.setFullScreen(!w.isFullScreen()); });
}
app.whenReady().then(() => {
  session.defaultSession.webRequest.onBeforeRequest({ urls: ['<all_urls>'] }, (d, cb) => cb({ cancel: blocked(d.url) }));
  create();
});
app.on('window-all-closed', () => app.quit());
