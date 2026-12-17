import re, pathlib
root = pathlib.Path('android/app/src/main')
mf = root / 'AndroidManifest.xml'
s = mf.read_text()
feat = ('<uses-feature android:name="android.software.leanback" android:required="false" />\n'
        '    <uses-feature android:name="android.hardware.touchscreen" android:required="false" />\n    ')
if 'leanback' not in s:
    s = s.replace('<application', feat + '<application', 1)
if 'usesCleartextTraffic' not in s:
    s = s.replace('<application', '<application android:usesCleartextTraffic="true"', 1)
if 'LEANBACK_LAUNCHER' not in s:
    s = s.replace('<category android:name="android.intent.category.LAUNCHER" />',
      '<category android:name="android.intent.category.LAUNCHER" />\n                <category android:name="android.intent.category.LEANBACK_LAUNCHER" />', 1)
mf.write_text(s)
java = root / 'java/com/reyes/prime/MainActivity.java'
java.parent.mkdir(parents=True, exist_ok=True)
java.write_text('''package com.reyes.prime;

import android.os.Bundle;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebView;
import com.getcapacitor.BridgeActivity;
import com.getcapacitor.BridgeWebViewClient;
import java.io.ByteArrayInputStream;

public class MainActivity extends BridgeActivity {
  private static final String[] BLOCK = {"doubleclick.net","googlesyndication.com","googleadservices.com","adservice.google.com","imasdk.googleapis.com","google-analytics.com","googletagmanager.com","googletagservices.com","2mdn.net","adsystem.com","adnxs.com","taboola.com","outbrain.com","popads.net","popcash.net","propellerads.com","exoclick.com","juicyads.com","adsterra.com","moatads.com","scorecardresearch.com","amazon-adsystem.com"};

  private static boolean blocked(android.net.Uri u) {
    String h = u.getHost();
    String p = u.getPath() == null ? "" : u.getPath();
    if (p.contains("/pagead/") || p.contains("/api/stats/ads") || p.contains("/ptracking") || p.contains("/get_midroll")) return true;
    if (h == null) return false;
    for (String b : BLOCK) if (h.equals(b) || h.endsWith("." + b)) return true;
    return false;
  }

  @Override
  public void onStart() {
    super.onStart();
    getBridge().getWebView().setWebViewClient(new BridgeWebViewClient(getBridge()) {
      @Override
      public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest req) {
        if (blocked(req.getUrl())) return new WebResourceResponse("text/plain", "utf-8", new ByteArrayInputStream(new byte[0]));
        return super.shouldInterceptRequest(view, req);
      }
    });
  }
}
''')
print('patched')
